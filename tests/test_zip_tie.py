"""Fit tests use the released mesh in its print orientation, in millimetres."""
import unittest
from xml.etree import ElementTree as ET
from zipfile import ZipFile
import json

import numpy as np
import trimesh

from working_3mf import ROOT, designs
from working_zip_tie import VECTORS, layout
from working_zip_tie_render import strap


def volume_in(part, probe):
    common = part.intersection(probe, engine="manifold")
    if common.is_empty:
        return 0
    # Coplanar contact can leave triangles with no enclosed mass. Calculate
    # signed tetrahedral volume directly so no centre of mass is required.
    return abs(np.linalg.det(common.triangles).sum()/6)


class StripTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        record, identity, _ = next(designs(filter="_zip_tie_2_width_5_height_9_mm_depth"))
        cls.p = layout(**record)
        cls.folder = ROOT / "parts" / identity
        cls.part = trimesh.load_mesh(cls.folder / "3dpr.stl")

    def test_one_flat_part(self):
        self.assertTrue(self.part.is_volume)
        self.assertEqual(self.part.body_count, 1)
        np.testing.assert_allclose(self.part.bounds, [[-15,0,0],[15,87,9]], atol=0.001)
        self.assertEqual(self.p.mounts, [32.5,62.5])
        self.assertEqual(self.p.passages, [17.5,47.5])
        for y in self.p.passages:
            tie = trimesh.creation.box([34,4.8,1.5]).apply_translation([0,y,1.5])
            self.assertAlmostEqual(volume_in(self.part,tie),0)
            self.assertGreater(volume_in(self.part,tie.apply_translation([0,0,1.5])),50)

    def test_puzzle_shoulders(self):
        mate = self.part.copy().apply_translation([0,75,0])
        self.assertAlmostEqual(volume_in(self.part,mate),0)
        for z in (1,3,5):
            self.assertAlmostEqual(volume_in(self.part,mate.copy().apply_translation([0,0,z])),0)
        self.assertGreater(volume_in(self.part,mate.apply_translation([0,1,0])),1)

    def test_m3_lock_and_mounts(self):
        # 6 mm head, 90° included angle, 3 mm shank. Countersunk length includes head.
        body = trimesh.creation.revolve([[0,1],[1.5,1],[1.5,7.35],[3,8.85],[3,9],[0,9]])
        through = trimesh.creation.cylinder(radius=1.5,height=12).apply_translation([0,0,4])
        for y in [6,32.5,62.5]:
            for probe in (body,through):
                self.assertAlmostEqual(volume_in(self.part,probe.copy().apply_translation([0,y,0])),0)
            self.assertGreater(volume_in(self.part,body.copy().apply_translation([0,y,-1])),1)
        screw = body.copy().apply_translation([0,81,0])
        self.assertAlmostEqual(volume_in(self.part,screw),0)
        nut = trimesh.creation.cylinder(radius=5.5/np.sqrt(3),height=2.4,sections=6)
        nut.apply_translation([0,81,2.6])
        self.assertAlmostEqual(volume_in(self.part,nut),0)
        self.assertAlmostEqual(nut.bounds[0,2]-screw.bounds[0,2],0.4)
        self.assertGreater(volume_in(self.part,nut.copy().apply_translation([0,0,0.3])),1)
        nut.apply_transform(trimesh.transformations.rotation_matrix(np.pi/6,[0,0,1],[0,81,0]))
        self.assertGreater(volume_in(self.part,nut),0)

    def test_family_ports_and_passages(self):
        for record,identity,_ in designs(filter="zip_tie"):
            if record["trunking_kind"] != "zip_tie":
                continue
            with self.subTest(part=identity):
                p = layout(**record)
                m = trimesh.load_mesh(ROOT/"parts"/identity/"3dpr.stl")
                self.assertTrue(m.is_volume)
                self.assertEqual(m.body_count,1)
                incoming = self.part.copy().apply_translation([0,-75,0])
                self.assertAlmostEqual(volume_in(m,incoming),0,places=4)
                self.assertGreater(volume_in(m,incoming.apply_translation([0,-1,0])),1)
                axes = [(0,y,0) for y in p.passages]
                for x,y,angle in p.ports:
                    dx,dy = VECTORS[angle]
                    rotation = trimesh.transformations.rotation_matrix(np.deg2rad(angle),[0,0,1])
                    following = self.part.copy().apply_transform(rotation).apply_translation([x,y,0])
                    self.assertAlmostEqual(volume_in(m,following),0,places=4)
                    self.assertGreater(volume_in(m,following.apply_translation([dx,dy,0])),1)
                    centre = [x+6*dx,y+6*dy,2.6]
                    nut = trimesh.creation.cylinder(radius=5.5/np.sqrt(3),height=2.4,sections=6)
                    nut.apply_transform(rotation).apply_translation(centre)
                    self.assertAlmostEqual(volume_in(m,nut),0,places=4)
                    # Probe both 0.3 mm steps of the OOBB overhang relief outside the bore.
                    for u,v,z in ((0,2.4,.15),(1.5,1.5,.45)):
                        probe = trimesh.creation.box([.2,.2,.2])
                        probe.apply_translation([u,v,p.nut_seat_mm+z]).apply_transform(rotation)
                        probe.apply_translation([centre[0],centre[1],0])
                        self.assertAlmostEqual(volume_in(m,probe),0,places=4)
                        self.assertAlmostEqual(volume_in(m,probe.apply_translation([0,0,.3])),.008,places=4)
                    if p.fitting:
                        axes.append((x-dx*p.first_passage_mm,y-dy*p.first_passage_mm,angle))
                for x,y,angle in axes:
                    tie = trimesh.creation.box([34,4.8,1.5])
                    tie.apply_transform(trimesh.transformations.rotation_matrix(np.deg2rad(angle),[0,0,1]))
                    self.assertAlmostEqual(volume_in(m,tie.apply_translation([x,y,1.5])),0,places=4)
                    # Check the full 4.8 x 1.5 mm band, including both returns.
                    wrap = strap(p)
                    self.assertTrue(wrap.is_volume)
                    np.testing.assert_allclose(wrap.bounds[:,1],[-14.9,14.9],atol=.001)
                    wrap.apply_transform(trimesh.transformations.rotation_matrix(np.deg2rad(angle+90),[0,0,1]))
                    self.assertLess(volume_in(m,wrap.apply_translation([x,y,0])),.001)
                    # Isolate this arm. A centre cut through a cross can also hit other arms.
                    normal = np.array([*VECTORS[angle],0])
                    section = m.section(normal,[x,y,0])
                    points = section.vertices - [x,y,0]
                    transverse = points @ np.array([normal[1],-normal[0],0])
                    np.testing.assert_allclose([transverse.min(),transverse.max()],[-13.4,13.4],atol=.001)
                    # Each side has quarter-circle returns above and below the straight land.
                    for sign in (-1,1):
                        for zc,up in ((5.5,-1),(6.5,1)):
                            dx = sign*transverse-10.9
                            dz = up*(points[:,2]-zc)
                            arc = (dx>0.01) & (dz>0.01)
                            self.assertGreaterEqual(arc.sum(),15)
                            np.testing.assert_allclose(np.hypot(dx[arc],dz[arc]),2.5,atol=.004)

    def test_reject_unprintable_tie_recess(self):
        for key,value in (("tie_side_clearance_mm",-.1),("tie_bend_radius_mm",3.1)):
            with self.assertRaisesRegex(ValueError,"Tie recess"):
                layout(**{**vars(self.p),key:value})

    def test_print_lengths(self):
        for r,i,_ in designs(filter="zip_tie"):
            if r["trunking_kind"] != "zip_tie":
                continue
            p = layout(**r)
            if p.fitting or p.height==5:
                continue
            m = trimesh.load_mesh(ROOT/"parts"/i/"3dpr.stl")
            self.assertIn((p.height,p.print_angle_deg),[(16,0),(21,45)])
            m.apply_transform(trimesh.transformations.rotation_matrix(np.deg2rad(p.print_angle_deg),[0,0,1]))
            size = max(m.extents[:2])
            self.assertLessEqual(size,256-2*p.bed_margin_mm)
            self.assertGreater(size+p.pitch_mm*np.cos(np.deg2rad(p.print_angle_deg)),256)

    def test_layered_builds_are_zip_tie_only(self):
        for r,i,_ in designs():
            folder = ROOT/"parts"/i
            path = folder/"3dpr_layered.3mf"
            if r["trunking_kind"]!="zip_tie":
                self.assertFalse(path.exists())
                continue
            with self.subTest(part=i),ZipFile(path) as archive:
                profile = json.loads(archive.read("Metadata/project_settings.config"))
                self.assertEqual(profile["enable_support"],"0")
                self.assertEqual([profile["filament_type"][j-1] for j in [2,4]],["PLA","PETG"])
                config = ET.fromstring(archive.read("Metadata/model_settings.config"))
                obj, = config.findall("object")
                roles = {}
                for part in obj.findall("part"):
                    name = part.find("metadata[@key='name']").get("value").split(" - ")[0]
                    roles[name] = int(part.find("metadata[@key='extruder']").get("value"))
                self.assertEqual(len(obj.findall("part")),5)
                for n,slot in enumerate([2,4,2,4,2],1):
                    self.assertEqual(roles[f"{n} part"],slot)
                stack = trimesh.load_mesh(folder/"3dpr_layered.stl")
                self.assertTrue(stack.is_volume)
                np.testing.assert_allclose(stack.bounds[:,2],[0,45],atol=.001)
                single = trimesh.load_mesh(folder/"3dpr.stl")
                np.testing.assert_allclose(stack.volume,5*single.volume,rtol=1e-5)
