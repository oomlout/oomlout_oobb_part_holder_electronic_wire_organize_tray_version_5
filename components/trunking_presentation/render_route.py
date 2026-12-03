"""Render an installed cable route from the production solids. Run inside Blender."""
from pathlib import Path
from math import radians, cos, sin, pi
import sys
import bpy
from mathutils import Matrix, Vector

root, destination = map(Path, sys.argv[sys.argv.index("--")+1:])
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.unit_settings.system = "METRIC"
scene.unit_settings.scale_length = .001
scene.render.engine = "CYCLES"
scene.cycles.samples = 32
scene.cycles.use_denoising = True
scene.render.resolution_x = 1600
scene.render.resolution_y = 1000
scene.render.resolution_percentage = 100
scene.world = bpy.data.worlds.new("Soft studio ambient")
scene.world.use_nodes = True
scene.world.node_tree.nodes["Background"].inputs[0].default_value = (.62,.72,.85,1)
scene.world.node_tree.nodes["Background"].inputs[1].default_value = .32


def material(name, rgb, roughness, metallic=0):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*rgb,1)
    mat.use_nodes = True
    shader = mat.node_tree.nodes["Principled BSDF"]
    shader.inputs["Base Color"].default_value = (*rgb,1)
    shader.inputs["Roughness"].default_value = roughness
    shader.inputs["Metallic"].default_value = metallic
    return mat


duct = material("Duct · satin petrol PLA", (.035,.23,.235), .36)
lid = material("Lid · mist grey PLA", (.56,.70,.69), .37)
housing = material("Servo · graphite polymer", (.033,.043,.055), .31)
metal = material("Fasteners · brushed steel", (.44,.47,.50), .28, .87)
horn = material("Servo horn · ivory nylon", (.85,.81,.65), .32)
rubber = material("Grommet · rubber", (.019,.022,.026), .63)
jackets = [material(name, colour, .31) for name, colour in (
    ("Signal · amber",(.97,.38,.028)), ("Supply · coral",(.71,.055,.033)),
    ("Return · umber",(.095,.047,.025)), ("Branch · blue",(.026,.26,.64)),
    ("Branch · cream",(.9,.77,.48)))]


def collection(name):
    group = bpy.data.collections.new(name)
    scene.collection.children.link(group)
    return group


ducts = collection("01 · OOBB production parts")
wiring = collection("02 · Cable routing")
actuator = collection("03 · Illustrative servo")
studio = collection("04 · Studio")


def finish(obj, name, group, mat):
    obj.name = name
    for owner in list(obj.users_collection):
        owner.objects.unlink(obj)
    group.objects.link(obj)
    obj.data.materials.append(mat)
    return obj


def part(suffix, component, xy, angle, transform=None):
    path = root/"parts"/("oobb_part_wire_trunking_upright_"+suffix)/f"3dpr_{component}.stl"
    bpy.ops.wm.stl_import(filepath=str(path))
    obj = bpy.context.object
    if transform is not None:
        obj.data.transform(transform)
    obj.location = (*xy,0)
    obj.rotation_euler.z = radians(angle)
    return finish(obj, suffix.split("_")[0]+" · "+component, ducts, lid if component=="cap" else duct)


def run(units, xy, angle, covered=False):
    suffix = f"3_width_{units}_height_27_mm_depth"
    unstand = Matrix.Rotation(-pi/2,4,"X") @ Matrix.Translation((0,-13.5,0))
    base = part(suffix,"base",xy,angle,unstand)
    if covered:
        # Show the fingers deflected to the seated profile used in the CAD fit checks.
        for vertex in base.data.vertices:
            v = vertex.co
            if v.z>7.5:
                v.x -= (1 if v.x>0 else -1)*1.5*(v.z-7.5)/19.5
        seated = Matrix.Translation((0,units*7.5,28.6)) @ Matrix.Rotation(pi,4,"Y")
        part(suffix,"cap",xy,angle,seated)


run(7,(0,-150),0)
part("bend_3_width_27_mm_depth","base",(0,0),0)
run(5,(45,0),-90)
part("tee_3_width_27_mm_depth","base",(165,0),-90)
run(3,(165,45),0)
run(4,(165,-45),180,True)


def box(name, pos, size, mat, bevel=0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=pos)
    obj=bpy.context.object
    obj.dimensions=size
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bevel:
        edge=obj.modifiers.new("Moulded edge","BEVEL")
        edge.width=bevel
        edge.segments=3
        obj.modifiers.new("Face normals","WEIGHTED_NORMAL")
    return finish(obj,name,actuator,mat)


def cylinder(name,pos,radius,depth,mat):
    bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=radius,depth=depth,location=pos)
    return finish(bpy.context.object,name,actuator,mat)


box("Servo body",(167,125,17),(39,20,34),housing,1.5)
box("Upper case",(167,125,33),(40,21,7),housing,1.25)
box("Mounting flange",(167,125,25),(52,19,2.8),housing,1)
for x in (144,190):
    for y in (120,130):
        cylinder("Flange eyelet",(x,y,26.6),2,1,rubber)
for x in (151,183):
    for y in (118,132):
        cylinder("Case screw",(x,y,36.5),1.35,0.7,metal)
cylinder("Output boss",(158,125,38),7.8,4,housing)
cylinder("Horn hub",(158,125,41),5,3,horn)
box("Control horn",(167,125,42),(28,5,2.3),horn,1)
for x in (173,177,180):
    cylinder("Linkage socket",(x,125,43.17),.65,.12,housing)
cylinder("Horn screw",(158,125,43.4),1.7,.8,metal)
box("Cable gland",(165,114.5,8),(8,3,4),rubber,1)


def cable(name,points,mat):
    data=bpy.data.curves.new(name,"CURVE")
    data.dimensions="3D"
    data.resolution_u=12
    data.bevel_depth=1.02
    data.bevel_resolution=4
    data.use_fill_caps=True
    spline=data.splines.new("BEZIER")
    spline.bezier_points.add(len(points)-1)
    for bp,point in zip(spline.bezier_points,points):
        bp.co=point
        bp.handle_left_type=bp.handle_right_type="AUTO"
    obj=bpy.data.objects.new(name,data)
    wiring.objects.link(obj)
    data.materials.append(mat)


for i,mat in enumerate(jackets):
    offset=(i-2)*2.65
    z=6.6+.15*i
    points=[(offset-12,-174,z-2),(offset-1,-151,z),(offset,-75,z),(offset,-22,z)]
    for deg in (155,130,105,90):
        a=radians(deg)
        points.append((22+(22-offset)*cos(a),-22+(22-offset)*sin(a),z))
    points.extend([(55,-offset,z),(105,-offset,z),(143,-offset,z)])
    if i<3:
        dest=165+(i-1)*2.35
        points.extend([(dest-7,3-offset,z),(dest,17,z),(dest,60,z),(dest,93,z),(dest,114,8)])
    else:
        dest=165+(i-3.5)*3
        points.extend([(dest-5,-10-offset,z),(dest,-23,z),(dest,-69,z),(dest,-104,z),(dest+5,-122,z-2)])
    cable(mat.name,points,mat)

floor=material("Worktop · warm matte stone",(.64,.60,.53),.78)
bpy.ops.mesh.primitive_plane_add(size=2500, location=(70,-15,-.12))
finish(bpy.context.object,"Workbench",studio,floor)
target=Vector((82,-18,10))
def aim(obj):
    obj.rotation_euler=(target-obj.location).to_track_quat("-Z","Y").to_euler()
for name,coord,power,size,color in (
    ("Large softbox",(-160,-230,385),2700000,230,(1,.90,.77)),
    ("Cool fill",(320,-20,240),1550000,210,(.75,.88,1)),
    ("Rear strip",(75,270,265),2400000,180,(1,.94,.84))):
    data=bpy.data.lights.new(name,"AREA")
    data.energy=power
    data.shape="DISK"
    data.size=size
    data.color=color
    obj=bpy.data.objects.new(name,data)
    studio.objects.link(obj)
    obj.location=coord
    aim(obj)
camera=bpy.data.cameras.new("Catalogue orthographic")
camera.type="ORTHO"
camera.ortho_scale=425
camera.clip_end=3000
obj=bpy.data.objects.new("Route camera",camera)
studio.objects.link(obj)
obj.location=target+Vector((255,-195,470))
aim(obj)
scene.camera=obj
scene.view_settings.view_transform="AgX"
scene.view_settings.exposure = -0.35
destination.mkdir(parents=True,exist_ok=True)
scene.render.filepath="//wired-trunking.png"
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(destination/"wired-trunking.blend"),compress=True)
bpy.ops.render.render(write_still=True)
