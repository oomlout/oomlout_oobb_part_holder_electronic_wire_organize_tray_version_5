"""Exercise the mating surfaces and print orientations in the two primary STLs."""

from math import pi
from pathlib import Path
import unittest

from working_trunking_upright import upright_offsets

try:
    import manifold3d
    import numpy as np
    import rtree
    import trimesh
except ImportError as error:
    raise unittest.SkipTest(str(error))


def translated(mesh, offset):
    return mesh.copy().apply_translation(offset)


def rotated(mesh, radians, axis):
    return mesh.copy().apply_transform(trimesh.transformations.rotation_matrix(radians, axis))


def overlap(first, second):
    intersection = trimesh.boolean.intersection([first, second], engine="manifold")
    with np.errstate(invalid="ignore", divide="ignore"):
        return abs(intersection.volume) if not intersection.is_empty else 0


class UprightTrunkingTests(unittest.TestCase):
    def setUp(self):
        folder = Path(__file__).resolve().parents[1] / "parts"

        def unpack(suffix, kind):
            primary = folder / f"oobb_part_wire_trunking_upright_{suffix}" / "3dpr.stl"
            bodies = trimesh.load_mesh(primary).split(only_watertight=False)
            self.assertEqual(len(bodies), 3)
            for body in bodies:
                self.assertTrue(body.is_volume)
                self.assertAlmostEqual(body.bounds[0, 2], 0, places=5)
            base, cap, key = sorted(bodies, key=lambda body: body.extents[2], reverse=True)
            self.assertLess(key.bounds[1, 0], base.bounds[0, 0])
            self.assertLess(base.bounds[1, 0], cap.bounds[0, 0])
            cap_offset, key_offset = upright_offsets(trunking_kind=kind)
            return base, translated(cap, -np.array(cap_offset)), translated(key, -np.array(key_offset))

        upright, cap, key = unpack("3_width_5_height_27_mm_depth", "upright_run")
        end, end_cap, end_key = unpack("end_plate_3_width_27_mm_depth", "upright_end")
        np.testing.assert_allclose(upright.bounds[:, 2], [0, 84.15], atol=0.001)
        np.testing.assert_allclose(cap.extents[1:], [74.6, 7.5], atol=0.001)
        self.assertAlmostEqual(overlap(key, end_key), key.volume, places=3)
        self.assertAlmostEqual(key.volume, end_key.volume, places=3)
        self.run_base = rotated(translated(upright, [0, -13.5, 0]), -pi/2, [1, 0, 0])
        self.cap = translated(rotated(cap, pi, [0, 1, 0]), [0, 37.5, 28.6])
        self.end = end
        self.end_cap = translated(rotated(end_cap, pi, [0, 1, 0]), [0, 0, 30.5])
        self.key = translated(key, [11.25, 0, 0])

    def test_solid_wall_at_bed_and_open_slot_at_top(self):
        for z in (9, 16, 23):
            outside = 22.5 + 3 * (z - 7.5) / 19.5
            points = [[outside-0.8, y, z] for y in (0.1, 59.9, 60.1, 74.9)]
            self.assertEqual(self.run_base.contains(points).tolist(), [True, True, False, False])
            self.assertEqual(self.run_base.contains([[outside+0.1, 30, z], [outside-1.7, 30, z]]).tolist(),
                             [False, False])
        self.assertTrue(self.run_base.contains([[22, 74.9, 6.5]])[0])
    def test_centre_nuts_and_round_oobb_countersinks(self):
        for base, y in ((self.run_base, 5), (self.run_base, 70), (self.end, 5)):
            points = [[0, y, 3.4], [2.7, y, 0.1], [2.7, y, 2.9], [2.7, y, 3.1],
                      [3.15, y, 1], [0, y+3.15, 1], [3.1, y, 3.7]]
            self.assertEqual(base.contains(points).tolist(), [False, False, False, True, True, False, False])
        # Measure the whole perimeter at the shank and near the top of the cone.
        for z, radius in ((0.8, 1.8), (3.3, 3.6 - 0.3*1.8/1.9)):
            section = self.run_base.section(plane_normal=[0, 0, 1], plane_origin=[0, 0, z])
            for y in (22.5, 52.5):
                rings = [ring[:, :2] for ring in section.discrete if np.max(np.abs(ring[:, 1]-y)) < 4]
                self.assertEqual(len(rings), 1)
                radii = np.linalg.norm(rings[0] - [0, y], axis=1)
                np.testing.assert_allclose(radii, radius, atol=0.009)

    def test_puzzle_mates_with_both_receivers_and_checks_lengthwise_pull(self):
        parts = Path(__file__).resolve().parents[1] / "parts"
        standard = trimesh.load_mesh(parts / "oobb_part_wire_trunking_3_width_5_height_27_mm_depth" / "3dpr.stl")
        screw_cap = min(standard.split(), key=lambda body: body.extents[2])
        screw_cap.apply_translation([-screw_cap.bounds[:, 0].mean(), -screw_cap.bounds[:, 1].mean(), 0])
        screw_cap = translated(rotated(screw_cap, pi, [0, 1, 0]), [0, 75, 5.6])
        self.assertLess(overlap(self.run_base, screw_cap), 0.001)
        for receiver in (self.run_base, self.end):
            for z in (0.05, 1.0, 2.15):
                self.assertEqual(receiver.contains([[11.25, 4, z], [16.8, 4, z]]).tolist(), [False, True])
            self.assertTrue(receiver.contains([[-11.25, 4, 0.1]])[0])
            self.assertLess(overlap(self.run_base, translated(receiver, [0, 75, 0])), 0.001)
            self.assertLess(overlap(screw_cap, translated(receiver, [0, 75, 0])), 0.001)
            self.assertGreater(overlap(self.run_base, translated(receiver, [0, 76, 0])), 1)
        self.assertTrue(self.run_base.contains([[13.25, 79, 0.05]])[0])
        # Mirror the floor-down base before turning the mouth towards the run's recessed end.
        mirrored_end = self.end.copy().apply_transform(np.diag([-1, 1, 1, 1]))
        other_end = rotated(mirrored_end, pi, [0, 0, 1])
        self.assertLess(overlap(other_end, self.run_base), 0.001)
        for receiver, direction in ((self.run_base, 1), (other_end, -1)):
            self.assertLess(overlap(receiver, self.key), 0.001)
            self.assertGreater(overlap(translated(receiver, [0, direction, 0]), self.key), 1)

    def test_lid_preload_and_paired_end_latches(self):
        self.assertGreater(overlap(self.run_base, self.cap), 1)
        # Move the finger faces from their as-printed slope to the designed seating slope.
        seated = self.run_base.copy()
        vertices = seated.vertices.copy()
        vertices[:, 0] -= np.sign(vertices[:, 0]) * 1.5 * np.maximum(0, vertices[:, 2]-7.5) / 19.5
        seated.vertices = vertices
        self.assertLess(overlap(seated, self.cap), 0.001)
        self.assertGreater(overlap(seated, translated(self.cap, [0, 0, 0.8])), 1)
        self.assertLess(overlap(self.end, self.end_cap), 0.001)
        lifted = translated(self.end_cap, [0, 0, 0.8])
        for side in (-1, 1):
            half = translated(trimesh.creation.box([30, 35, 40]), [15*side, 4, 20])
            latch = trimesh.boolean.intersection([self.end, half], engine="manifold")
            self.assertGreater(overlap(latch, lifted), 0.1)
            # Each three-millimetre notch surrounds a two-millimetre tab, with 0.5 below it.
            x = 21.7*side
            for sign in (-1, 1):
                for body, edge, occupancy in ((self.end, 1.5, [False, True]),
                                             (self.end_cap, 1.0, [True, False])):
                    points = [[x, 3.75 + sign*(edge+delta), 25] for delta in (-0.05, 0.05)]
                    self.assertEqual(body.contains(points).tolist(), occupancy)
            self.assertEqual(self.end.contains([[x, 3.75, z] for z in (23.95, 24.05)]).tolist(), [True, False])
            self.assertEqual(self.end_cap.contains([[x, 3.75, z] for z in (24.45, 24.55)]).tolist(), [False, True])
        for direction in (-1, 1):
            self.assertLess(overlap(self.end, translated(self.end_cap, [0, direction*0.49, 0])), 0.001)
            self.assertGreater(overlap(self.end, translated(self.end_cap, [0, direction*0.65, 0])), 0.1)
        for cap in (translated(self.end_cap, [0, 75, 0]), rotated(self.end_cap, pi, [0, 0, 1])):
            self.assertLess(overlap(self.cap, cap), 0.001)
            self.assertLess(overlap(seated, cap), 0.001)
            lap = min(self.cap.bounds[1, 1], cap.bounds[1, 1]) - max(self.cap.bounds[0, 1], cap.bounds[0, 1])
            self.assertAlmostEqual(lap, 3.0, places=4)
