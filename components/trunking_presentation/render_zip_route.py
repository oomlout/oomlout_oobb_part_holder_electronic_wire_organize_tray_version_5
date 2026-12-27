"""Blender worker for the assembled, lifted and capped wiring example."""
import json
import sys
from math import pi, radians, sin, cos
from pathlib import Path
import bpy
from mathutils import Vector

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE.parent))
from palette import blender_materials
from render_printed_pieces import setup_scene

stage = Path(sys.argv[-1])
job = json.loads((stage/"route.json").read_bytes())
scene = setup_scene(dict(samples=job["samples"],width=1600,height=1000))
scene.unit_settings.scale_length = .001
scene.frame_start,scene.frame_end = 1,3
scene.view_settings.view_transform = "AgX"
scene.view_settings.exposure = -.35
scene.world.node_tree.nodes["Background"].inputs[0].default_value = (.62,.72,.85,1)
scene.world.node_tree.nodes["Background"].inputs[1].default_value = .32
materials = blender_materials()
groups = {}
for name in ("Rails","Covers","Ties","Hardware","Leads","Plugs","Studio"):
    groups[name] = bpy.data.collections.new(name)
    scene.collection.children.link(groups[name])


def material(key,rgb,rough=.38,metallic=0):
    m = bpy.data.materials.new(key)
    m.diffuse_color = (*rgb,1)
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = m.diffuse_color
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Metallic"].default_value = metallic
    materials[key] = m


material("steel",(.47,.51,.53),.25,.88)
material("coral",(.62,.026,.012),.36)
material("blue",(.022,.16,.58),.34)
material("graphite",(.014,.019,.025),.46)
material("ivory",(.92,.78,.48),.4)
material("plug",(.037,.047,.061),.36)
material("contact",(.62,.38,.115),.25,.82)
material("stone",(.64,.60,.53),.78)


def finish(obj,label,group,colour,bevel=0):
    obj.name = label
    for old in list(obj.users_collection):
        old.objects.unlink(obj)
    groups[group].objects.link(obj)
    obj.data.materials.append(materials[colour])
    if bevel:
        edge = obj.modifiers.new("Edge highlight","BEVEL")
        edge.width = bevel
        edge.segments = 3
        edge.limit_method = "ANGLE"
        obj.modifiers.new("Weighted normals","WEIGHTED_NORMAL")
    return obj


def block(label,group,colour,pos,dims,**kwargs):
    bevel = kwargs.get("bevel",.35)
    angle = kwargs.get("angle",0)
    bpy.ops.mesh.primitive_cube_add(size=1,location=pos)
    obj = bpy.context.object
    obj.dimensions = dims
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    obj.rotation_euler.z = angle
    return finish(obj,label,group,colour,bevel)


radius = job["radius"]
height = job["depth"] + radius
end = job["reach"]
for spec in job["parts"]:
    bpy.ops.wm.stl_import(filepath=spec["source"])
    obj = finish(bpy.context.object,spec["label"],spec["group"],spec["colour"],.085)
    obj.location = spec["pos"]
    obj.rotation_euler = [radians(a) for a in spec["rotation"]]
    if "spread" in spec:
        for frame in (1,2,3):
            obj.hide_render = obj.hide_viewport = frame==2
            obj.location = Vector(spec["pos"])+(Vector(spec["spread"]) if frame==1 else Vector((0,0,0)))
            for field in ("hide_render","hide_viewport","location"):
                obj.keyframe_insert(data_path=field,frame=frame)
    if spec.get("buckle"):
        x,y,_ = spec["pos"]
        angle = radians(spec["rotation"][2])
        z = height+radius+job["band"]
        block("Pawl housing","Ties","yellow",(x,y,z+.6),(6.7,5.6,4.3),angle=angle,bevel=.48)
        block("Trimmed band","Ties","yellow",(x,y,z+2.75),(4.8,5.4,.45),angle=angle,bevel=.12)
        for q in (-1.6,-.8,0,.8,1.6):
            block("Locking rib","Ties","yellow",(x-q*sin(angle),y+q*cos(angle),z+3),
                  (3.65,.24,.18),angle=angle,bevel=.06)


def lead(points,colour):
    data = bpy.data.curves.new(colour,"CURVE")
    data.dimensions = "3D"
    data.bevel_depth = radius
    data.bevel_resolution = 5
    data.use_fill_caps = True
    spline = data.splines.new("POLY")
    spline.points.add(len(points)-1)
    for p,xyz in zip(spline.points,points):
        p.co = (*xyz,1)
    obj = bpy.data.objects.new(colour,data)
    finish(obj,colour+" jacket","Leads",colour)


# Concentric elbows leave the fixture straight at each tie station.
plug_x = end+job["tip"]+35
for side in (-1,1):
    for lane in (-1,1):
        x = 2*radius-lane*radius
        turn = 17.5-x
        points = []
        for i in range(33):
            u = i/32
            fade = (1+cos(u*pi))/2
            points.append((side*x*(1+.13*fade)+6*fade,-end-27+26*u,height-4*fade))
        points.append((side*x,-12.5,height))
        for i in range(1,49):
            a = i*pi/96
            points.append((side*(17.5-turn*cos(a)),-12.5+turn*sin(a),height))
        # Fan the pair gently into the moulded connector with a smooth S bend.
        for i in range(65):
            u = i/64
            mix = (1-cos(u*pi))/2
            dx = end+job["tip"]+35*u
            dy = lane*radius+(13+lane*1.5)*mix
            points.append((side*dx,dy,height+(7-height)*mix))
        colour = ("graphite" if lane==-1 else ("coral" if side<0 else "blue"))
        lead(points,colour)
    for lane in (-1,1):
        for j in range(3):
            bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=3.3+j*.22,depth=1.7,
                location=(side*(plug_x-4+j*1.7),13+4*lane,7),rotation=(0,pi/2,0))
            finish(bpy.context.object,"Strain relief","Plugs","graphite",.18)
    block("Connector shell","Plugs","plug",(side*(plug_x+9),13,7),(19,19,14),bevel=1.6)
    block("Locking tab","Plugs","graphite",(side*(plug_x+9),13,14.3),(13,8,1.6),bevel=.56)
    for k in (5,7,9,11):
        block("Thumb grip","Plugs","plug",(side*(plug_x+k),13,15.2),(1,7,.65),bevel=.25)
    block("Contact carrier","Plugs","ivory",(side*(plug_x+19.3),13,7),(3,15.5,10),bevel=.72)
    for lane in (-1,1):
        bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=1.5,depth=4,
               location=(side*(plug_x+22),13+4*lane,7),rotation=(0,pi/2,0))
        finish(bpy.context.object,"Contact","Plugs","contact",.22)

bpy.ops.mesh.primitive_plane_add(size=2500,location=(0,0,-.05))
finish(bpy.context.object,"Worktop","Studio","stone")
target = Vector((0,-36,12))
for label,location,power,size,tint in (
    ("Key",(-160,-230,385),2700000,230,(1,.90,.77)),
    ("Fill",(320,-20,240),1550000,210,(.75,.88,1)),
    ("Edge",(75,270,265),2400000,180,(1,.94,.84))):
    data = bpy.data.lights.new(label,"AREA")
    data.energy,data.shape,data.size,data.color = power,"DISK",size,tint
    light = bpy.data.objects.new(label,data)
    groups["Studio"].objects.link(light)
    light.location = location
    light.rotation_euler = (target-light.location).to_track_quat("-Z","Y").to_euler()

camera = bpy.data.cameras.new("Cable installation")
camera.type,camera.clip_end = "ORTHO",3000
camera_obj = bpy.data.objects.new("Camera",camera)
groups["Studio"].objects.link(camera_obj)
scene.camera = camera_obj
axis = Vector((-115,-265,345)).normalized()
orient = (-axis).to_track_quat("-Z","Y")
camera_obj.rotation_euler = orient.to_euler()
for frame,title in ((1,"Lifted covers"),(2,"Assembled and wired"),(3,"Snapped shut")):
    scene.timeline_markers.new(title,frame=frame)
    scene.frame_set(frame)
    points = [orient.inverted() @ (obj.matrix_world @ Vector(v))
              for name,group in groups.items() if name!="Studio"
              for obj in group.objects if not obj.hide_render and obj.type=="MESH" for v in obj.bound_box]
    # The empty corners of an L-shaped cable's bounding box distort the framing.
    for wire in groups["Leads"].objects:
        for point in wire.data.splines[0].points:
            projected = orient.inverted() @ point.co.xyz
            points.extend([projected+Vector((s*radius,)*3) for s in (-1,1)])
    lo = Vector([min(p[i] for p in points) for i in range(3)])
    hi = Vector([max(p[i] for p in points) for i in range(3)])
    span = hi-lo
    camera_obj.location = orient @ ((lo+hi)/2)+axis*630
    camera.ortho_scale = 1.095*max(span.x,span.y*1.6)
    camera_obj.keyframe_insert(data_path="location",frame=frame)
    camera.keyframe_insert(data_path="ortho_scale",frame=frame)

stem = job["stem"]
scene.frame_set(2)
scene.render.filepath = "//"+stem+".png"
bpy.context.preferences.filepaths.save_version = 0
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=="VIEW_3D":
            area.spaces.active.region_3d.view_perspective="CAMERA"
bpy.ops.wm.save_as_mainfile(filepath=str(stage/(stem+".blend")),compress=True)
for frame,suffix in ((2,""),(1,"-exploded"),(3,"-capped")):
    scene.frame_set(frame)
    scene.render.filepath = str(stage/(stem+suffix+".png"))
    bpy.ops.render.render(write_still=True)
