"""Draw the seated cap interface directly from the editable straight-run CAD."""
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

import matplotlib as mpl
from matplotlib import pyplot as plt
import numpy as np
from shapely.affinity import translate
from shapely.geometry import LineString, Polygon, box
import trimesh

from working_oomp_populate import build_part_id, get_active_parts
from working_trunking import PITCH


ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT/"components"/"trunking_presentation"))
from palette import SWATCHES
INK = "#182F3C"
MUTED = "#506672"
CAP = SWATCHES["teal"]
BASE = "#586C7B"


def section(model, piece, record, scratch, *, stroke=None):
    depth = record["depth"]
    length = record["height"] * PITCH
    roof = record.get("cap_mm", 1.6)
    target = scratch / f"{piece}.off"
    command = shutil.which("openscad.com") or shutil.which("openscad")
    pose = "$trunking_seated=true" if stroke is None else f"$trunking_snap_stroke={stroke}"
    result = subprocess.run([command, "--hardwarnings", "-o", str(target), "-D", f'piece="{piece}"',
                             "-D", pose, str(model)], check=True, capture_output=True)
    if b"ERROR:" in result.stderr:
        raise ValueError(result.stderr.decode(errors="replace"))
    mesh = trimesh.load_mesh(target)
    if piece == "base":
        mesh.apply_translation([0, -depth/2, 0])
        mesh.apply_transform(trimesh.transformations.rotation_matrix(-np.pi/2, [1,0,0]))
    else:
        mesh.apply_transform(trimesh.transformations.rotation_matrix(np.pi, [0,1,0]))
        mesh.apply_translation([0, length/2, depth+roof])
    rings = mesh.section(plane_origin=[0,PITCH,0], plane_normal=[0,1,0]).discrete
    if len(rings) != 1:
        raise ValueError(f"Expected a single {piece} outline through the solid finger")
    return Polygon(rings[0][:,[0,2]]).simplify(0.0001)


def right_edge(shape, height, *, inner=False):
    cut = shape.intersection(LineString([(0,height), (shape.bounds[2]+1,height)]))
    return (cut.bounds[0 if inner else 2], height)


def fill(ax, shape, colour):
    ax.fill(*shape.exterior.xy, facecolor=colour, edgecolor=INK, lw=0.75, joinstyle="round")


def label(ax, name, xy, text, *, align):
    ax.annotate(name, xy=xy, xytext=text, ha=align, va="center", fontsize=11, color=INK,
                bbox=dict(facecolor="white", edgecolor="none", pad=1.6),
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.85,
                                connectionstyle="angle,angleA=0,angleB=65,rad=0"))
    ax.plot(*xy, "o", ms=3.4, mfc="white", mec=INK, mew=0.8)


def main(**kwargs):
    destination = Path(kwargs.get("destination", ROOT/"presentation"/"trunking-cap-interface.svg"))
    record = next((p for p in get_active_parts(**kwargs) if p.get("trunking_kind") == "upright_run"
                   and p["width"] == 3 and p["height"] == 5), None)
    if record is None or kwargs.get("filter", "") not in build_part_id(record):
        return
    model = ROOT/"parts"/build_part_id(record)/"3dpr.scad"
    with TemporaryDirectory() as temp:
        base = section(model, "base", record, Path(temp))
        cap = section(model, "cap", record, Path(temp))
        stroke = record["rim_barb_mm"]/2
        pressing = section(model, "base", record, Path(temp), stroke=stroke)
    side = cap.bounds[2]
    depth = record["depth"]
    edge = cap.bounds[1]
    # Recover the endpoints of the actual cap locking face from the CAD section.
    points = list(cap.exterior.coords)
    bottom, crest = next(sorted((a,b)) for a,b in zip(points,points[1:])
                         if min(a[0],b[0]) > 0 and abs(a[0]-b[0]) > 0.25
                         and abs((a[0]-b[0])-(a[1]-b[1])) < 0.0001)
    contact_x = bottom[0]
    probe = LineString([(contact_x,0),(contact_x,depth+1)])
    contact_z = pressing.intersection(probe).bounds[3]
    moving_cap = translate(cap, yoff=contact_z-edge)
    accent = "#A3481B"
    style = {"svg.fonttype":"none", "svg.hashsalt":"oobb-trunking-interface",
             "font.family":"DejaVu Sans", "text.color":INK}
    with mpl.rc_context(style):
        fig = plt.figure(figsize=(13.8,7.0), facecolor="white")
        fig.text(.045,.907,"Cap and base interface",fontsize=27,weight="bold")
        fig.text(.045,.854,"45 mm straight run  /  right-hand wall in cross-section  /  installed orientation",
                 fontsize=12,color=MUTED)
        for y in (.813,.173):
            fig.add_artist(plt.Line2D([.045,.965],[y,y],transform=fig.transFigure,color="#BCCBD0",lw=.9))
        fig.text(.045,.751,"Pressing the cap on",fontsize=16,weight="bold")
        fig.text(.527,.751,"Seated joint",fontsize=16,weight="bold")
        left = fig.add_axes([.037,.197,.444,.516])
        right = fig.add_axes([.519,.197,.444,.516])
        for ax, channel, lid in ((left,pressing,moving_cap),(right,base,cap)):
            ax.set_aspect("equal")
            ax.axis("off")
            top = lid.bounds[3]
            ax.set(xlim=(side-14.2,side+13),ylim=(top-19.2,top+1))
            clip = box(side-6.8,top-18.0,side+.05,top+.05)
            fill(ax,channel.intersection(clip),BASE)
            fill(ax,lid.intersection(clip),CAP)
        label(left,"Cap ridge",(contact_x+.7,contact_z+.3),(side+2.3,contact_z+2.7),align="left")
        label(left,"Lead-in ramp",right_edge(pressing,contact_z+.9),(side-7.3,contact_z+2),align="right")
        left.plot(contact_x,contact_z,"o",ms=5,mfc="white",mec=accent,mew=1.5)
        left.annotate("",(side+1.2,contact_z+4.2),(side+1.2,contact_z+8.0),
                      arrowprops=dict(arrowstyle="-|>",lw=1.6,color=accent))
        left.text(side+2,contact_z+6.1,"Press down",ha="left",va="center",fontsize=10,color=accent)
        left.annotate("",(side-6.6,contact_z-3.2),(side-3.7,contact_z-3.2),
                      arrowprops=dict(arrowstyle="-|>",lw=1.6,color=accent))
        left.text(side-7,contact_z-3.2,"Finger flexes in",ha="right",va="center",fontsize=10,color=accent)
        right.plot([bottom[0],crest[0]],[bottom[1],crest[1]],color=accent,lw=2.4,solid_capstyle="butt")
        label(right,"Base tooth",right_edge(base,depth-2.5,inner=True),(side-7.5,depth-1.4),align="right")
        label(right,"Cap skirt",(side-.4,depth-2),(side+2.3,depth-1.3),align="left")
        middle = tuple((a+b)/2 for a,b in zip(bottom,crest))
        label(right,"Mating locking faces",middle,(side-7.5,middle[1]-.6),align="right")
        label(right,"Flush end face",(side-.75,edge),(side+2.3,edge-1.4),align="left")
        label(right,"Base finger",right_edge(base,edge-1.8,inner=True),(side-7.5,edge-3.8),align="right")
        wall = record["wall_mm"]
        fig.text(.045,.114,"Lead-in ramp",weight="bold",fontsize=12)
        fig.text(.045,.067,f"The cap ridge cams each finger inward by {record['rim_barb_mm']:g} mm.",fontsize=11,color=MUTED)
        fig.text(.527,.114,"Face-to-face contact",weight="bold",fontsize=12)
        fig.text(.527,.067,f"45° locking faces meet. Tooth and finger walls are {wall:g} mm thick.",fontsize=11,color=MUTED)
        destination.parent.mkdir(parents=True,exist_ok=True)
        fig.savefig(destination,format="svg",metadata={"Date":None,"Title":"Straight trunking cap and base interface",
                    "Description":"CAD cross-sections during insertion and after seating, showing the base lead-in ramp and shared locking face."})
        plt.close(fig)


if __name__ == "__main__":
    main()
