"""Build the Blender demonstration from the same meshes and tie stations as the plates."""
import hashlib
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np
import trimesh

from working_trunking_render import blender_executable
from working_zip_tie_cap import cap_layout
from working_zip_tie_render import strap

ROOT = Path(__file__).resolve().parent
WORKER = ROOT/"components/trunking_presentation/render_zip_route.py"
ROUTES = {"straight_wall":"zip-tie-route", "stepped_4_width":"zip-tie-route-4w-45mm"}


def route_inputs(entries,**kwargs):
    profile = kwargs.get("cap_profile","straight_wall")
    caps = {}
    for record,identity,_ in entries:
        if record.get("cap_profile") != profile:
            continue
        if record["zip_shape"]=="tee" or (record["zip_shape"]=="straight" and record["height"]==5):
            caps[record["zip_shape"]] = (cap_layout(**record),identity)
    return caps


def stage_scene(entries,stage,**kwargs):
    radius = kwargs.get("cable_radius_mm",2.5)
    caps = route_inputs(entries,**kwargs)
    p,straight = caps["straight"]
    tee,branch = caps["tee"]
    if (p.top,p.depth)!=(tee.top,tee.depth):
        raise ValueError("The sleeve and straight cover must share a profile")
    wide = bool(p.roof_width_units)
    b = p.base
    hub = tee.base.hub
    ddict_parts = []

    def instance(source,label,group,colour,pos,rotation,**options):
        ddict_parts.append(dict(source=str(source),label=label,group=group,colour=colour,
                                pos=pos,rotation=rotation,**options))

    def mesh(identity):
        return ROOT/"parts"/identity/"3dpr.stl"

    def asset(name,body):
        path = stage/(name+".stl")
        body.export(path)
        return path

    four = asset("four",strap(b,cable_radius_mm=radius,centres=(-1.5,-.5,.5,1.5)))
    pair = asset("pair",strap(b,cable_radius_mm=radius,centres=(-.5,.5)))
    # A narrow head above the strap, with the trimmed tail facing across the bundle.
    def band(x,y,incoming):
        instance(four if incoming else pair,"Nylon band","Ties","yellow",
                 [x,y,0],[0,0,90 if incoming else 0],buckle=True)

    profile = [[0,-b.lock_length_mm],[1.5,-b.lock_length_mm],[1.5,-1.65],
               [3,-.15],[3,0],[1.2,0],[1.2,-1],[0,-1]]
    screw = asset("screw",trimesh.creation.revolve(profile,sections=48))
    nut = asset("nut",trimesh.creation.annulus(r_min=1.5,r_max=5.5/np.sqrt(3),height=b.nut_thickness_mm,sections=6))

    def fixing(x,y,joint=False):
        instance(screw,"M3 joint" if joint else "Board screw","Hardware","steel",[x,y,b.depth],[0,0,0])
        if joint:
            instance(nut,"Recessed M3 nut","Hardware","steel",
                     [x,y,b.nut_seat_mm-b.nut_thickness_mm/2],[0,0,0])

    instance(mesh(tee.base_id),"Tee","Rails","black",[0,-hub,0],[0,0,0])
    instance(mesh(branch),"Tee sleeve","Covers","teal",[0,-hub,tee.installed_height],[180,0,0],
             spread=[0,0,150 if wide else 103])
    fixing(0,0)
    fixing(0,-hub+b.lock_center_mm,True)
    band(0,-hub+tee.base.first_passage_mm,True)
    for side in (-1,0,1):
        incoming = side==0
        angle = -90*side
        def at(y):
            return [0,y-b.l-hub] if incoming else [side*(hub+y),0]
        instance(mesh(p.base_id),"75 mm strip","Rails","teal",[*at(0),0],[0,0,angle])
        spread = [42,-10,40] if incoming else [side*19,0,65]
        if wide:
            spread = [71,-65,57] if incoming else [side*48,10,80]
        instance(mesh(straight),"Straight cover","Covers","teal",[*at(p.end_gap),0],[-90,0,angle],
                 spread=spread)
        for y in b.mounts:
            fixing(*at(y))
        for y in b.passages:
            if y not in p.hooks:
                band(*at(y),incoming)
        if not incoming:
            fixing(*at(b.lock_center_mm),True)
            band(side*(hub-tee.base.first_passage_mm),0,False)
    return dict(parts=ddict_parts,hub=hub,reach=hub+b.l,radius=radius,depth=b.depth,
                tip=b.tongue_reach_mm,band=b.tie_thickness_mm)


def render_zip_route(entries,**kwargs):
    profiles = kwargs.pop("profiles",ROUTES)
    for profile in profiles:
        render_profile(entries,cap_profile=profile,**kwargs)


def render_profile(entries,**kwargs):
    samples = kwargs.get("route_samples",32)
    stem = ROUTES[kwargs.get("cap_profile","straight_wall")]
    destination = ROOT/"presentation"
    destination.mkdir(exist_ok=True)
    cache = ROOT/"build"/(stem+".hash")
    cache.parent.mkdir(exist_ok=True)
    signature = hashlib.sha256(str((samples,kwargs.get("cable_radius_mm",2.5))).encode())
    for path in (Path(__file__),WORKER,WORKER.with_name("palette.py"),ROOT/"working_zip_tie_render.py",
                 ROOT/"components/render_printed_pieces.py"):
        signature.update(path.read_bytes())
    for p,identity in route_inputs(entries,**kwargs).values():
        for key in (identity,p.base_id):
            signature.update((ROOT/"parts"/key/"3dpr.stl").read_bytes())
            signature.update((ROOT/"config/part_details"/key/"working.yaml").read_bytes())
    outputs = [stem+s for s in (".blend",".png","-exploded.png","-capped.png")]
    if (cache.exists() and cache.read_text()==signature.hexdigest()
            and all((destination/name).is_file() for name in outputs)):
        return
    with TemporaryDirectory(dir=destination) as tmp:
        stage = Path(tmp)
        spec = stage_scene(entries,stage,**kwargs)
        spec.update(samples=samples,stem=stem)
        (stage/"route.json").write_text(json.dumps(spec))
        log = cache.with_suffix(".log")
        with log.open("w") as stream:
            proc = subprocess.run([blender_executable(**kwargs),"-b","--python-exit-code","1",
                                   "-P",str(WORKER),"--",tmp],stdout=stream,stderr=subprocess.STDOUT)
        if proc.returncode or not all((stage/name).is_file() for name in outputs):
            raise RuntimeError(f"Check the Blender log in {log}")
        for name in outputs:
            (stage/name).replace(destination/name)
    cache.write_text(signature.hexdigest())


if __name__=="__main__":
    from working_3mf import designs
    render_zip_route(list(designs(filter="9_mm_depth_cap_")))
