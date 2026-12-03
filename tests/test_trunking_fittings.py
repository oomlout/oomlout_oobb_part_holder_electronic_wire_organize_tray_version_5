"""Check the shared splice and roof-down caps against the published production meshes."""

import math
from pathlib import Path
import unittest

import working_trunking as trunking
from working_trunking_fittings import cap_print_offset, fitting_plan, joiner_print_offset


class FittingTests(unittest.TestCase):
    def test_square_joiner_clears_the_corners_of_a_one_unit_end(self):
        import shutil
        from tempfile import TemporaryDirectory

        try:
            import numpy as np
            import oobb
            import trimesh
            import manifold3d
            import scad_help
            from working_trunking_fittings import get_trunking_end_plate, get_trunking_end_plate_cap
        except ImportError as error:
            self.skipTest(str(error))
        openscad = shutil.which("openscad.com") or shutil.which("openscad")
        if not openscad:
            self.skipTest("OpenSCAD is required for the mesh checks")
        size = dict(width=1, height=8, depth=24)
        d = trunking.dimensions(trunking_kind="end_plate", **size)
        with TemporaryDirectory() as tmp:
            models = []
            for recipe in (get_trunking_end_plate, get_trunking_end_plate_cap):
                thing = oobb.get_default_thing(type="trunking", **size)
                recipe(thing, **size)
                path = Path(tmp) / f"{recipe.__name__}.scad"
                scad_help.save_print_piece(path, thing["components"], openscad=openscad)
                models.append(trimesh.load_mesh(path.with_suffix(".stl")))
        base, lid = models
        lid.apply_transform(trimesh.transformations.rotation_matrix(math.pi, [0, 1, 0]))
        lid.apply_translation([0, 0, d.depth + d.roof + d.cover_rise])
        insertion = trimesh.creation.box([d.link_width, d.link_length, d.depth])
        insertion.apply_translation([0, 0.5, d.boss_height + d.depth / 2])
        for body in (lid, insertion):
            common = trimesh.boolean.intersection([base, body], engine="manifold")
            with np.errstate(divide="ignore", invalid="ignore"):
                self.assertLess(abs(common.volume), 0.001)

    def test_every_port_accepts_the_straight_link_and_lid_overlap(self):
        try:
            import numpy as np
            import rtree
            import trimesh
            import manifold3d
        except ImportError as error:
            self.skipTest(str(error))
        d = trunking.dimensions()
        folder = (
            Path(__file__).resolve().parents[1]
            / "parts/oobb_part_wire_trunking_3_width_20_height_27_mm_depth"
        )

        def overlap(a, b):
            common = trimesh.boolean.intersection([a, b], engine="manifold")
            if common.is_empty:
                return 0
            with np.errstate(divide="ignore", invalid="ignore"):
                return abs(common.volume)

        def print_set(part_folder, kind):
            bodies = trimesh.load_mesh(part_folder / "3dpr.stl").split(only_watertight=False)
            self.assertEqual(len(bodies), 3)
            base, lid, joiner = sorted(bodies, key=lambda body: body.extents[2], reverse=True)
            for body in bodies:
                self.assertTrue(body.is_volume)
                self.assertAlmostEqual(body.bounds[0, 2], 0, places=5)
            lid.apply_translation(-np.array(cap_print_offset(trunking_kind=kind)))
            joiner.apply_translation(-np.array(joiner_print_offset(trunking_kind=kind)))
            return base, lid, joiner

        rotate = trimesh.transformations.rotation_matrix
        straight, straight_lid, standard_link = print_set(folder, "straight")
        straight.apply_transform(rotate(-math.pi / 4, [0, 0, 1]))
        straight_lid.apply_transform(rotate(-math.pi / 4, [0, 0, 1]))
        straight_lid.apply_transform(rotate(math.pi, [0, 1, 0]))
        straight_lid.apply_translation([0, 0, d.depth + d.roof])
        joiner_top = d.boss_height + d.link_thickness
        installed = standard_link.copy()
        installed.apply_transform(rotate(math.pi, [0, 1, 0]))
        installed.apply_translation([0, 0, joiner_top])
        # Sweep the entire outside footprint from the pad tops past the open rim.
        footprint = installed.vertices[:, :2]
        sweep = trimesh.convex.convex_hull(np.vstack([
            np.column_stack([footprint, np.full(len(footprint), z)])
            for z in (d.boss_height, d.depth + joiner_top)
        ]))
        for kind, count in (("long", 2), ("short", 2), ("bend", 2), ("tee", 3), ("cross", 4), ("end_plate", 1)):
            with self.subTest(kind=kind):
                is_straight = kind in ("long", "short")
                fitting = trunking.dimensions(trunking_kind="straight" if is_straight else kind)
                if is_straight:
                    units = 20 if kind == "long" else 5
                    part_dir = folder.parent / f"oobb_part_wire_trunking_3_width_{units}_height_27_mm_depth"
                    base, lid, joiner = print_set(part_dir, "straight")
                    for body in (base, lid):
                        body.apply_transform(rotate(-math.pi / 4, [0, 0, 1]))
                    ports = [(0, side * units * trunking.PITCH / 2, 0, side) for side in (-1, 1)]
                else:
                    part_dir = folder.parent / f"oobb_part_wire_trunking_{kind}_3_width_27_mm_depth"
                    base, lid, joiner = print_set(part_dir, kind)
                    _, ports = fitting_plan(kind, d)
                common_volume = overlap(joiner, standard_link)
                self.assertAlmostEqual(common_volume, standard_link.volume, places=2)
                self.assertAlmostEqual(common_volume, joiner.volume, places=2)
                if kind == "end_plate":
                    np.testing.assert_allclose([base.extents[1], lid.extents[1]], [15, 18.2], atol=0.0001)
                    for body in (base, lid):
                        centre_x = body.extents[0]/2 - 7
                        for side in (-1, 1):
                            samples = [[side*(centre_x+r/math.sqrt(2)), 8+r/math.sqrt(2), 1]
                                       for r in (6.94, 7.06)]
                            self.assertEqual(body.contains(samples).tolist(), [True, False])
                lid.apply_transform(rotate(math.pi, [0, 1, 0]))
                lid.apply_translation([0, 0, d.depth + d.roof + fitting.cover_rise])
                if is_straight:
                    self.assertGreater(overlap(base, lid), 1)
                    # A 0.21 mm opening at each hook clears the relaxed, flared fingers.
                    opening = 0.21 * np.maximum(0, d.depth - lid.vertices[:, 2]) / d.tooth_drop
                    lid.vertices[:, 0] += np.sign(lid.vertices[:, 0]) * opening
                self.assertLess(overlap(base, lid), 0.001)
                if kind == "end_plate":
                    for side in (-1, 1):
                        rim = trimesh.creation.box([d.wall - 0.3, 5.6, 1.6])
                        rim.apply_translation([side * (d.width / 2 - d.bead - d.wall / 2), 3.1, d.depth - 1])
                        pocket = trimesh.boolean.intersection([base, rim], engine="manifold")
                        for travel in (-1, 1):
                            moved = lid.copy()
                            moved.apply_translation([0, travel * 0.15, 0])
                            self.assertLess(overlap(pocket, moved), 0.001)
                            moved.apply_translation([0, travel * 0.65, 0])
                            self.assertGreater(overlap(pocket, moved), 0.8)
                            moved.apply_translation([0, 0, 2.2])
                            self.assertLess(overlap(pocket, moved), 0.001)
                raised = lid.copy()
                raised.apply_translation([0, 0, d.tooth_drop - d.bead_drop])
                self.assertGreater(overlap(base, raised), 1)
                self.assertEqual(len(ports), count)
                for x, y, dx, dy in ports:
                    orient = rotate(math.atan2(-dx, dy), [0, 0, 1])
                    run = straight.copy()
                    run.apply_transform(orient)
                    run.apply_translation([x + dx * d.length / 2, y + dy * d.length / 2, 0])
                    link = installed.copy()
                    link.apply_transform(orient)
                    link.apply_translation([x, y, 0])
                    insertion = sweep.copy()
                    insertion.apply_transform(orient)
                    insertion.apply_translation([x, y, 0])
                    self.assertLess(overlap(run, base), 0.001)
                    self.assertLess(overlap(link, base) + overlap(link, run), 0.001)
                    self.assertLess(overlap(insertion, base) + overlap(insertion, run), 0.001)
                    self.assertLess(overlap(link, lid), 0.001)
                    self.assertLess(overlap(run, lid), 0.001)
                    if fitting.cover_reach:
                        reach = fitting.overlap if kind == "tee" else 0
                        # The standard end gap is present at the tip of either straight lid.
                        run_lid = straight_lid.copy()
                        run_lid.apply_transform(orient)
                        run_lid.apply_translation([x + dx * (d.length / 2 + reach),
                                                   y + dy * (d.length / 2 + reach), 0])
                        self.assertLess(overlap(run_lid, lid), 0.001)
                        mouth = reach + d.cap_end_gap
                        def probe(u, v, z):
                            return [x + dx * u - dy * v, y + dy * u + dx * v, z]
                        roof_z = d.depth + d.roof + fitting.cover_clearance + 0.3
                        wall_x = d.width / 2 + d.clip_clearance + d.skirt_wall + fitting.cover_clearance
                        for u in (mouth + 0.05, mouth + 1.5, mouth + 2.95):
                            self.assertTrue(run_lid.contains([probe(u, 0, d.depth + 0.5)])[0])
                            self.assertTrue(lid.contains([probe(u, 0, roof_z)])[0])
                            for side in (-1, 1):
                                self.assertTrue(lid.contains([probe(u, side * (wall_x + 0.4), d.depth - 2)])[0])
                        self.assertFalse(lid.contains([probe(mouth + 3.05, 0, roof_z)])[0])
                    if not is_straight and kind != "end_plate":
                        self.assertGreater(overlap(run, raised), 1)
                    for side, body in ((-1, base), (1, run)):
                        sx = x + side * dx * d.joint_inset
                        sy = y + side * dy * d.joint_inset
                        self.assertFalse(body.contains([[sx, sy, d.boss_height - 0.2]])[0])
                        self.assertFalse(link.contains([[sx, sy, d.boss_height + 0.2]])[0])
                        # The shared link sits directly on both nut pads, with material around each bore.
                        px, py = sx - 2.6 * dy, sy + 2.6 * dx
                        self.assertTrue(body.contains([[px, py, d.boss_height - 0.2]])[0])
                        self.assertTrue(link.contains([[px, py, d.boss_height + 0.2]])[0])
                    if kind == "end_plate":
                        # Check extra insertion room behind the full cap at the tightest upper wall.
                        insertion.apply_translation([0, 0.5, 0])
                        self.assertLess(overlap(insertion, base), 0.001)
                        self.assertEqual(base.contains([[0, 14.7, 3.3], [0, 12.7, 3.3]]).tolist(),
                                         [True, False])
                    if is_straight or kind == "end_plate":
                        continue
                    for side in (-1, 1):
                        wall = side * (d.width / 2 + d.clip_clearance + d.skirt_wall / 2 + fitting.cover_widen)
                        samples = [
                            [x + dx * u - dy * wall, y + dy * u + dx * wall,
                             d.depth - trunking.PITCH + 0.3]
                            for u in (0, d.overlap / 2, d.overlap - 0.1, d.overlap + 0.1)
                        ]
                        self.assertEqual(lid.contains(samples).tolist(), [True, True, True, False])
