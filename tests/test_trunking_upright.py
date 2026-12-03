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
            self.assertEqual(len(bodies), 4)
            for body in bodies:
                self.assertTrue(body.is_volume)
                self.assertAlmostEqual(body.bounds[0, 2], 0, places=5)
            screw, key, base, cap = sorted(bodies, key=lambda body: body.bounds[0, 0])
            self.assertLess(screw.bounds[1, 0], key.bounds[0, 0])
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

    def test_all_run_lengths_have_one_terminal_entry(self):
        folders = Path(__file__).resolve().parents[1] / "parts"
        for units in (2, 3, 4, 5, 7, 9, 11, 15, 16):
            with self.subTest(units=units):
                folder = folders / f"oobb_part_wire_trunking_upright_3_width_{units}_height_27_mm_depth"
                parts = trimesh.load_mesh(folder / "3dpr.stl").split(only_watertight=False)
                self.assertEqual(len(parts), 4)
                screw, key, base, lid = sorted(parts, key=lambda body: body.bounds[0, 0])
                self.assertTrue(all(body.is_volume for body in parts))
                self.assertAlmostEqual(base.extents[2], units*15+9.15, places=3)
                self.assertLess(base.extents[2], 250)
                self.assertAlmostEqual(lid.extents[1], units*15-0.4, places=3)
                model = rotated(translated(base, [0, -13.5, 0]), -pi/2, [1, 0, 0])
                length = units * 15
                stations = np.arange(0.5, length, 1.0)
                for z in (8, 16, 25):
                    wall_centre = 22.5 + 3*(z-7.5)/19.5 - 0.8
                    for x in (-wall_centre, wall_centre):
                        occupied = model.contains([[x, y, z] for y in stations])
                        np.testing.assert_array_equal(occupied, stations < length-15)
                self.assertTrue(model.contains([[22, length-0.5, 7.4]])[0])
                if units==2:
                    self.assertFalse(model.contains([[0, 15, 0.8]])[0])
                    self.assertTrue(model.contains([[2.7, 5, 3.2]])[0])

    def test_puzzle_mates_with_both_receivers_and_checks_lengthwise_pull(self):
        for receiver in (self.run_base, self.end):
            for z in (0.05, 1.0, 2.15):
                self.assertEqual(receiver.contains([[11.25, 4, z], [16.8, 4, z]]).tolist(), [False, True])
            self.assertTrue(receiver.contains([[-11.25, 4, 0.1]])[0])
            self.assertLess(overlap(self.run_base, translated(receiver, [0, 75, 0])), 0.001)
            self.assertGreater(overlap(self.run_base, translated(receiver, [0, 76, 0])), 1)
        self.assertTrue(self.run_base.contains([[13.25, 79, 0.05]])[0])
        # Mirror the floor-down base before turning the mouth towards the run's recessed end.
        mirrored_end = self.end.copy().apply_transform(np.diag([-1, 1, 1, 1]))
        other_end = rotated(mirrored_end, pi, [0, 0, 1])
        self.assertLess(overlap(other_end, self.run_base), 0.001)
        for receiver, direction in ((self.run_base, 1), (other_end, -1)):
            self.assertLess(overlap(receiver, self.key), 0.001)
            self.assertGreater(overlap(translated(receiver, [0, direction, 0]), self.key), 1)

    def test_narrow_print_sets_and_seated_lids(self):
        from working_3mf import designs

        for record, part_id, _ in designs(filter="_1_width_"):
            with self.subTest(part=part_id):
                folder = Path(__file__).resolve().parents[1] / "parts" / part_id
                meshes = trimesh.load_mesh(folder / "3dpr.stl").split(only_watertight=False)
                self.assertEqual(len(meshes), 3)
                self.assertTrue(all(mesh.is_volume for mesh in meshes))
                self.assertFalse((folder / "3dpr_link.stl").exists())
                base = trimesh.load_mesh(folder / "3dpr_base.stl")
                lid = rotated(trimesh.load_mesh(folder / "3dpr_cap.stl"), pi, [0, 1, 0])
                if record["trunking_kind"] == "upright_run":
                    length = 15 * record["height"]
                    np.testing.assert_allclose(base.bounds[:, 2], [0, length], atol=0.001)
                    base = rotated(translated(base, [0, -10.5, 0]), -pi/2, [1, 0, 0])
                    for z in (9, 16, 20):
                        section = base.section(plane_origin=[0,0,z], plane_normal=[0,0,1])
                        self.assertEqual(len(section.discrete), 2)
                        for wall in section.discrete:
                            np.testing.assert_allclose([wall[:,1].min(), wall[:,1].max()], [0,length-15], atol=0.001)
                    # Compress the flared fingers to the seated lid profile.
                    verts = base.vertices.copy()
                    verts[:, 0] -= np.sign(verts[:, 0])*1.5*np.maximum(0, verts[:, 2]-7.5)/13.5
                    base.vertices = verts
                    lid = translated(lid, [0, length/2, 22.6])
                else:
                    lid = translated(lid, [0, 0, 24.5])
                self.assertAlmostEqual(base.bounds[1, 2], 21, places=3)
                self.assertLess(overlap(base, lid), 0.001)
                self.assertGreater(overlap(base, translated(lid, [0, 0, 0.9])), 0.1)

    def test_screw_joiner_seats_over_every_port(self):
        from working_3mf import designs
        from working_trunking_fittings import fitting_plan

        parts = Path(__file__).resolve().parents[1] / "parts"
        for record, part_id, _ in designs():
            folder = parts / part_id
            base = trimesh.load_mesh(folder / "3dpr_base.stl")
            screw = trimesh.load_mesh(folder / "3dpr_screw_joiner.stl")
            np.testing.assert_allclose(screw.extents, [9.4, 19.8, 3.75], atol=0.001)
            for y in (-5, 5):
                self.assertEqual(screw.contains([[0,y,1.95], [2.7,y,0.1], [2.7,y,1.8]]).tolist(),
                                 [False, False, True])
            seated = translated(rotated(screw, pi, [1, 0, 0]), [0, 0, 5.6])
            kind = record["trunking_kind"].removeprefix("upright_")
            if kind == "run":
                base = rotated(translated(base, [0, -record["depth"]/2, 0]), -pi/2, [1, 0, 0])
                ports = [(0, 0, 0, -1), (0, 15*record["height"], 0, 1)]
            elif kind == "end":
                ports = [(0, 0, 0, -1)]
            else:
                _, ports = fitting_plan(kind, width=record["width"])
            for x, y, dx, dy in ports:
                with self.subTest(part=part_id, port=(x, y)):
                    joiner = translated(rotated(seated, np.arctan2(-dx, dy), [0, 0, 1]), [x, y, 0])
                    self.assertLess(overlap(base, joiner), 0.001)
                    self.assertGreater(overlap(base, translated(joiner, [0, 0, -0.1])), 1)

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
            # The 3 mm notch starts at the open mouth; the only shoulder is at its rear.
            x = 21.7*side
            self.assertEqual(self.end.contains([[x, y, 25] for y in (0.1, 2.95, 3.05)]).tolist(),
                             [False, False, True])
            self.assertEqual(self.end_cap.contains([[x, y, 25] for y in (0.45, 0.55, 2.45, 2.55)]).tolist(),
                             [False, True, True, False])
            self.assertEqual(self.end.contains([[x, 1.5, z] for z in (23.95, 24.05)]).tolist(), [True, False])
            self.assertEqual(self.end_cap.contains([[x, 1.5, z] for z in (24.45, 24.55)]).tolist(), [False, True])
        for shift in (0.49, -0.5, -1, -1.5, -2, -2.5):
            self.assertLess(overlap(self.end, translated(self.end_cap, [0, shift, 0])), 0.001)
        self.assertGreater(overlap(self.end, translated(self.end_cap, [0, 0.65, 0])), 0.1)
        for cap in (translated(self.end_cap, [0, 75, 0]), rotated(self.end_cap, pi, [0, 0, 1])):
            self.assertLess(overlap(self.cap, cap), 0.001)
            self.assertLess(overlap(seated, cap), 0.001)
            lap = min(self.cap.bounds[1, 1], cap.bounds[1, 1]) - max(self.cap.bounds[0, 1], cap.bounds[0, 1])
            self.assertAlmostEqual(lap, 3.0, places=4)

    def test_lip_wraps_the_closed_perimeter_with_an_open_mouth(self):
        np.testing.assert_allclose(self.end.bounds[:, 1], [0, 15], atol=0.001)
        np.testing.assert_allclose(self.end_cap.bounds[:, 1], [-3.2, 15], atol=0.001)
        for side in (-1, 1):
            # Sample the skirt just above its free edge, and the base at the crest of its bead.
            for mesh, z, centre_y, sample_radius, angles in (
                (self.end_cap, 21.3, 3.65, 10.55, np.arange(0, 91, 3)),
                (self.end, 25.35, 1.15, 8.2, np.arange(15, 91, 3)),
            ):
                arc = np.radians(angles)
                points = np.column_stack([side*(15.5 + sample_radius*np.cos(arc)),
                                          centre_y + sample_radius*np.sin(arc), np.full(len(arc), z)])
                self.assertTrue(mesh.contains(points).all())
                self.assertTrue(mesh.contains([[x, centre_y+sample_radius, z] for x in range(-15, 16)]).all())
            # The widening skirt continues over the straight lid at the mouth.
            points = [[side*(26.05 + 2.96*(1-max(0, y)/3.65)), y, 21.3] for y in (-3, -0.5, 1, 2, 3)]
            self.assertTrue(self.end_cap.contains(points).all())
        self.assertFalse(self.end_cap.contains([[0, -3, 21.3]])[0])

    def test_all_junction_ports_mate_with_the_upright_run(self):
        from working_trunking_fittings import fitting_plan

        parts = Path(__file__).resolve().parents[1] / "parts"
        for kind in ("bend", "tee", "cross"):
            folder = parts / f"oobb_part_wire_trunking_upright_{kind}_3_width_27_mm_depth"
            bodies = trimesh.load_mesh(folder / "3dpr.stl").split(only_watertight=False)
            self.assertEqual(len(bodies), 4)
            screw, key, base, lid = sorted(bodies, key=lambda mesh: mesh.bounds[0, 0])
            for body in bodies:
                self.assertTrue(body.is_volume)
                self.assertAlmostEqual(body.bounds[0, 2], 0, places=4)
            cap_offset, key_offset = upright_offsets(trunking_kind=f"upright_{kind}")
            self.assertLess(base.bounds[1, 0], lid.bounds[0, 0])
            self.assertLess(key.bounds[1, 0], base.bounds[0, 0])
            lid = translated(rotated(translated(lid, -np.array(cap_offset)), pi, [0, 1, 0]), [0, 0, 30.5])
            self.assertLess(overlap(base, lid), 0.001)
            self.assertGreater(overlap(base, translated(lid, [0, 0, 0.9])), 1)
            _, ports = fitting_plan(kind)
            for i, (x, y, dx, dy) in enumerate(ports):
                with self.subTest(kind=kind, port=i):
                    angle = np.arctan2(-dx, dy) + (pi if i == 0 else 0)
                    def at_port(mesh):
                        local = translated(mesh, [0, -75 if i == 0 else 0, 0])
                        return translated(rotated(local, angle, [0, 0, 1]), [x, y, 0])
                    run = at_port(self.run_base)
                    self.assertLess(overlap(base, run), 0.001)
                    self.assertGreater(overlap(base, translated(run, [dx, dy, 0])), 1)
                    self.assertLess(overlap(lid, at_port(self.cap)), 0.001)
                    self.assertLess(overlap(base, at_port(self.cap)), 0.001)
                    # The screw bore and the floor-through offset joint occupy separate stations.
                    self.assertFalse(base.contains([[x-5*dx, y-5*dy, 3.3]])[0])
