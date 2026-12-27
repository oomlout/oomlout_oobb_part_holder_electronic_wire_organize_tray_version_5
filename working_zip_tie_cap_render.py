"""Two views from production meshes, showing snap positions and the matching caps."""
from pathlib import Path
import hashlib
import math
import shutil

import trimesh
from helper.blender import pipeline
from working_trunking_render import blender_executable, sheet
from working_zip_tie_cap import cap_layout
from working_zip_tie_render import view

ROOT = Path(__file__).resolve().parent


def cap_scene(record, folder, short_runs):
    p = cap_layout(**record)
    b = p.base
    objects = []
    underside = []
    base = folder.parent / p.base_id / "3dpr.stl"
    if b.fitting:
        objects.append(pipeline.instance(path=base,material="black"))
        objects.append(pipeline.instance(path=folder/"3dpr.stl",rotation_deg=[180,0,0],
                                         position_mm=[0,0,p.installed_height]))
        underside.append(pipeline.instance(path=folder/"3dpr.stl"))
        run_record, run_id = short_runs[p.cap_profile]
        short = cap_layout(**run_record)
        for angle in p.ports:
            incoming = angle==180
            a = 0 if incoming else angle
            y = -short.base.l if incoming else b.hub
            dx,dy = -math.sin(math.radians(a)), math.cos(math.radians(a))
            at = [dx*y,dy*y+b.hub,0]
            if incoming:
                at[1] = y
            objects.append(pipeline.instance(path=folder.parent/short.base_id/"3dpr.stl",
                                            rotation_deg=[0,0,a],position_mm=at,material="black"))
            start = [at[0]+dx*short.end_gap,at[1]+dy*short.end_gap,0]
            objects.append(pipeline.instance(path=folder.parent/run_id/"3dpr.stl",material="black",
                                            rotation_deg=[-90,0,a],position_mm=start))
    else:
        for i in range(p.base_count):
            objects.append(pipeline.instance(path=base,material="black",rotation_deg=[0,0,-90],
                                             position_mm=[i*p.strip_length,0,0]))
        for (a,z),spec in zip(p.ranges,p.printed_pieces,strict=True):
            path = folder/(spec["source"]+".stl")
            objects.append(pipeline.instance(path=path,rotation_deg=[-90,0,-90],position_mm=[a,0,9]))
            underside.append(pipeline.instance(path=path,rotation_deg=[90,0,90],position_mm=[a,0,p.depth]))
    return objects,underside


def render_caps(entries, **kwargs):
    samples = kwargs.get("samples",8)
    from working_3mf import designs
    short_runs = {}
    for r,identity,_ in designs(filter="_5_height_9_mm_depth_cap_"):
        short_runs[r["cap_profile"]] = (r,identity)
    work = ROOT/"build"/"cap_views"
    work.mkdir(parents=True,exist_ok=True)
    jobs = []
    pending = []
    for record,identity,title in entries:
        folder = ROOT/"parts"/identity
        objects,underside = cap_scene(record,folder,short_runs)
        stamp = work/(identity+".hash")
        signature = hashlib.sha256(Path(__file__).read_bytes()+pipeline.WORKER.read_bytes()+title.encode())
        for obj in objects+underside:
            signature.update(str(obj).encode())
            signature.update(Path(obj["path"]).read_bytes())
        digest = signature.hexdigest()
        if stamp.exists() and stamp.read_text()==digest and (folder/"studio.png").exists():
            continue
        branch = record["zip_shape"]!="straight"
        options = dict(samples=samples,width=820,height=820,bevel_mm=0,save_scene=False)
        jobs.append((folder,dict(options,objects=objects,
                    views=dict(angle=view([.52,-1,1.8] if branch else [-.9,-1.5,1])))))
        jobs.append((folder,dict(options,objects=underside,
                    views=dict(top=view([.5,-.9,1.7] if branch else [-1,-1.2,1.45])))))
        pending.append((folder,title,stamp,digest,branch))
    pipeline.render(jobs,root=work,blender=blender_executable(**kwargs))
    for folder,title,stamp,digest,branch in pending:
        dims = trimesh.load_mesh(folder/"3dpr.stl").extents
        sheet(folder,folder/"studio.png",title,dims,
              labels=("Fitted over the runs" if branch else "Aligned above the base","Underside"))
        shutil.copyfile(folder/"angle.png",folder/"preview.png")
        stamp.write_text(digest)
