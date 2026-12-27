"""Layout and OOBB fasteners for the open zip-tie rail."""
from pathlib import Path
from types import SimpleNamespace

from working_trunking import countersink

SOURCE = Path(__file__).parent / "source_file/trunking_zip_tie.scad"
OUTLETS = {"straight": (0,), "bend": (-90,), "tee": (-90,90), "cross": (-90,0,90)}
VECTORS = {0: (0,1), -90: (1,0), 90: (-1,0)}


def stations(first, limit, pitch):
    if pitch <= 0 or first <= 0:
        raise ValueError("Station offsets and pitch must be positive")
    return [first + i*pitch for i in range(int((limit-first)//pitch)+1)]


def layout(**kwargs):
    kwargs.setdefault("pitch_mm", 15)
    kwargs.setdefault("station_pitch_mm", 30)
    kwargs.setdefault("first_mount_mm", 32.5)
    kwargs.setdefault("first_passage_mm", 17.5)
    kwargs.setdefault("mount_size", "m3")
    kwargs.setdefault("lock_size", "m3")
    kwargs.setdefault("zip_shape","straight")
    kwargs.setdefault("corner_radius_mm",7)
    kwargs.setdefault("tie_side_clearance_mm",0.1)
    kwargs.setdefault("tie_bend_radius_mm",2.5)
    p = SimpleNamespace(**kwargs)
    p.w = p.width*p.pitch_mm
    p.side_recess = p.tie_thickness_mm+p.tie_side_clearance_mm
    p.tie_half_width = p.w/2-p.side_recess
    if (p.tie_side_clearance_mm < 0 or not 0 <= p.passage_flare_mm <= p.side_recess
            or not 0 < p.tie_bend_radius_mm < min(p.tie_half_width,(p.depth-p.passage_height_mm)/2)):
        raise ValueError("Tie recess needs room for both bends and the full strap thickness")
    p.fitting = p.zip_shape != "straight"
    p.hub = p.hub_distance_mm if p.fitting else 0
    p.l = p.hub if p.fitting else p.height*p.pitch_mm
    p.outlets = list(OUTLETS[p.zip_shape])
    p.ports = []
    for angle in p.outlets:
        dx,dy = VECTORS[angle]
        p.ports.append((p.l*dx,p.hub+p.l*dy,angle))
    p.mounts = [p.hub] if p.fitting else stations(p.first_mount_mm, p.l-5, p.station_pitch_mm)
    half = p.passage_width_mm/2 + p.passage_flare_mm
    p.passages = [p.first_passage_mm] if p.fitting else stations(p.first_passage_mm, p.l-half-1, p.station_pitch_mm)
    if p.fitting and (p.hub-p.first_passage_mm-half <= p.w/2 or
                      not p.edge_radius_mm < p.corner_radius_mm < p.w/2):
        raise ValueError("Leave each tie exit open beyond the central hub")
    if p.mount_size != "m3" or p.lock_size != "m3":
        raise ValueError("This seat and drill layout is sized for M3 hardware")
    if not p.passages or not p.mounts or min(p.passages)-half < p.tongue_reach_mm+p.socket_gap_mm+1:
        raise ValueError("Leave a full web between the receiving pocket and the tie paths")
    if (min(p.mounts) < p.tongue_reach_mm+5 or
            min(abs(m-y) for m in p.mounts for y in p.passages) < half+4):
        raise ValueError("Mounts need solid material clear of the joint and tie paths")
    if (p.passage_width_mm <= p.tie_width_mm or p.passage_height_mm <= p.tie_thickness_mm
            or p.passage_height_mm > p.depth-2 or p.station_pitch_mm < 2*half+1):
        raise ValueError("Check the tie envelope and the bridge thickness")
    if not (9 <= p.neck_width_mm < p.head_width_mm-2*p.socket_gap_mm < p.w-4
            and 0 < p.neck_length_mm < p.neck_length_mm+p.shoulder_run_mm < p.tongue_reach_mm-p.tip_chamfer_mm
            and 4 < p.lock_center_mm < p.tongue_reach_mm-4):
        raise ValueError("The key needs a neck, retaining shoulders and room around the nut")
    tip = p.depth-p.lock_length_mm
    if not (0 < tip <= p.nut_seat_mm-p.nut_thickness_mm
            and p.nut_seat_mm+1 <= p.tongue_thickness_mm <= p.depth-p.vertical_gap_mm-3):
        raise ValueError("The screw must pass through the seated nut and stop above the board")
    return p


def get_trunking_zip_tie(thing, **kwargs):
    import oobb

    extra = kwargs.get("cut_extra_mm", 0.02)
    p = layout(**kwargs)
    options = dict(w=p.w, l=p.l, d=p.depth, r=p.edge_radius_mm, passages=p.passages,
                   slot=p.passage_width_mm, clearance=p.passage_height_mm, flare=p.passage_flare_mm,
                   recess=p.side_recess, bend=p.tie_bend_radius_mm,
                   reach=p.tongue_reach_mm, thickness=p.tongue_thickness_mm, neck=p.neck_width_mm,
                   head=p.head_width_mm, straight=p.neck_length_mm, taper=p.shoulder_run_mm,
                   tip=p.tip_chamfer_mm, gap=p.socket_gap_mm, lift=p.vertical_gap_mm,
                   hub=p.hub,corner=p.corner_radius_mm,outlets=p.outlets,tie_inset=p.first_passage_mm)
    oobb.append_full(thing, type="positive", shape="raw_scad", module="trunking_zip_tie",
                     source=SOURCE.read_text(encoding="utf-8"), module_kwargs=options)
    for y in p.mounts:
        countersink(thing, [0, y, p.depth+extra], depth=p.depth+2*extra, radius_name=p.mount_size)
    countersink(thing, [0, p.lock_center_mm, p.depth+extra], depth=p.depth+2*extra, radius_name=p.lock_size)
    for x,y,angle in p.ports:
        dx,dy = VECTORS[angle]
        axis = [x+dx*p.lock_center_mm, y+dy*p.lock_center_mm, -extra]
        oobb.append_full(thing, type="negative", shape="oobb_hole", radius_name=p.lock_size,
                         depth=p.tongue_thickness_mm+2*extra, pos=axis)
        oobb.append_full(thing, type="negative", shape="oobb_nut", radius_name=p.lock_size, zz="bottom",
                         depth=p.nut_seat_mm+extra, pos=axis, overhang=True, rot=[0,0,angle])
