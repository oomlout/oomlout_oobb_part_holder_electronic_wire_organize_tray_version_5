"""Verify actual published meshes at the board, at each hook and at every port."""
import unittest
from xml.etree import ElementTree as ET
from zipfile import ZipFile
import numpy as np
import trimesh

from working_3mf import ROOT, designs
from working_zip_tie_cap import cap_layout
from working_zip_tie_render import strap


def common(a,b):
    overlap = a.intersection(b,engine="manifold")
    return 0 if overlap.is_empty else abs(np.linalg.det(overlap.triangles).sum()/6)


def rotated(mesh,angle,axis):
    return mesh.copy().apply_transform(trimesh.transformations.rotation_matrix(np.deg2rad(angle),axis))


def on_port(mesh,p,angle):
    return rotated(mesh.copy().apply_translation([0,p.base.hub,0]),angle,[0,0,1]).apply_translation([0,p.base.hub,0])


def installed_base(p):
    rail = trimesh.load_mesh(ROOT/"parts"/p.base_id/"3dpr.stl")
    return trimesh.util.concatenate([rail.copy().apply_translation([0,i*p.strip_length,0])
                                      for i in range(p.base_count)])


class ZipTieCaps(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.caps = {}
        for record,identity,_ in designs(filter="9_mm_depth_cap_"):
            p = cap_layout(**record)
            folder = ROOT/"parts"/identity
            assembled = []
            for i,spec in enumerate(p.printed_pieces):
                mesh = trimesh.load_mesh(folder/(spec["source"]+".stl"))
                if p.base.fitting:
                    part = rotated(mesh,180,[1,0,0]).apply_translation([0,0,p.installed_height])
                else:
                    part = rotated(mesh,-90,[1,0,0]).apply_translation([0,p.ranges[i][0],0])
                assembled.append(part)
            cls.caps[identity] = p,trimesh.util.concatenate(assembled)

    def test_catalogue_and_print(self):
        bases = {identity for record,identity,_ in designs() if record["trunking_kind"]=="zip_tie"}
        for base in bases:
            profiles = {p.cap_profile for p,m in self.caps.values() if p.base_id==base}
            self.assertEqual(profiles,{"straight_wall","stepped_4_width"})
        for identity,(p,cover) in self.caps.items():
            with self.subTest(identity=identity):
                prefix = p.base_id
                if p.base_count>1:
                    prefix = prefix.replace(f"_{p.base.height}_height_",f"_{p.height}_height_")
                self.assertTrue(identity.startswith(prefix+"_cap_"))
                expected = 45 if p.roof_width_units else 25
                self.assertTrue(identity.endswith(f"_{expected}_mm_depth"))
                self.assertEqual(p.depth,expected)
                self.assertTrue(cover.is_volume)
                self.assertEqual(cover.body_count,len(p.printed_pieces))
                np.testing.assert_allclose(cover.bounds[:,2],[0,p.installed_height],atol=.001)
                rail = installed_base(p)
                self.assertAlmostEqual(common(rail,cover),0,places=4)
                if p.base.fitting:
                    continue
                self.assertLessEqual(max(b-a for a,b in p.ranges),250)
                self.assertAlmostEqual(cover.extents[0],60 if p.roof_width_units else 33.16,places=3)
                self.assertAlmostEqual(cover.extents[2],expected,places=3)
                for y in p.base.passages:
                    for side in (-1,1):
                        probe = trimesh.creation.box([.3,.4,.25]).apply_translation([side*(p.tip+.3),y+1.7,2.55])
                        self.assertEqual(common(probe,cover)>.01,y in p.hooks)
                for a,b in p.ranges:
                    # A seated hook has running clearance. Lifting the section must catch.
                    piece = next(body for body in cover.split() if abs(body.bounds[0,1]-a)<.001)
                    self.assertGreater(common(rail,piece.apply_translation([0,0,.7])),1)
                # Both ends have the same receiver even when printed as separate pieces.
                for y in (p.window_offset_mm,p.base.l-p.window_offset_mm):
                    for side in (-1,1):
                        box = trimesh.creation.box([2,p.window_width_mm-.05,p.window_height_mm-.05])
                        box.apply_translation([side*(p.top-.6),y,p.window_bottom_mm+p.window_height_mm/2])
                        self.assertAlmostEqual(common(box,cover),0,places=4)

    def test_lower_returns(self):
        for identity,(p,cover) in self.caps.items():
            if p.base.fitting or p.roof_width_units:
                continue
            with self.subTest(identity=identity):
                self.assertAlmostEqual(p.foot_engagement_mm,.55)
                b = p.base
                rail = installed_base(p)
                # Probe a solid land near midspan. The exact midpoint can be a
                # tie recess, where the lip must leave room for the band.
                for a,z in p.ranges:
                    land = min((y for y in b.mounts if a<y<z),key=lambda y:abs(y-(a+z)/2))
                    for side in (-1,1):
                        box = trimesh.creation.box([3,4,2.5]).apply_translation(
                            [side*b.w/2,land,1])
                        foot = cover.intersection(box,engine="manifold")
                        self.assertAlmostEqual(common(foot,rail),0,places=4)
                        self.assertGreater(common(foot.apply_translation([0,0,.8]),rail),.15)
                tie = rotated(strap(b),90,[0,0,1])
                for y in b.passages:
                    if y not in p.hooks:
                        self.assertAlmostEqual(common(tie.copy().apply_translation([0,y,0]),cover),0,places=4)

    def test_continuous_banded_caps(self):
        profiles = set()
        for identity,(p,cover) in self.caps.items():
            if not getattr(p,"material_interval_mm",None):
                continue
            profiles.add(p.cap_profile)
            folder = ROOT/"parts"/identity
            self.assertEqual(p.hooks,[17.5,197.5])
            self.assertEqual(cover.body_count,1)
            with self.subTest(identity=identity),ZipFile(folder/"working_pla_petg.3mf") as archive:
                model = ET.fromstring(archive.read("3D/3dmodel.model"))
                self.assertEqual(len(model.findall("./{*}build/{*}item")),1)
                config = ET.fromstring(archive.read("Metadata/model_settings.config"))
                parts = config.findall("./object/part")
                meshes = model.findall(".//{*}mesh")
                self.assertEqual(len(meshes),15)
                volume = 0
                for i,(part,mesh) in enumerate(zip(parts,meshes,strict=True)):
                    self.assertEqual(part.find("metadata[@key='extruder']").get("value"),("2","4")[i%2])
                    vertices = [[float(v.get(k)) for k in ("x","y","z")] for v in mesh.find("{*}vertices")]
                    faces = [[int(f.get(k)) for k in ("v1","v2","v3")] for f in mesh.find("{*}triangles")]
                    band = trimesh.Trimesh(vertices,faces)
                    self.assertTrue(band.is_volume)
                    np.testing.assert_allclose(band.bounds[:,2],[i*15,(i+1)*15],atol=.001)
                    volume += band.volume
                np.testing.assert_allclose(volume,cover.volume,rtol=1e-5)
        self.assertEqual(profiles,{"straight_wall","stepped_4_width"})

    def test_installed_sleeves(self):
        for identity,(p,sleeve) in self.caps.items():
            if not p.base.fitting:
                continue
            with self.subTest(identity=identity):
                run = next(m for r,m in self.caps.values() if r.cap_profile==p.cap_profile
                           and not r.base.fitting and r.base.l==75)
                raised = sleeve.copy().apply_translation([0,0,2.4])
                for angle in p.ports:
                    stub = on_port(run,p,angle)
                    self.assertAlmostEqual(common(stub,sleeve),0,places=4)
                    self.assertGreater(common(stub,raised),1)
                    for side in (-1,1):
                        # Clear slots on either side of a solid, roof-connected spring.
                        for gap in (-1,0,1):
                            y = p.window_offset_mm+gap*(p.clip_width_mm+p.relief_mm)/2
                            probe = trimesh.creation.box([.5,.45,10]).apply_translation(
                                [side*(p.top+p.lip_clearance_mm+.6),y,17])
                            volume = common(on_port(probe,p,angle),sleeve)
                            self.assertAlmostEqual(volume,0 if gap else probe.volume,places=4)
                            if gap:
                                # Extra height belongs above the spring, leaving its flex length intact.
                                land = on_port(probe.apply_translation([0,0,13]),p,angle)
                                if p.roof_width_units:
                                    self.assertAlmostEqual(common(land,sleeve),probe.volume,places=4)
