"""Five-high PLA/PETG builds following the storage drawer's per-folder workflow.

Keep whole copies registered as a single multipart object. Each copy uses
one material and rests directly on the previous copy.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import numpy as np
import trimesh
import yaml

from working_zip_tie import layout

ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/"components/print_profiles"))
from project_summary import core, geometry, member, production_layout, xy

SCAD = "3dpr_layered.scad"
KIT = "3dpr_layered.3mf"
STL = "3dpr_layered.stl"
REPORT = "layered-validation.json"


def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def wrapper(p):
    return f"""// Edit copies here and run make_layered.bat. The 3MF carries material assignments.
copies = {p.stack_copies};
part_height = {p.depth:g};
piece = "stack"; // [stack,part]
assert(copies >= 1 && floor(copies) == copies && copies * part_height <= 250);
module item() {{
    include <3dpr.scad>
}}
rotate([0,0,{p.print_angle_deg:g}])
    for (i=[0:(piece=="part" ? 0 : copies-1)])
        translate([0,0,i*part_height])
            color(i%2==0 ? "#00B1B7" : "#000000") item();
"""


def export(folder, stage, p, count):
    exe = shutil.which("openscad.com") or shutil.which("openscad")
    if not exe:
        raise RuntimeError("OpenSCAD is required to build the layered project")
    def render(role):
        path = stage/(STL if role=="stack" else role+".stl")
        subprocess.run([exe,"--hardwarnings","--export-format","binstl","-o",str(path),
                        "-D",f'piece="{role}"',str(folder/SCAD)],check=True, stdout=subprocess.DEVNULL)
        mesh = trimesh.load_mesh(path)
        if not mesh.is_volume:
            raise ValueError(f"Invalid {role} mesh in {folder}")
        return mesh

    part = render("part")
    full = render("stack")
    expected = part.volume*count
    if not np.isclose(full.volume,expected,rtol=1e-5) or not np.isclose(full.extents[2],count*p.depth):
        raise ValueError("The edited stack does not match its registered material volumes")
    if not np.isclose(part.volume,trimesh.load_mesh(folder/"3dpr.stl").volume,rtol=.00001):
        raise ValueError("Rebuild the single part after changing the CAD")
    return part


def project(folder, target, mesh, p, count, **kwargs):
    bands = kwargs.get("bands")
    model_path = "3D/3dmodel.model"
    config_path = "Metadata/model_settings.config"
    profile_path = "Metadata/project_settings.config"
    with ZipFile(folder/"working.3mf") as base:
        model = ET.fromstring(base.read(model_path))
        config = ET.fromstring(base.read(config_path))
        profile = json.loads(base.read(profile_path))
        headers = {k:base.read(k) for k in base.namelist() if k not in (model_path,config_path,profile_path)}
    pla, petg = p.stack_slots
    for slot,material,colour in ((pla,"PLA","#00B1B7"),(petg,"PETG","#000000")):
        if (profile["filament_type"][slot-1],profile["filament_colour"][slot-1]) != (material,colour):
            raise ValueError(f"Check filament slot {slot}")
    bed = xy(profile["printable_area"]).max(axis=0)
    excluded = [(v.min(axis=0),v.max(axis=0)) for v in xy(profile["bed_exclude_area"]).reshape(-1,4,2)]
    production_layout([("Stack",mesh)],bed,excluded,float(profile["printable_height"]),margin=p.bed_margin_mm)
    if count*p.depth>float(profile["printable_height"]):
        raise ValueError("Too many copies for this bed")
    profile.update(enable_prime_tower="1",wipe_tower_x=["197"],wipe_tower_y=["165"],
                   enable_support="0",flush_into_infill="0",flush_into_objects="0",brim_type="no_brim")
    title = model.find(core("metadata")+"[@name='Title']")
    description = f"{count} stacked copies" if bands is None else f"{count} bands at {p.depth:g} mm"
    title.text = f"{description} - {title.text}"
    resources = model.find(core("resources"))
    build = model.find(core("build"))
    resources.clear()
    build.clear()
    plate = config.find("plate")
    obj = config.find("object")
    for node in obj.findall("part"):
        obj.remove(node)
    obj.find("metadata[@key='name']").set("value",title.text)
    caption = f"{count} copies" if bands is None else description
    plate.find("metadata[@key='plater_name']").set("value",f"{caption} - alternating PLA {pla} and PETG {petg}")
    components = ET.Element(core("components"))
    centre = mesh.bounds[:,:2].mean(axis=0)
    faces = 0
    for i in range(count):
        slot = p.stack_slots[i%2]
        if bands is None:
            label = f"{i+1} part"
            body = mesh.copy().apply_translation([-centre[0],-centre[1],i*p.depth])
        else:
            label = f"{i*p.depth:g} to {(i+1)*p.depth:g} mm"
            body = bands[i].copy().apply_translation([-centre[0],-centre[1],0])
        label += " - " + ("Teal PLA" if slot==pla else "Black PETG")
        key = str(len(components)+1)
        volume = ET.SubElement(resources,core("object"),id=key,type="model")
        volume.append(geometry(body))
        ET.SubElement(components,core("component"),objectid=key)
        part = ET.SubElement(obj,"part",id=key,subtype="normal_part")
        ET.SubElement(part,"metadata",key="name",value=label)
        ET.SubElement(part,"metadata",key="extruder",value=str(slot))
        ET.SubElement(part,"metadata",key="matrix",value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1")
        ET.SubElement(part,"mesh_stat",face_count=str(len(body.faces)),edges_fixed="0",
                      degenerate_facets="0",facets_removed="0",facets_reversed="0",backwards_edges="0")
        faces += len(body.faces)
    obj.find("metadata[@face_count]").set("face_count",str(faces))
    oid = str(len(components)+1)
    obj.set("id",oid)
    ET.SubElement(resources,core("object"),id=oid,type="model",name=title.text).append(components)
    ET.SubElement(build,core("item"),objectid=oid,printable="1",transform="1 0 0 0 1 0 0 0 1 128 128 0")
    plate.find("model_instance/metadata[@key='object_id']").set("value",oid)
    with ZipFile(target,"w") as out:
        for path,data in headers.items():
            out.writestr(member(path),data)
        out.writestr(member(profile_path),json.dumps(profile,indent=2))
        for path,node in ((model_path,model),(config_path,config)):
            out.writestr(member(path),ET.tostring(node,encoding="utf-8",xml_declaration=True))


def check_stack_warning(message,count):
    # The recessed tongue leaves an air gap below every tongue after the first.
    if not message:
        return
    expected = (rf"It seems object {count} stacked copies - [^\r\n]+ has floating cantilever\. "
                r"Please re-orient the object or enable support generation\.")
    if count < 2 or not re.fullmatch(expected,message.strip()):
        raise ValueError(f"Unexpected stack warning: {message}")
    print(message,flush=True)


def validate(kit,p,count,**kwargs):
    report_name = kwargs.get("report_name",REPORT)
    continuous = kwargs.get("continuous",False)
    exe = kwargs.get("executable") or os.getenv("BAMBU_STUDIO_EXE") or shutil.which("bambu-studio") or "C:/Program Files/Bambu Studio/bambu-studio.exe"
    with TemporaryDirectory() as tmp:
        scratch = Path(tmp)
        log = scratch/"studio.log"
        with log.open("wb") as stream:
            result = subprocess.run([exe,"--slice","0","--outputdir",tmp,str(kit.resolve())],
                                    cwd=tmp,stdout=stream,stderr=subprocess.STDOUT)
        if result.returncode:
            raise RuntimeError(log.read_bytes()[-1800:].decode(errors="replace"))
        data = json.loads((scratch/"result.json").read_bytes())
        plate, = data["sliced_plates"]
        slots = {f["id"] for f in plate["filaments"] if f["main_used_g"]>0}
        z = 0
        active = None
        changes = []
        layers = {}
        with (scratch/"plate_1.gcode").open(encoding="utf8",errors="replace") as gcode:
            for line in gcode:
                if line.startswith("; Z_HEIGHT: "):
                    z = float(line.split()[-1])
                    layers[z] = active
                elif line.startswith("; FEATURE: Support"):
                    raise ValueError(f"Unexpected support toolpath at {z} mm")
                elif line.startswith("M620 S") and active is None and line.split()[1] in ("S1A","S3A"):
                    active = int(line.split()[1][1])+1
                elif z and line.strip() in ("T0","T1","T2","T3"):
                    active = int(line[1])+1
                    changes.append([z,active])
                    layers[z] = active
        check_stack_warning(plate["warning_message"],1 if continuous else count)
        if data["return_code"] or slots!=set(p.stack_slots[:min(count,2)]):
            raise ValueError(f"Check stack: {plate['warning_message']} {slots}")
        if not layers or not np.isclose(max(layers),count*p.depth):
            raise ValueError("Sliced height does not match the copy count")
        if len(changes) != count-1:
            raise ValueError(f"Expected one tool change between each copy, got {changes}")
        for height,slot in layers.items():
            i = int((height-.001)//p.depth)
            if slot != p.stack_slots[i%2]:
                raise ValueError(f"Unexpected tool at {height}: {slot} {changes}")
        report = dict(file=kit.name,sha256=digest(kit),copies=count,height_mm=count*p.depth,
                      slots=[p.stack_slots[i%2] for i in range(count)],tool_changes_z_and_slot=changes,
                      layers=len(layers),support_free=True,warnings=plate["warning_message"])
        if continuous:
            boundaries = [i*p.depth for i in range(1,count)]
            expected = [[round(z+min(layers),3),p.stack_slots[i%2]] for i,z in enumerate(boundaries,1)]
            if changes!=expected:
                raise ValueError(f"Wrong material boundaries in {kit.name}: {changes}")
            report.update(copies=1,bands=count,interval_mm=p.depth,changes_after_mm=boundaries)
        kit.with_name(report_name).write_text(json.dumps(report,indent=2)+"\n")


def rebuild(folder,**kwargs):
    check = kwargs.get("slice_profiles",True)
    folder = Path(folder).resolve()
    record = yaml.safe_load((folder/"working.yaml").read_bytes())
    if record.get("trunking_kind")!="zip_tie":
        raise ValueError("Only zip-tie designs use this stack")
    p = layout(**record)
    source = (folder/SCAD).read_text(encoding="utf8")
    count = int(re.search(r"(?m)^copies\s*=\s*(\d+)\s*;",source)[1])
    with TemporaryDirectory(dir=folder) as tmp:
        stage = Path(tmp)
        mesh = export(folder,stage,p,count)
        project(folder,stage/KIT,mesh,p,count)
        if check:
            validate(stage/KIT,p,count,**kwargs)
        for name in (STL,KIT):
            (stage/name).replace(folder/name)
        if check:
            (stage/REPORT).replace(folder/REPORT)
        elif (folder/REPORT).exists() and json.loads((folder/REPORT).read_bytes())["sha256"]!=digest(folder/KIT):
            (folder/REPORT).unlink()
    print(f"Built {count} stacked copies of {folder.name}",flush=True)


def publish(folder,record,**kwargs):
    p = layout(**record)
    (folder/SCAD).write_text(wrapper(p),encoding="utf8")
    batch = '@echo off\nsetlocal\npython "%~dp0..\\..\\action_make_layered.py" "%~dp0."\nif errorlevel 1 (\n    if not defined CI pause\n    exit /b 1\n)\n'
    (folder/"make_layered.bat").write_text(batch,encoding="utf8",newline="\r\n")
    kwargs.setdefault("slice_profiles",False)
    rebuild(folder,**kwargs)


if __name__=="__main__":
    rebuild(sys.argv[1])
