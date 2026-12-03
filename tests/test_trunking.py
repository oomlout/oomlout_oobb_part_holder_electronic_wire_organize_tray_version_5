"""Render the actual mating parts to catch disconnected ribs and misplaced cutters."""

from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import unittest

import working_trunking as trunking


class TrunkingTests(unittest.TestCase):
    def test_pattern_across_two_sections(self):
        spans = trunking.wall_spans(300)
        self.assertEqual([end - start for start, end in spans], [30, 60, 60, 60, 30])
        gaps = [(a[1], b[0]) for a, b in zip(spans, spans[1:])]
        centres = [(start + end) / 2 for start, end in gaps]
        self.assertEqual([end - start for start, end in gaps], [15] * 4)
        joined = centres + [300 + centre for centre in centres]
        self.assertEqual([b - a for a, b in zip(joined, joined[1:])], [75] * 7)
        mounts = trunking.fixing_centres(300)
        self.assertEqual([y + 150 for y in mounts], [22.5, 67.5, 112.5, 157.5, 202.5, 247.5, 277.5])
        self.assertEqual(300 + mounts[0] - mounts[-1], 45)

    def test_print_bodies_and_hardware_at_two_sizes(self):
        try:
            import numpy as np
            import oobb
            import rtree
            import trimesh
            import scad_help
        except ImportError as error:
            self.skipTest(str(error))
        openscad = shutil.which("openscad.com") or shutil.which("openscad")
        if not openscad:
            self.skipTest("OpenSCAD is required for the mesh checks")
        sizes = []
        sizes.append({"width": 3, "height": 20, "depth": 27})
        sizes.append({"width": 1, "height": 8, "depth": 24})
        for size in sizes:
            with self.subTest(size=size), TemporaryDirectory() as tmp:
                d = trunking.dimensions(**size)
                meshes = []
                for make in (
                    trunking.get_trunking,
                    trunking.get_trunking_cap,
                    trunking.get_trunking_link,
                ):
                    thing = oobb.get_default_thing(type="trunking", **size)
                    make(thing, **size)
                    path = Path(tmp) / f"{make.__name__}.scad"
                    scad_help.save_print_piece(path, thing["components"], openscad=openscad)
                    mesh = trimesh.load_mesh(path.with_suffix(".stl"))
                    self.assertTrue(mesh.is_volume)
                    self.assertEqual(len(mesh.split(only_watertight=False)), 1)
                    self.assertGreater(mesh.area_faces.min(), 0)
                    meshes.append(mesh)
                base, cap, link = meshes
                self.assertAlmostEqual(cap.extents[2], 7.5, places=4)
                undo_diagonal = trimesh.transformations.rotation_matrix(-np.pi / 4, [0, 0, 1])
                base.apply_transform(undo_diagonal)
                cap.apply_transform(undo_diagonal)
                np.testing.assert_allclose(base.extents, [d.width + 0.4, d.length, d.depth], atol=0.0001)
                finger_faces = (base.triangles_center[:, 2] > d.root) & (base.face_normals[:, 2] < -0.0001)
                angles = np.degrees(np.arccos(-base.face_normals[finger_faces, 2]))
                self.assertGreater(len(angles), 0)
                self.assertGreaterEqual(min(angles), 44.99)
                np.testing.assert_allclose(
                    cap.extents,
                    [
                        d.width + 2 * (d.clip_clearance + d.skirt_wall),
                        d.length - 2 * d.cap_end_gap,
                        d.roof + d.skirt,
                    ],
                    atol=0.0001,
                )

                for y in trunking.fixing_centres(d.length):
                    self.assertEqual(
                        base.contains([[0, y, 0.8], [2.5, y, 1], [2.5, y, 3.4]]).tolist(),
                        [False, True, False],
                    )
                for sign in (-1, 1):
                    y = sign * (d.length / 2 - d.joint_inset)
                    seat = d.boss_height - 0.1
                    self.assertEqual(
                        base.contains([[0, y, seat], [2.7, y, d.nut_depth - 0.1],
                                       [2.7, y, d.nut_depth + 0.1], [2.7, y, d.boss_height + 0.1]]).tolist(),
                        [False, False, True, False],
                    )
                    # Both elevations have the same square corners and outside dimensions.
                    rear = sign * (d.length / 2 - d.pad_length + 0.15)
                    for z in (d.floor + 0.1, seat):
                        self.assertEqual(base.contains([[d.pad_width / 2 + delta, rear, z]
                                                        for delta in (-0.15, 0.15)]).tolist(), [True, False])
                    y = sign * d.joint_inset
                    self.assertEqual(
                        link.contains(
                            [[0, y, 1], [2.5, y, 0.4], [2.5, y, d.link_thickness - 0.1]]
                        ).tolist(),
                        [False, False, True],
                    )
                # Mid-skirt, the bore cavity is open and the return surrounds both pads.
                z = d.link_thickness + d.link_drop / 2
                rim = d.link_width / 2 - d.link_wall / 2
                self.assertEqual(link.contains([
                    [0, 0, z], [-rim, 0, z], [rim, 0, z],
                    [rim, -d.link_length / 2 + d.link_wall / 2, z],
                    [-rim, d.link_length / 2 - d.link_wall / 2, z],
                ]).tolist(), [False, True, True, True, True])
                self.assertAlmostEqual(d.boss_height + d.link_thickness, 5.6)
                np.testing.assert_allclose(link.extents, [d.link_width, d.link_length,
                                                          d.link_thickness + d.link_drop], atol=0.0001)

                # The lower rail spans an open slot. Both solid exterior skirts
                # cover its upper part when seated, leaving a real cable exit.
                cap.apply_transform(trimesh.transformations.rotation_matrix(np.pi, [0, 1, 0]))
                cap.apply_translation([0, 0, d.depth + d.roof])
                first_start, first_stop = trunking.wall_spans(d.length)[0]
                slot_y = first_stop + trunking.PITCH / 2
                for sign in (-1, 1):
                    rail_x = sign * (d.width / 2 - d.riser_wall / 2)
                    skirt_x = sign * (d.width / 2 + d.clip_clearance + d.skirt_wall / 2)
                    self.assertEqual(
                        base.contains(
                            [[rail_x, slot_y, d.root - 0.1], [rail_x, slot_y, d.root + 0.1]]
                        ).tolist(),
                        [True, False],
                    )
                    bottom = d.depth - d.skirt
                    self.assertEqual(
                        cap.contains(
                            [[skirt_x, slot_y, bottom + 0.1], [skirt_x, slot_y, bottom - 0.1]]
                        ).tolist(),
                        [True, False],
                    )
                # The relaxed contact lands squeeze both finger faces. The bead
                # traps the hook again if the seated cap starts moving upwards.
                y = (first_start + first_stop) / 2
                face = d.width / 2 - d.bead
                land_z = d.depth - d.tooth_drop - d.tooth_land / 2
                for side in (-1, 1):
                    # Sample both faces at the rim and the continuous incline below the clip groove.
                    lip = d.width / 2 + 0.2
                    probes = [[side * x, y, d.depth - 0.05] for x in
                              (lip + 0.04, lip - 0.04, lip - d.wall + 0.04, lip - d.wall - 0.04)]
                    self.assertEqual(base.contains(probes).tolist(), [False, True, True, False])
                    for fraction in (0.05, 0.25, 0.60):
                        z = d.root + fraction * (d.depth - d.root)
                        x = face + fraction * (lip - face)
                        probes = [[side * (x + delta), y, z] for delta in (-0.04, 0.04)]
                        self.assertEqual(base.contains(probes).tolist(), [True, False])
                    tip = d.width / 2 + d.clip_clearance - d.tooth - d.skirt_slope * d.tooth_drop
                    probes = [[side * (tip + gap), y, land_z] for gap in (0.14, 0.18)]
                    self.assertEqual((cap.contains(probes) & base.contains(probes)).tolist(), [True, False])
                    edge = d.width / 2 + d.clip_clearance + d.skirt_wall - d.skirt_inset
                    probes = [[side * (edge + delta), y, bottom + 0.1] for delta in (-0.08, 0.08)]
                    self.assertEqual(cap.contains(probes).tolist(), [True, False])
                points = [[side * (face + d.bead / 2), y, d.depth - d.bead_drop] for side in (-1, 1)]
                self.assertEqual((base.contains(points) & cap.contains(points)).tolist(), [False, False])
                cap.apply_translation([0, 0, d.tooth_drop - d.bead_drop])
                self.assertEqual((base.contains(points) & cap.contains(points)).tolist(), [True, True])
