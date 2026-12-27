"""Alternate materials through one upright cover using the drawer's absolute Z method."""
from pathlib import Path
import json
from tempfile import TemporaryDirectory
from types import SimpleNamespace

import manifold3d as md
import numpy as np
import trimesh

from action_make_layered import digest, project, validate

KIT = "working_pla_petg.3mf"
REPORT = "pla-petg-validation.json"


def split_bands(mesh, step):
    """Cut the production solid in place, keeping both ends and all snap details."""
    height = float(mesh.bounds[1,2])
    if not mesh.is_volume or mesh.body_count!=1 or abs(mesh.bounds[0,2])>.0001 or step<=0:
        raise ValueError("Expected one closed upright cap on the bed and a positive interval")
    count = round(height/step)
    if count<2 or not np.isclose(count*step,height,atol=.0001,rtol=0):
        raise ValueError("The material interval must divide the full cap length")
    remaining = md.Manifold(md.Mesh64(np.array(mesh.vertices),np.asarray(mesh.faces,dtype=np.uint64)))
    if remaining.status()!=md.Error.NoError:
        raise ValueError(f"Invalid cap mesh: {remaining.status()}")
    bands = []
    for i in range(count):
        low,high = i*step,(i+1)*step
        if i+1<count:
            remaining,region = remaining.split_by_plane((0,0,1),high)
        else:
            region = remaining
        data = region.simplify(1e-6).to_mesh64()
        body = trimesh.Trimesh(data.vert_properties[:,:3],data.tri_verts,process=False)
        if not body.is_volume or not np.allclose(body.bounds[:,2],[low,high],rtol=0,atol=.0001):
            raise ValueError(f"Invalid band at {low:g} to {high:g} mm")
        bands.append(body)
    if not np.isclose(sum(m.volume for m in bands),mesh.volume,rtol=.00001):
        raise ValueError("Material volumes must reproduce the full cap")
    return bands


def publish(folder,record,**kwargs):
    check = kwargs.get("slice_profiles",False)
    folder = Path(folder)
    if record["trunking_kind"]!="zip_tie_cap" or record["zip_shape"]!="straight":
        raise ValueError("Material bands require an on-end cap")
    mesh = trimesh.load_mesh(folder/"3dpr.stl")
    settings = SimpleNamespace(depth=record["material_interval_mm"],stack_slots=record["stack_slots"],
                               bed_margin_mm=record["bed_margin_mm"])
    bands = split_bands(mesh,settings.depth)
    with TemporaryDirectory(dir=folder) as tmp:
        stage = Path(tmp)
        project(folder,stage/KIT,mesh,settings,len(bands),bands=bands)
        if check:
            validate(stage/KIT,settings,len(bands),continuous=True,report_name=REPORT,**kwargs)
            report = json.loads((stage/REPORT).read_bytes())
            report["source_sha256"] = digest(folder/"3dpr.stl")
            (stage/REPORT).write_text(json.dumps(report,indent=2)+"\n")
        (stage/KIT).replace(folder/KIT)
        if check:
            (stage/REPORT).replace(folder/REPORT)
        elif (folder/REPORT).exists() and json.loads((folder/REPORT).read_bytes())["sha256"]!=digest(folder/KIT):
            (folder/REPORT).unlink()
    print(f"Built {folder.name}/{KIT} with {len(bands)} bands",flush=True)


if __name__=="__main__":
    from working_3mf import ROOT, designs
    for record,identity,_ in designs():
        if record.get("material_interval_mm"):
            publish(ROOT/"parts"/identity,record,slice_profiles=True)
