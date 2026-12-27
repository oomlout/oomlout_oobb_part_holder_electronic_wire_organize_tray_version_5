"""Exercise the mating surfaces and print orientations in the two primary STLs."""

from math import pi
from working_oomp_populate import slugify
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest

try:
    import manifold3d
    import numpy as np
    import rtree
    import trimesh
    from shapely.geometry import LineString, Point, Polygon
    from shapely.affinity import translate
    from shapely.ops import unary_union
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


class StraightRunCadTests(unittest.TestCase):
    """Exercise the editable CAD independently of the last published print sets."""

    @unittest.skipUnless(shutil.which("openscad.com") or shutil.which("openscad"), "OpenSCAD required")
    def test_internal_slot_angles_and_square_terminal_slot(self):
        parts = Path(__file__).resolve().parents[1] / "parts"
        openscad = shutil.which("openscad.com") or shutil.which("openscad")
        for units, depth in ((1, 21), (1, 27), (1.5, 27), (3, 27)):
            for repeats in (1, 2, 3):
                length = 75 * repeats
                folder = parts / f"oobb_part_wire_trunking_upright_{slugify(units)}_width_{5*repeats}_height_{depth}_mm_depth"
                with self.subTest(width=units, length=length), TemporaryDirectory() as tmp:
                    target = Path(tmp) / "base.off"
                    subprocess.run([openscad, "--hardwarnings", "-o", str(target), "-D", 'piece="base"',
                                    str(folder / "3dpr.scad")], check=True, capture_output=True)
                    upright = trimesh.load_mesh(target)
                    self.assertTrue(upright.is_volume)
                    base = rotated(translated(upright, [0, -depth/2, 0]), -pi/2, [1, 0, 0])
                    # The rim defines the pitch. Each interior slot moves 1 mm lengthwise
                    # per mm of height; the terminal opening stays fixed down to the sill.
                    for z in (8.0, depth-6.0, depth-0.2):
                        section = base.section(plane_normal=[0,0,1], plane_origin=[0,0,z])
                        self.assertEqual(len(section.discrete), 2*repeats)
                        for side in (-1, 1):
                            spans = sorted((ring[:,1].min(), ring[:,1].max()) for ring in section.discrete
                                           if side*ring[:,0].mean() > 0)
                            self.assertEqual(len(spans), repeats)
                            start = 0
                            for index, span in enumerate(spans):
                                stop = 75*index+60
                                if index < repeats-1:
                                    stop -= depth-z
                                np.testing.assert_allclose(span, [start, stop], atol=0.001)
                                start = stop+15

    @unittest.skipUnless(shutil.which("openscad.com") or shutil.which("openscad"), "OpenSCAD required")
    def test_seated_width_and_floor_hardware(self):
        parts = Path(__file__).resolve().parents[1] / "parts"
        openscad = shutil.which("openscad.com") or shutil.which("openscad")
        for units, depth in ((1, 21), (1, 27), (1.5, 27), (3, 27)):
            folder = parts / f"oobb_part_wire_trunking_upright_{slugify(units)}_width_5_height_{depth}_mm_depth"
            with self.subTest(width=units), TemporaryDirectory() as tmp:
                def solid(piece, seated=False, stroke=None):
                    path = Path(tmp) / f"{piece}.off"
                    args = [openscad, "--hardwarnings", "-o", str(path), "-D", f'piece="{piece}"']
                    if seated:
                        args.extend(["-D", "$trunking_seated=true"])
                    if stroke is not None:
                        args.extend(["-D", f"$trunking_snap_stroke={stroke}"])
                    process = subprocess.run([*args, str(folder / "3dpr.scad")], check=True, capture_output=True)
                    self.assertNotIn(b"ERROR:", process.stderr)
                    return trimesh.load_mesh(path)

                base = rotated(translated(solid("base", seated=True), [0, -depth/2, 0]), -pi/2, [1, 0, 0])
                cap = translated(rotated(solid("cap"), pi, [0, 1, 0]), [0, 37.5, depth+1.6])
                np.testing.assert_allclose(cap.extents, [units*15, 74.6, 7.5 if units == 1 else 10.5], atol=0.001)
                np.testing.assert_allclose(base.extents, [units*15, 75, depth], atol=0.001)
                self.assertLess(overlap(base, cap), 0.001)
                self.assertGreater(overlap(base, translated(cap, [0, 0, 0.8])), 1)
                # Measure upward from the open skirt edge in assembly coordinates.
                open_edge = cap.bounds[0, 2]
                if units == 1:
                    sill = 7.5
                    clearance = 7.6 if depth == 21 else 13.6
                    self.assertAlmostEqual(open_edge-sill, clearance, places=3)
                    # A wire crossing the terminal slot clears both the sill and the fitted lid.
                    wire = trimesh.creation.cylinder(radius=(clearance-0.4)/2, height=20)
                    wire = translated(rotated(wire, pi/2, [0,1,0]), [0,67.5,sill+clearance/2])
                    self.assertLess(overlap(base,wire),0.001)
                    self.assertLess(overlap(cap,wire),0.001)
                locking_start = open_edge + 0.6
                neck_height = open_edge
                for side in (-1, 1):
                    nose = units*7.5 - 3.0
                    points = [[side*(nose+0.01), 25, open_edge+h] for h in (-0.05, 0.05, 0.55, 0.65, 5)]
                    self.assertEqual(cap.contains(points).tolist(), [False, True, True, False, False])
                    # The tip, ridge face and skirt wall terminate in the same plane.
                    for x in (nose+0.02, nose+1.5, units*7.5-0.1):
                        self.assertEqual(cap.contains([[side*x,25,open_edge+h] for h in (-0.02,0.02)]).tolist(),
                                         [False, True])
                def profile(mesh):
                    section = mesh.section(plane_origin=[0, 15, 0], plane_normal=[0, 1, 0])
                    self.assertEqual(len(section.discrete), 1)
                    outline = Polygon(section.discrete[0][:, [0, 2]])
                    self.assertTrue(outline.is_valid)
                    return outline

                # Compare the complete seated mating flank, including both endpoints.
                seated_section = profile(base)
                cap_section = profile(cap)
                nose = units*7.5-3
                runout = 3-0.82
                crest_height = locking_start+runout
                for side in (-1,1):
                    for offset in np.linspace(0,runout,15):
                        point = (side*(nose+offset),locking_start+offset)
                        self.assertLess(seated_section.boundary.distance(Point(point)),0.0001)
                        self.assertLess(cap_section.boundary.distance(Point(point)),0.0001)

                # Sweep the entire cap cross-section continuously through its insertion path.
                outline = np.asarray(profile(cap).exterior.coords)
                up = [0, cap.extents[2]+1]
                sweep = [Polygon(outline), Polygon(outline+up)]
                for a, b in zip(outline, outline[1:]):
                    if abs(a[0]-b[0]) > 1e-8:
                        sweep.append(Polygon([a, b, b+up, a+up]))
                cap_path = unary_union(sweep)
                for stroke in (0, 0.75, 1.5, 2.25, 2.9, 3):
                    finger = rotated(translated(solid("base", stroke=stroke), [0,-depth/2,0]), -pi/2, [1,0,0])
                    self.assertTrue(finger.is_volume)
                    section = profile(finger)
                    # Place the open ridge at the corresponding point on the ramp.
                    # Contact drives the stroke without another surface blocking the cap.
                    entry_z = depth-(stroke+0.2)/3.2*(depth-crest_height)
                    descending = translate(cap_section, yoff=entry_z-open_edge)
                    self.assertLess(section.intersection(descending).area, 0.0001)
                    self.assertLess(section.boundary.distance(Point(nose,entry_z)), 0.0001)
                    if stroke == 0:
                        self.assertAlmostEqual(section.bounds[2]-nose, 3.0, places=3)
                        # At the top the ridge clears the tip. As it descends the ramp
                        # supplies the entire inward stroke before reaching the crest.
                        for fraction in (0.01, 0.3, 0.7, 1.0):
                            z = depth + fraction*(crest_height-depth)
                            cut = section.intersection(LineString([(0,z),(units*15,z)]))
                            self.assertAlmostEqual(cut.bounds[2],nose-0.2+fraction*3.2,places=3)
                        # Measure normal to both tooth flanks in the printed part.
                        for low, high in ((locking_start+0.3,crest_height-0.3),
                                          (crest_height+0.5,depth-0.5)):
                            endpoints = []
                            for z in (low,high):
                                cut = section.intersection(LineString([(0,z),(units*15,z)]))
                                endpoints.append(np.array([cut.bounds[2],z]))
                            delta = endpoints[1]-endpoints[0]
                            normal = np.array([-delta[1],delta[0]])/np.linalg.norm(delta)
                            mid = np.mean(endpoints,axis=0)
                            thickness = section.intersection(LineString([mid-0.1*normal,mid+1.3*normal]))
                            self.assertAlmostEqual(thickness.length,0.82,places=3)
                        neck_cut = section.intersection(LineString([(0,neck_height),(units*15,neck_height)]))
                        shaft_slope = (neck_cut.bounds[2]-units*7.5)/(neck_height-1.6)
                        self.assertLess(shaft_slope,0)
                        for z in (1.7, 4, 7.49, 7.51, 10, neck_height-0.8):
                            outer = units*7.5 + shaft_slope*(z-1.6)
                            for side in (-1, 1):
                                cut = LineString([(0,z), (side*units*15,z)])
                                wall = section.intersection(cut)
                                # Horizontal slices of a sloped 0.82 mm wall are wider.
                                self.assertAlmostEqual(wall.length, 0.82*np.hypot(1,shaft_slope), places=3)
                                self.assertAlmostEqual(max(abs(x) for x,_ in wall.coords), outer, places=3)
                    interference = section.intersection(cap_path).area
                    if stroke == 3:
                        self.assertLess(interference, 0.0001)
                        # Both walls must still be separate all the way above the sill.
                        self.assertFalse(section.intersects(LineString([(0,1.61),(0,depth)])))
                        # The solid sill also moves inward at full squeeze.
                        free_sill_x = units*7.5 + shaft_slope*(7.4-1.6)
                        sill_cut = section.intersection(LineString([(0,7.4),(units*15,7.4)]))
                        self.assertLess(sill_cut.bounds[2], free_sill_x-0.1)
                        pressed = finger
                    else:
                        self.assertGreater(interference, 0.0001)
                key = solid("joiner")
                screw = translated(rotated(solid("screw_joiner"), pi, [1, 0, 0]), [0, 0, 7])
                key_x = (3.65+units*7.5-0.82)/2 if units < 3 else 11.25
                for end, inward in ((0, 1), (75, -1)):
                    axis = end + inward*5
                    self.assertEqual(base.contains([[2.7,axis,2.9], [2.7,axis,4.9], [1.7,axis,4.9]]).tolist(),
                                     [False, True, False])
                    joiner = translated(screw, [0, end, 0])
                    self.assertLess(overlap(base, joiner), 0.001)
                    self.assertLess(overlap(pressed, joiner), 0.001)
                    for side in (-1, 1):
                        installed = translated(key, [side*key_x, end, 0])
                        self.assertLess(overlap(base, installed), 0.001)
                        self.assertLess(overlap(joiner, installed), 0.001)
                        self.assertGreater(overlap(translated(base, [0, inward, 0]), installed), 0.05)
                        self.assertGreater(overlap(base, translated(installed, [0, 0, 0.6])), 0.005)


class PublishedTrunkingTests(unittest.TestCase):
    def test_base_down_straight_walls_slots_and_seams(self):
        from working_3mf import ROOT, designs

        for record, identity, _ in designs(filter="_base_down_"):
            folder = ROOT/"parts"/identity
            half = 7.5*record["width"]
            length = 15*record["height"]
            depth = record["depth"]
            pitch = 15*record["slot_pitch_units"]
            with self.subTest(part=identity):
                base = trimesh.load_mesh(folder/"3dpr_base.stl")
                np.testing.assert_allclose(base.bounds, [[-half,-length/2,0],[half,length/2,depth]], atol=0.001)
                # Both sides must keep exactly the same open intervals from sill to rim.
                expected = [(y-length/2,y+pitch-15-length/2) for y in range(0,length,pitch)]
                for z in (7.51, 10, depth-0.1):
                    rings = base.section([0,0,1],[0,0,z]).discrete
                    for sign in (-1,1):
                        walls = [ring for ring in rings if sign*ring[:,0].mean()>0]
                        spans = sorted((ring[:,1].min(),ring[:,1].max()) for ring in walls)
                        np.testing.assert_allclose(spans, expected, atol=0.001)
                        if z <= 10:
                            for ring in walls:
                                x = sign*ring[:,0]
                                np.testing.assert_allclose([x.min(),x.max()],[half-1.23,half],atol=0.001)
                # Check the five-line sill below the last slot and the three-line shaft.
                for y,thickness in ((-length/2+7.5,1.23),(length/2-7.5,2.05)):
                    section = base.section([0,1,0],[0,y,0])
                    cut = LineString([(0,6),(half+1,6)])
                    spans = [Polygon(ring[:,[0,2]]).intersection(cut).length for ring in section.discrete]
                    self.assertAlmostEqual(max(spans),thickness,places=3)
                lid = trimesh.load_mesh(folder/"3dpr_cap.stl")
                lid = translated(rotated(lid,pi,[0,1,0]),[0,0,depth+1.6])
                self.assertLess(overlap(base,lid),0.001)
                self.assertGreater(overlap(base,translated(lid,[0,0,0.8])),1)
                # Use the hardware from an existing upright run on both new ends.
                if length == 90:
                    ref = ROOT/"parts"/f"oobb_part_wire_trunking_upright_{slugify(record['width'])}_width_5_height_{depth}_mm_depth"
                    key = trimesh.load_mesh(ref/"3dpr_link.stl")
                    screw = rotated(trimesh.load_mesh(ref/"3dpr_screw_joiner.stl"),pi,[1,0,0])
                    key_x = (3.65+half-0.82)/2 if half<15 else half/2
                    for end in (-length/2,length/2):
                        self.assertLess(overlap(base,translated(screw,[0,end,7])),0.001)
                        for x in (-key_x,key_x):
                            installed = translated(key,[x,end,0])
                            self.assertLess(overlap(base,installed),0.001)
                            self.assertGreater(overlap(base,translated(installed,[0,0,0.6])),0.005)

    def test_upward_bend_fits_straight_runs_at_both_ports(self):
        from working_3mf import ROOT, designs
        from working_trunking_upright import rise_dimensions

        for record, identity, _ in designs(filter="_rise_"):
            depth = record["depth"]
            half = record["width"]*7.5
            hood = half+record["skirt_wall_mm"]+0.3
            corner, arm = rise_dimensions(**record)
            key_x = (3.65+half-0.82)/2 if record.get("compact_floor_keys") else half/2
            folder = ROOT/"parts"/identity
            straight = ROOT/"parts"/f"oobb_part_wire_trunking_upright_{slugify(record['width'])}_width_5_height_{depth}_mm_depth"

            def mesh(part, piece):
                return trimesh.load_mesh(part/f"3dpr_{piece}.stl")

            def restore(piece, offset):
                return rotated(translated(mesh(folder,piece),[0,0,-offset]),pi/2,[0,1,0])

            base = restore("base",half)
            lid = restore("cap",hood)
            run = rotated(translated(mesh(straight,"base"),[0,-depth/2,0]),-pi/2,[1,0,0])
            run_lid = translated(rotated(mesh(straight,"cap"),pi,[0,1,0]),[0,37.5,depth+1.6])
            screw = translated(rotated(mesh(folder,"screw_joiner"),pi,[1,0,0]),[0,0,7])
            key = mesh(folder,"link")
            with self.subTest(part=identity):
                self.assertLess(overlap(base,lid),0.001)
                self.assertGreater(overlap(base,translated(lid,[0,-0.45,0.45])),1)
                np.testing.assert_allclose(base.bounds[:,1:], [[-arm,0],[corner,corner+arm]],atol=0.001)
                # Both exterior floor planes reach the right-angle corner.
                self.assertTrue(base.contains([[0,corner-2,0.5],[0,corner-0.5,2]]).all())
                for upper in (False,True):
                    def at_port(part):
                        positioned = translated(part,[0,arm if upper else -arm,0])
                        if upper:
                            return translated(rotated(positioned,pi/2,[1,0,0]),[0,corner,corner])
                        return positioned

                    offset = [0,0 if upper else -75,0]
                    self.assertLess(overlap(base,at_port(translated(run,offset))),0.001)
                    self.assertLess(overlap(lid,at_port(translated(run_lid,offset))),0.001)
                    self.assertLess(overlap(base,at_port(screw)),0.001)
                    self.assertGreater(overlap(base,at_port(translated(screw,[0,0,-0.1]))),1)
                    for side in (-1,1):
                        fitted = at_port(translated(key,[side*key_x,0,0]))
                        self.assertLess(overlap(base,fitted),0.001)
                        pull = [0,0,1] if upper else [0,-1,0]
                        self.assertGreater(overlap(base,translated(fitted,pull)),0.05)
                    # The hood overlaps the straight lid by 3 mm past its 0.2 mm setback.
                    direction = 1 if upper else -1
                    for distance, expected in ((3.15,True),(3.25,False)):
                        probe = at_port(trimesh.points.PointCloud([[0,direction*distance,depth+2.2]]))
                        self.assertEqual(bool(lid.contains(probe.vertices)[0]),expected)

    def test_print_orientations_and_round_mounting_holes(self):
        from working_3mf import ROOT, designs
        from working_oomp_populate import RUN_KINDS
        from working_trunking import fixing_centres

        for record, identity, _ in designs():
            folder = ROOT / "parts" / identity
            with self.subTest(part=identity):
                bodies = trimesh.load_mesh(folder / "3dpr.stl").split(only_watertight=False, repair=False)
                self.assertEqual(len(bodies), len(record["printed_pieces"]))
                self.assertTrue(all(mesh.is_volume for mesh in bodies))
                np.testing.assert_allclose([mesh.bounds[0,2] for mesh in bodies], 0, atol=0.001)
                if record["trunking_kind"] in ("upright_bend", "upright_tee", "upright_cross"):
                    self.check_mounting_holes(trimesh.load_mesh(folder / "3dpr_base.stl"), [0])
                if record["trunking_kind"] not in RUN_KINDS:
                    continue
                depth = record["depth"]
                length = 15 * record["height"]
                base = trimesh.load_mesh(folder / "3dpr_base.stl")
                if record["trunking_kind"] == "upright_run":
                    np.testing.assert_allclose(base.bounds[:,2], [0,length], atol=0.001)
                    base = rotated(translated(base, [0,-depth/2,0]), -pi/2, [1,0,0])
                else:
                    base = translated(base,[0,length/2,0])
                self.check_mounting_holes(base, [y+length/2 for y in fixing_centres(length)])
                lid = trimesh.load_mesh(folder / "3dpr_cap.stl")
                np.testing.assert_allclose(lid.extents, [15*record["width"],length-0.4,record["straight_cap_depth_mm"]], atol=0.001)

    def test_low_sill_has_two_extra_lines_at_the_feet_of_the_slots(self):
        from working_3mf import ROOT, designs
        for rec,identity,_ in designs():
            if rec["trunking_kind"] != "upright_run":
                continue
            depth = rec["depth"]
            length = rec["height"]*15
            base = trimesh.load_mesh(ROOT/"parts"/identity/"3dpr_base.stl")
            base = rotated(translated(base,[0,-depth/2,0]),-pi/2,[1,0,0])
            def wall_width(y):
                section = base.section(plane_origin=[0,y,0],plane_normal=[0,1,0])
                ray = LineString([(0,6),(50,6)])
                return max(Polygon(ring[:,[0,2]]).intersection(ray).length for ring in section.discrete)
            # Compare planes at a common height, clear of the central mounting hardware.
            with self.subTest(part=identity):
                ordinary = wall_width(12)
                thick = wall_width(length-16)
                self.assertAlmostEqual(thick/ordinary,2,places=2)
                self.assertAlmostEqual(wall_width(2)/ordinary,2,places=2)
                self.assertAlmostEqual(wall_width(length-21),ordinary,places=3)
                for start in range(60,int(length)-16,75):
                    foot = start-(depth-7.5)
                    for y in (foot-3,foot+7.5,foot+18):
                        self.assertAlmostEqual(wall_width(y),thick,places=3)
                    self.assertAlmostEqual(wall_width(foot-6),ordinary,places=3)

    def check_mounting_holes(self, base, stations):
        # OOBB M6 print clearance is 6.5 mm throughout the 1.6 mm floor.
        axes = [[0,y,-1] for y in stations]
        self.assertFalse(base.ray.intersects_any(axes, [[0,0,1]]*len(axes)).any())
        for z in (0.05, 1.55):
            section = base.section(plane_normal=[0, 0, 1], plane_origin=[0, 0, z])
            for y in stations:
                rings = [ring[:, :2] for ring in section.discrete if np.max(np.abs(ring[:, :2]-[0,y])) < 4]
                self.assertEqual(len(rings), 1)
                radii = np.linalg.norm(rings[0] - [0, y], axis=1)
                np.testing.assert_allclose(radii, 3.25, atol=0.009)
        # Solid immediately outside the hole, flush with the rest of the floor.
        for y in stations:
            self.assertEqual(base.contains([[3.9,y,1.55],[3.9,y,1.65]]).tolist(), [True,False])

    def test_small_keys_use_the_available_floor_space(self):
        from working_3mf import ROOT, designs

        for record, identity, _ in designs():
            if not record.get("compact_floor_keys"):
                continue
            with self.subTest(part=identity):
                key = trimesh.load_mesh(ROOT/"parts"/identity/"3dpr_link.stl")
                self.assertTrue(key.is_volume)
                self.assertGreater(key.extents[1], 14)
                self.assertAlmostEqual(key.extents[2], 2.4, places=3)
                mid = key.section([0,1,0],[0,0,0]).discrete
                self.assertEqual(len(mid), 1)
                width = record["width"]
                self.assertAlmostEqual(np.ptp(mid[0][:,0]), 1.65 if width==1 else 3, places=3)
                self.assertAlmostEqual(key.extents[0], 2.87 if width==1 else 5.52, places=3)


    def test_fitting_latches_hardware_and_overlapping_lids(self):
        from working_3mf import ROOT, designs
        from working_trunking_fittings import fitting_plan

        for record, identity, _ in designs():
            kind = record["trunking_kind"].removeprefix("upright_")
            if kind in ("run", "base_down_run", "rise", "zip_tie", "zip_tie_cap"):
                continue
            width, depth = record["width"], record["depth"]
            key_x = (3.65+width*7.5-0.82)/2 if width < 3 else 11.25
            folder = ROOT / "parts" / identity
            straight = ROOT / "parts" / f"oobb_part_wire_trunking_upright_{slugify(width)}_width_5_height_{depth}_mm_depth"
            def mesh(folder, piece):
                return trimesh.load_mesh(folder / f"3dpr_{piece}.stl")

            base = mesh(folder,"base")
            integrated = kind == "end"
            if integrated:
                self.assertFalse((folder/"3dpr_cap.stl").exists())
                base = translated(rotated(base, pi, [0,1,0]), [0,0,depth+3.5])
                lid = base
            else:
                lid = translated(rotated(mesh(folder,"cap"), pi, [0,1,0]), [0,0,depth+3.5])
            straight_lid = translated(rotated(mesh(straight,"cap"), pi, [0,1,0]), [0,37.5,depth+1.6])
            key = mesh(straight,"link")
            screw = translated(rotated(mesh(straight,"screw_joiner"), pi, [1,0,0]), [0,0,7])
            with self.subTest(part=identity):
                if integrated:
                    ports = [(0,0,0,-1)]
                    self.assertLess(base.bounds[1,1],15)
                    self.assertGreater(base.bounds[1,1],9.9)
                    self.assertAlmostEqual(base.bounds[0,1],-3.2,places=3)
                    # The straight lid enters below the hood. The adapter slides in from the mouth.
                    for offset in (0,2,5,10):
                        self.assertLess(overlap(base,translated(screw,[0,-offset,0])),0.001)
                    self.assertEqual(base.contains([[0,5,depth+2.7],[3.95,5,depth+2.7],
                                                   [2.7,5,2.35],[2.7,5,3.1]]).tolist(),
                                     [False,True,False,True])
                else:
                    self.assertLess(overlap(base,lid),0.001)
                    self.assertGreater(overlap(base,translated(lid,[0,0,0.5])),1)
                    _, ports = fitting_plan(kind,width=width)
                for x,y,dx,dy in ports:
                    with self.subTest(port=(x,y)):
                        def at_port(body):
                            return translated(rotated(body,np.arctan2(-dx,dy),[0,0,1]),[x,y,0])
                        neighbour = at_port(straight_lid)
                        self.assertLess(overlap(lid,neighbour),0.001)
                        self.assertLess(overlap(base,neighbour),0.001)
                        # Port roof projects 3 mm over the adjacent straight lid and clears it by 0.3 mm.
                        probe = [[x+3.15*dx,y+3.15*dy,depth+2.1],[x+3.25*dx,y+3.25*dy,depth+2.1]]
                        self.assertEqual(lid.contains(probe).tolist(),[True,False])
                        if kind in ("tee","cross"):
                            # The slot crosses the skirt, ends below the intact roof and leaves teeth on the tab.
                            for side in (-1,1):
                                def latch_point(inset, offset, z):
                                    return [x-inset*dx+side*dy*offset,y-inset*dy-side*dx*offset,z]
                                tip = width*7.5-3
                                edge = depth+1.6-record["straight_cap_depth_mm"]
                                probe = [latch_point(t,tip+0.3,edge+0.2) for t in (9,12,14)]
                                self.assertEqual(lid.contains(probe).tolist(),[True,False,False])
                                self.assertTrue(lid.contains([latch_point(12,width*7.5-0.35,depth+1)])[0])
                        bridge = at_port(screw)
                        self.assertLess(overlap(base,bridge),0.001)
                        self.assertGreater(overlap(base,translated(bridge,[0,0,-0.1])),1)
                        for sign in (-1,1):
                            seated_key = at_port(translated(key,[sign*key_x,0,0]))
                            self.assertLess(overlap(base,seated_key),0.001)
                            self.assertGreater(overlap(translated(base,[-dx,-dy,0]),seated_key),0.05)
