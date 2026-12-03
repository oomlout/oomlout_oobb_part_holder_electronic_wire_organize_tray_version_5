"""Render an installed cable route from the production solids. Run inside Blender."""
from pathlib import Path
from math import radians, cos, sin, pi
import sys
import bpy
from mathutils import Matrix, Vector

args = sys.argv[sys.argv.index("--")+1:]
root, destination = map(Path, args[:2])
width, depth = map(int, args[2:4]) if len(args) > 2 else (3, 27)
stem = args[4] if len(args) > 4 else "wired-trunking"
reach = (width + 3) * 7.5
tee_x = 2 * reach + 75
family = f"{width}_width_{depth}_mm_depth"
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
    suffix = f"{width}_width_{units}_height_{depth}_mm_depth"
    unstand = Matrix.Rotation(-pi/2,4,"X") @ Matrix.Translation((0,-depth/2,0))
    base = part(suffix,"base",xy,angle,unstand)
    if covered:
        # Show the fingers deflected to the seated profile used in the CAD fit checks.
        for vertex in base.data.vertices:
            v = vertex.co
            if v.z>7.5:
                v.x -= (1 if v.x>0 else -1)*1.5*(v.z-7.5)/(depth-7.5)
        seated = Matrix.Translation((0,units*7.5,depth+1.6)) @ Matrix.Rotation(pi,4,"Y")
        part(suffix,"cap",xy,angle,seated)


run(7,(0,-reach-105),0)
part("bend_"+family,"base",(0,0),0)
run(5,(reach,0),-90)
part("tee_"+family,"base",(tee_x,0),-90)
run(3,(tee_x,reach),0)
run(4,(tee_x,-reach),180,True)
if width == 1:
    seated = Matrix.Translation((0,0,5.6)) @ Matrix.Rotation(pi,4,"X")
    for x,y,angle in ((0,-reach,0),(reach,0,90),(tee_x-reach,0,90),(tee_x,reach,0),(tee_x,-reach,0)):
        part("bend_"+family,"screw_joiner",(x,y),angle,seated)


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
for obj in actuator.objects:
    obj.location += Vector((tee_x-165,reach-45,0))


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
    offset=(i-2)*(2.2 if width==1 else 2.65)
    z=6.8+.15*i
    turn_radius = min(22, width*7.5)
    points=[(offset-12,-reach-129,z-2),(offset,-reach-106,z),(offset,-reach-30,z),(offset,-turn_radius,z)]
    for deg in (155,130,105,90):
        a=radians(deg)
        points.append((turn_radius+(turn_radius-offset)*cos(a),-turn_radius+(turn_radius-offset)*sin(a),z))
    points.extend([(reach+10,-offset,z),(tee_x-reach-15,-offset,z),(tee_x-turn_radius,-offset,z)])
    if i<3:
        dest=tee_x+(i-1)*2.35
        points.extend([(dest-turn_radius/3,3-offset,z),(dest,turn_radius,z),(dest,reach+15,z),(dest,reach+48,z),(dest,reach+69,8)])
    else:
        dest=tee_x+(i-3.5)*3
        points.extend([(dest-turn_radius/4,-turn_radius/2-offset,z),(dest,-turn_radius,z),(dest,-reach-24,z),(dest,-reach-59,z),(dest+5,-reach-77,z-2)])
    cable(mat.name,points,mat)

floor=material("Worktop · warm matte stone",(.64,.60,.53),.78)
bpy.ops.mesh.primitive_plane_add(size=2500, location=(70,-15,-.12))
finish(bpy.context.object,"Workbench",studio,floor)
target=Vector((tee_x/2,-18,10))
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
camera.ortho_scale=335+2*reach
camera.clip_end=3000
obj=bpy.data.objects.new("Route camera",camera)
studio.objects.link(obj)
obj.location=target+Vector((255,-195,470))
aim(obj)
scene.camera=obj
scene.view_settings.view_transform="AgX"
scene.view_settings.exposure = -0.35
destination.mkdir(parents=True,exist_ok=True)
scene.render.filepath=f"//{stem}.png"
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(destination/f"{stem}.blend"),compress=True)
bpy.ops.render.render(write_still=True)
