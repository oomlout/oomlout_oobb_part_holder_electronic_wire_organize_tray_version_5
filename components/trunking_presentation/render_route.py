"""Render an installed cable route from the production solids. Run inside Blender."""
from pathlib import Path
from math import radians, cos, sin, pi
import sys
import bpy
from mathutils import Matrix, Vector
sys.path.insert(0, str(Path(__file__).resolve().parent))
from palette import blender_materials, component_colour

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
prefs = bpy.context.preferences.addons["cycles"].preferences
try:
    prefs.compute_device_type = "OPTIX"
    prefs.get_devices()
    for device in prefs.devices:
        device.use = device.type == "OPTIX"
    if any(device.use for device in prefs.devices):
        scene.cycles.device = "GPU"
except (RuntimeError, TypeError):
    pass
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


printed_materials = blender_materials()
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


# The three timeline frames are also the three downloadable stills.
EXPLODED, WIRED, CAPPED = 1, 2, 3
scene.frame_start, scene.frame_end = EXPLODED, CAPPED
for frame, label in ((EXPLODED, "Exploded parts"), (WIRED, "Assembled and wired"), (CAPPED, "Capped")):
    scene.timeline_markers.new(label, frame=frame)


def stage_object(obj, *, spread=(0, 0, 0), visible=(EXPLODED, WIRED, CAPPED)):
    seated = obj.location.copy()
    for frame in (EXPLODED, WIRED, CAPPED):
        obj.location = seated + Vector(spread) if frame == EXPLODED else seated
        obj.hide_render = frame not in visible
        obj.hide_viewport = frame not in visible
        for prop in ("location", "hide_render", "hide_viewport"):
            obj.keyframe_insert(data_path=prop, frame=frame)
    return obj


ducts = collection("01 · OOBB production parts")
wiring = collection("02 · Cable routing")
actuator = collection("03 · Servo" if width == 1 else "03 · Power cable connectors")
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
    prefix = suffix.split("_")[0]
    kind = "run" if prefix.isdigit() else prefix
    return finish(obj, prefix+" · "+component, ducts, printed_materials[component_colour(kind, component)])


cap_lift = Vector((-10, 12, 48))


def cap_at(suffix, xy, angle, transform, spread):
    cap = part(suffix, "cap", xy, angle, transform)
    stage_object(cap, spread=Vector(spread) + cap_lift, visible=(EXPLODED, CAPPED))


def run(units, xy, angle, spread):
    suffix = f"{width}_width_{units}_height_{depth}_mm_depth"
    unstand = Matrix.Rotation(-pi/2,4,"X") @ Matrix.Translation((0,-depth/2,0))
    base = part(suffix,"base",xy,angle,unstand)
    stage_object(base, spread=spread)
    base.shape_key_add(name="Free walls")
    seated = base.shape_key_add(name="Lid preload")
    for vertex in seated.data:
        v = vertex.co
        if v.z > 7.5:
            v.x -= (1 if v.x > 0 else -1)*1.5*(v.z-7.5)/(depth-7.5)
    for frame in (EXPLODED, WIRED, CAPPED):
        seated.value = float(frame == CAPPED)
        seated.keyframe_insert(data_path="value", frame=frame)
    flipped = Matrix.Translation((0,units*7.5,depth+1.6)) @ Matrix.Rotation(pi,4,"Y")
    lid_spread = Vector(spread)
    if width != 1 and angle == 0:
        # Keep the long feed lid out of the line of sight to the tee and its joiner.
        lid_spread += Vector((58, -12, 0))
    cap_at(suffix, xy, angle, flipped, lid_spread)


def fitting(kind, xy, angle, spread):
    suffix = kind + "_" + family
    stage_object(part(suffix, "base", xy, angle), spread=spread)
    flipped = Matrix.Translation((0,0,depth+3.5)) @ Matrix.Rotation(pi,4,"Y")
    cap_at(suffix, xy, angle, flipped, spread)


if width == 1:
    run(7,(0,-reach-105),0,(-20,-22,0))
    fitting("bend",(0,0),0,(-20,0,0))
    run(5,(reach,0),-90,(0,0,0))
    fitting("tee",(tee_x,0),-90,(20,0,0))
    run(3,(tee_x,reach),0,(20,22,0))
    run(4,(tee_x,-reach),180,(20,-22,0))
    seams = [(0,-reach,0,-20,-11),(reach,0,90,-10,0),(tee_x-reach,0,90,10,0),
             (tee_x,reach,0,20,11),(tee_x,-reach,0,20,-11)]
else:
    # Feed a T from below. Each horizontal outlet carries one red/black power pair.
    run(7,(0,-reach-105),0,(0,-24,0))
    fitting("tee",(0,0),0,(0,0,0))
    run(5,(-reach,0),90,(-24,0,0))
    run(7,(reach,0),-90,(24,0,0))
    seams = [(0,-reach,0,0,-12),(-reach,0,90,-12,0),(reach,0,90,12,0)]
    spare = part("tee_"+family,"link",(-49,-reach-41),-15)
    stage_object(spare, visible=(EXPLODED,))

seated_bridge = Matrix.Translation((0,0,5.6)) @ Matrix.Rotation(pi,4,"X")
for x,y,angle,dx,dy in seams:
    bridge = part("tee_"+family,"screw_joiner",(x,y),angle,seated_bridge)
    stage_object(bridge, spread=(dx,dy,15))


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


if width == 1:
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
else:
    for direction, length in ((-1,75),(1,105)):
        # A moulded two-pole plug on each outgoing red/black pair.
        end_x = direction*(reach + length + 27)
        box("Two-pole power plug",(end_x,0,9.5),(22,21,16),housing,2.5)
        for y in (-4.8,4.8):
            box("Recessed contact face",(end_x+direction*10.8,y,9.5),(1.4,6.8,8.5),rubber,1)
            box("Contact blade",(end_x+direction*13.7,y,9.5),(5.2,4.2,1.6),metal,.45)
        for rib in (-6,-2,2):
            box("Grip rib",(end_x+direction*rib,0,17.2),(1.8,15,1.6),rubber,.65)
for obj in actuator.objects:
    stage_object(obj, visible=(WIRED,CAPPED))


def cable(name,points,mat,radius):
    data=bpy.data.curves.new(name,"CURVE")
    data.dimensions="3D"
    data.resolution_u=12
    data.bevel_depth=radius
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
    stage_object(obj, visible=(WIRED,CAPPED))


if width == 1:
    for i,mat in enumerate(jackets):
        offset=(i-2)*2.2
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
        cable(mat.name,points,mat,1.02)
else:
    red = material("Power lead · red elastomer",(.52,.023,.014),.49)
    black = material("Power return · graphite elastomer",(.018,.021,.025),.52)
    for direction, length in ((-1,75),(1,105)):
        end_x = direction*(reach + length + 16)
        for index, mat in enumerate((red,black)):
            lane = 4.8 + 9.6*index
            y_out = 4.8 - 9.6*index
            z = 10.0
            # Concentric quarter turns keep the two 8.2 mm jackets separated.
            bend_radius = 33-lane
            points = [(direction*(lane+6),-reach-133,z-3),
                      (direction*lane,-reach-102,z),(direction*lane,-33+lane+y_out,z)]
            for step in (15,30,45,60,75,90):
                a = radians(step)
                points.append((direction*(33-bend_radius*cos(a)), y_out-bend_radius+bend_radius*sin(a), z))
            points.extend([(direction*(reach+20),y_out,z),(end_x,y_out,9.5)])
            cable(mat.name,points,mat,4.1)

floor=material("Worktop · warm matte stone",(.64,.60,.53),.78)
bpy.ops.mesh.primitive_plane_add(size=2500, location=(70,-15,-.12))
finish(bpy.context.object,"Workbench",studio,floor)
target=Vector((tee_x/2,-18,10)) if width == 1 else Vector((8,-46,15))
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
obj.location=target+(Vector((255,-195,400)) if width == 1 else Vector((-125,-265,330)))
aim(obj)
scene.camera=obj
# Frame both layers of the exploded model and keep the two assembled images registered.
camera_rotation = obj.rotation_euler.to_quaternion()
right = camera_rotation @ Vector((1,0,0))
up = camera_rotation @ Vector((0,1,0))
camera_origin = obj.location.copy()
aspect = scene.render.resolution_x / scene.render.resolution_y
for frames in ((EXPLODED,), (WIRED,CAPPED)):
    corners = []
    for frame in frames:
        scene.frame_set(frame)
        for group in (ducts, wiring, actuator):
            for item in group.objects:
                if not item.hide_render:
                    corners.extend(item.matrix_world @ Vector(v) for v in item.bound_box)
    xs = [v.dot(right) for v in corners]
    ys = [v.dot(up) for v in corners]
    centre_x = (min(xs)+max(xs))/2
    centre_y = (min(ys)+max(ys))/2
    position = camera_origin + right*(centre_x-camera_origin.dot(right)) + up*(centre_y-camera_origin.dot(up))
    scale = 1.10*max(max(xs)-min(xs), aspect*(max(ys)-min(ys)))
    for frame in frames:
        obj.location = position
        obj.keyframe_insert(data_path="location",frame=frame)
        camera.ortho_scale = scale
        camera.keyframe_insert(data_path="ortho_scale",frame=frame)

scene.view_settings.view_transform="AgX"
scene.view_settings.exposure = -0.35
destination.mkdir(parents=True,exist_ok=True)
scene.frame_set(WIRED)
scene.render.filepath=f"//{stem}.png"
bpy.context.preferences.filepaths.save_version=0
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type == "VIEW_3D":
            area.spaces.active.region_3d.view_perspective = "CAMERA"
bpy.ops.wm.save_as_mainfile(filepath=str(destination/f"{stem}.blend"),compress=True)
for frame, suffix in ((EXPLODED, "-exploded"), (WIRED, ""), (CAPPED, "-capped")):
    scene.frame_set(frame)
    scene.render.filepath=f"//{stem}{suffix}.png"
    bpy.ops.render.render(write_still=True)
