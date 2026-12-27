"""Render the production mesh alone and in a two-strip installation."""
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import shutil

import numpy as np
import trimesh
from shapely.geometry import Point, box
from shapely.ops import unary_union

from helper.blender import pipeline
from working_trunking_render import blender_executable, sheet

ROOT = Path(__file__).resolve().parent


def strap(p, **kwargs):
    # A band round the convex envelope of the bridge and the three insulated leads.
    thickness = kwargs.get("band_mm", p.tie_thickness_mm)
    radius = kwargs.get("cable_radius_mm", 3)
    width = p.tie_width_mm
    edge = p.tie_bend_radius_mm
    inner = box(-p.tie_half_width+edge, p.passage_height_mm+edge,
                p.tie_half_width-edge, p.depth-edge).buffer(edge)
    shapes = [inner]
    for i in kwargs.get("centres",(-1,0,1)):
        shapes.append(Point(2*i*radius, p.depth+radius).buffer(radius))
    ring = unary_union(shapes).convex_hull
    # Sweep a rectangular cross-section round each edge of the rounded loop.
    points = np.array(ring.exterior.coords[:-1])
    edges = np.roll(points,-1,axis=0)-points
    normals = np.stack((-edges[:,1],edges[:,0]), axis=1)
    normals /= np.linalg.norm(normals, axis=1)[:,None]
    direction = normals + np.roll(normals,1,axis=0)
    direction /= np.linalg.norm(direction,axis=1)[:,None]
    if not ring.exterior.is_ccw:
        direction *= -1
    vertices = []
    triangles = []
    for i, point in enumerate(points):
        for j, (x, offset) in enumerate(((-width/2,0),(width/2,0),(width/2,thickness),(-width/2,thickness))):
            vertices.append([x, *(point-offset*direction[i])])
            a, b = 4*i+j, 4*i+(j+1)%4
            n = 4*len(points)
            triangles.extend([(a,b,(a+4)%n), (b,(b+4)%n,(a+4)%n)])
    mesh = trimesh.Trimesh(vertices, triangles)
    mesh.fix_normals()
    return mesh


def installation(path, scratch, p, **kwargs):
    radius = kwargs.get("cable_radius_mm", 3)
    objects = []
    for x in (0, p.l):
        objects.append(pipeline.instance(path=path, rotation_deg=[0,0,-90], position_mm=[x,0,0]))

    def add(name, mesh, surface, coords):
        file = scratch / (name+".stl")
        mesh.export(file)
        for coord in coords:
            objects.append(pipeline.instance(path=file, material=surface, position_mm=coord))

    cable = trimesh.creation.cylinder(radius, segment=[[-6,0,0],[2*p.l+6,0,0]], sections=64)
    colours = ("black", dict(helper="material/printed_pla",rgb=[178,47,33]), "black")
    for i, colour in enumerate(colours):
        add(f"Lead_{i+1}", cable, colour, [[0,2*(i-1)*radius,p.depth+radius]])
    positions = [y+x for x in (0,p.l) for y in p.passages]
    add("Tie", strap(p,cable_radius_mm=radius), "yellow", [[x,0,0] for x in positions])
    buckle = trimesh.creation.box([p.tie_width_mm+2,5,4.4])
    add("Tie_head", buckle, "yellow", [[x,-6,p.depth+2*radius+1.6] for x in positions])
    # A simplified countersunk machine screw with a hex drive, for illustration only.
    profile = [[0,-p.lock_length_mm],[1.5,-p.lock_length_mm],[1.5,-1.65],[3, -0.15],
               [3,0],[1.2,0],[1.2,-1],[0,-1]]
    screw = trimesh.creation.revolve(profile,sections=48)
    holes = [x+y for x in (0,p.l) for y in p.mounts]
    holes.append(p.l+p.lock_center_mm)
    add("Fasteners", screw, "steel", [[x,0,p.depth] for x in holes])
    nut = trimesh.creation.cylinder(radius=5.5/np.sqrt(3),height=p.nut_thickness_mm,sections=6)
    add("Lock_nut", nut, "steel", [[p.l+p.lock_center_mm,0,p.nut_seat_mm-p.nut_thickness_mm/2]])
    return objects


def branch_installation(path, scratch, p, **kwargs):
    """Route a separate round lead to each port, with a bend inside the hub."""
    radius = kwargs.get("cable_radius_mm",3)
    turn = kwargs.get("turn_radius_mm",12)
    from working_zip_tie import VECTORS
    objects = []
    objects.append(pipeline.instance(path=path))
    def add(name,mesh,colour,x,y,z,angle=0):
        file = scratch / (name+".stl")
        mesh.export(file)
        objects.append(pipeline.instance(path=file,material=colour,position_mm=[x,y,z],rotation_deg=[0,0,angle]))

    def band(name, x, y, angle, centres):
        loop = strap(p,cable_radius_mm=radius,centres=centres)
        add(name,loop,"yellow",x,y,0,angle+90)
        add(name+"_head",trimesh.creation.box([p.tie_width_mm+2,5,4.4]),"yellow",
            x,y,p.depth+2*radius+1.6,angle+90)

    n = len(p.ports)
    starts = [(i-(n-1)/2)*2.1 for i in range(n)]
    band("Inlet",0,p.first_passage_mm,0,starts)
    red = dict(helper="material/printed_pla",rgb=[178,47,33])
    for i,(x,y,angle) in enumerate(p.ports):
        dx,dy = VECTORS[angle]
        start = starts[n-1-i]*2*radius
        points = [[start,-10,0]]
        if dx:
            for t in np.linspace(0,np.pi/2,28):
                points.append([start+dx*turn*(1-np.cos(t)),p.hub-turn+turn*np.sin(t),0])
        points.append([x+dx*20,y+dy*20,0])
        lead = trimesh.creation.sweep_polygon(Point(0,0).buffer(radius),points)
        add(f"Lead_{i}",lead,red if i==0 else "black",0,0,p.depth+radius)
        band(f"Outlet_{i}",x-dx*p.first_passage_mm,y-dy*p.first_passage_mm,angle,[0])
    return objects


def view(eye, **kwargs):
    margin = kwargs.get("margin",1.055)
    return pipeline.recipe("blender",dict(helper="blender/printed", eye=eye, margin=margin))


def render_strip(folder, title, p, **kwargs):
    samples = kwargs.get("samples",16)
    work = ROOT / "build/strip" / folder.name
    work.mkdir(parents=True, exist_ok=True)
    path = folder / "3dpr.stl"
    digest = hashlib.sha256()
    for file in (path,Path(__file__),pipeline.WORKER, ROOT/"helper/material/palette.yaml",
                 ROOT/"config/part_details"/folder.name/"working.yaml"):
        digest.update(file.read_bytes())
    signature = work / "render.hash"
    outputs = ("angle.png","top.png","underside.png","render.png","working.blend")
    if (not signature.exists() or signature.read_text() != digest.hexdigest()
            or not all((folder/f).exists() for f in outputs)):
        with TemporaryDirectory(dir=work) as tmp:
            scratch = Path(tmp)
            jobs = []
            options = dict(samples=samples, bevel_mm=0, save_scene=False, width=1200,height=1200)
            single = []
            single.append(pipeline.instance(path=path, rotation_deg=[0,0,-90]))
            jobs.append((folder,dict(options,objects=single,views=dict(angle=view([1,-1.45,1.5]),top=view([0,0,1])))))
            back = []
            back.append(pipeline.instance(path=path,rotation_deg=[0,180,-90]))
            jobs.append((folder,dict(options,objects=back,views=dict(underside=view([0,0,1])))))
            if p.fitting:
                jobs.append((folder,dict(options,width=1400,height=1100,save_scene=True,
                                        objects=branch_installation(path,scratch,p),views=dict(render=view([.45,-1,2.1])))))
            else:
                jobs.append((folder,dict(options,width=1800,height=750,save_scene=True,
                                        objects=installation(path,scratch,p),views=dict(render=view([0.32,-1.6,1.15])))))
            pipeline.render(jobs, root=work, blender=blender_executable(**kwargs))
        signature.write_text(digest.hexdigest())
    sheet(folder,folder/"studio.png",title,trimesh.load_mesh(path).extents)
    shutil.copyfile(folder/"angle.png",folder/"preview.png")
