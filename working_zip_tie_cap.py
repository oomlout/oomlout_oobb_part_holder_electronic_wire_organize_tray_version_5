"""Derive cover dimensions and snap positions from the matching zip-tie base."""
from pathlib import Path
from math import acos, cos, sin, sqrt
from types import SimpleNamespace

import yaml

from working_zip_tie import layout

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "source_file/trunking_zip_tie_cap.scad"


def foot_profile(p):
    """Trace the base corner with running clearance, then blend into the wall."""
    radius = p.base.edge_radius_mm
    centre = p.base.w/2-radius
    reach = radius-p.foot_engagement_mm
    guide = radius+p.foot_clearance_mm
    if not (0 < p.foot_clearance_mm < p.side_gap_mm and 0 < reach < radius
            and radius-sqrt(guide**2-reach**2) > .05):
        raise ValueError("Keep the cap return clear of the board and base corner")
    angle = acos(reach/guide)
    points = [[centre+reach+.25,0]]
    for i in range(13):
        a = angle*(1-i/12)
        points.append([centre+guide*cos(a),radius-guide*sin(a)])
    points.append([p.inner,radius+.6])
    return points


def cap_layout(**kwargs):
    kwargs.setdefault("base_count",1)
    kwargs.setdefault("wall_mm",1.23)
    kwargs.setdefault("roof_mm",1.6)
    kwargs.setdefault("side_gap_mm",.35)
    kwargs.setdefault("foot_engagement_mm",0)
    kwargs.setdefault("foot_clearance_mm",.15)
    kwargs.setdefault("seam_gap_mm",.4)
    kwargs.setdefault("finger_width_mm",5.6)
    kwargs.setdefault("relief_mm",1.15)
    kwargs.setdefault("relief_height_mm",None)
    kwargs.setdefault("hook_engagement_mm",1.5)
    kwargs.setdefault("hook_clearance_mm",.25)
    kwargs.setdefault("arm_play_mm",.35)
    kwargs.setdefault("print_gap_mm",8)
    kwargs.setdefault("roof_width_units",0)
    kwargs.setdefault("step_clearance_mm",.6)
    kwargs.setdefault("split_mm",None)
    kwargs.setdefault("window_offset_mm",6)
    kwargs.setdefault("window_width_mm",5.8)
    kwargs.setdefault("window_bottom_mm",11.6)
    kwargs.setdefault("window_height_mm",3.4)
    kwargs.setdefault("overlap_mm",11)
    kwargs.setdefault("lip_clearance_mm",.35)
    kwargs.setdefault("clip_width_mm",4.8)
    kwargs.setdefault("clip_engagement_mm",.9)
    p = SimpleNamespace(**kwargs)
    base = yaml.safe_load((ROOT/"config/part_details"/p.base_id/"working.yaml").read_bytes())
    b = p.base = layout(**base)
    if (b.zip_shape != p.zip_shape or b.width != p.width or type(p.base_count)!=int
            or p.base_count < 1 or (b.fitting and p.base_count!=1)
            or (not b.fitting and b.height*p.base_count != p.height)):
        raise ValueError("The cap must follow its matching base")
    # A strip's hole grid restarts at each puzzle seam.
    p.strip_length = b.l
    if p.base_count>1:
        b.passages = [i*b.l+y for i in range(p.base_count) for y in b.passages]
        b.mounts = [i*b.l+y for i in range(p.base_count) for y in b.mounts]
        b.l *= p.base_count
    p.inner = b.w/2+p.side_gap_mm
    p.foot = p.inner+p.wall_mm
    p.return_points = foot_profile(p) if p.foot_engagement_mm else []
    p.top = p.roof_width_units*b.pitch_mm/2 or p.foot
    p.step = b.depth+p.step_clearance_mm
    p.tip = b.tie_half_width-p.hook_engagement_mm
    p.arm = b.tie_half_width+p.arm_play_mm
    p.seat = b.passage_height_mm-p.hook_clearance_mm
    p.ports = [180,*b.outlets] if b.fitting else []
    p.end_gap = p.seam_gap_mm/2
    p.installed_height = p.depth+(p.lip_clearance_mm+p.roof_mm if b.fitting else 0)
    if (p.depth <= b.depth+p.roof_mm or p.top < p.foot or p.wall_mm <= 0
            or p.side_gap_mm <= 0 or p.end_gap < 0):
        raise ValueError("Check cover height, width, wall and seam allowances")
    if not (p.step+p.wall_mm < p.window_bottom_mm and
            p.window_bottom_mm+p.window_height_mm < p.depth-p.roof_mm and
            p.window_offset_mm-p.window_width_mm/2 > p.end_gap):
        raise ValueError("Keep the clip opening in the upper wall")
    p.ranges = []
    p.hooks = []
    if b.fitting:
        reach = p.clip_engagement_mm+p.lip_clearance_mm
        extent = p.clip_width_mm/2+p.relief_mm
        ledge = p.step+p.wall_mm
        if p.relief_height_mm is None:
            p.relief_height_mm = p.depth+p.lip_clearance_mm-ledge-.8
        if not p.window_bottom_mm+p.window_height_mm < ledge+p.relief_height_mm < p.depth:
            raise ValueError("The spring slots must extend past the catch and stop below the roof")
        if not (0 < p.clip_width_mm < p.window_width_mm and p.relief_mm > 0
                and 0 < p.clip_engagement_mm < p.wall_mm and p.lip_clearance_mm > 0
                and reach*2+.4 < p.window_height_mm
                and extent < p.window_offset_mm < p.overlap_mm-extent
                and p.top+p.lip_clearance_mm+p.wall_mm < b.hub-p.end_gap):
            raise ValueError("Check sleeve clearance, window size and spring travel")
    else:
        if not (0 < p.hook_engagement_mm < b.tie_bend_radius_mm and 0 < p.arm_play_mm
                and p.arm+p.wall_mm < p.inner and 0 < p.hook_clearance_mm < b.passage_height_mm-2
                and p.inner-p.tip+.5 < p.finger_width_mm < b.passage_width_mm):
            raise ValueError("Check upright hook travel and width against the tie passage")
        limits = [0,p.split_mm,b.l] if p.split_mm else [0,b.l]
        if len(limits)-1 != len(p.printed_pieces):
            raise ValueError("One printed piece per upright section is required")
        if not set(p.skip_passages).issubset(range(1,len(b.passages)+1)):
            raise ValueError("Missing tie passage")
        p.hooks = [b.passages[i-1] for i in p.skip_passages]
        for a,z in zip(limits,limits[1:]):
            if not 0 < z-a <= 250 or not any(a < y < z for y in p.hooks):
                raise ValueError("Every upright section needs a snap and must fit the P1S")
            if min(abs(y-edge) for y in p.hooks for edge in (a,z)) <= b.passage_width_mm/2+p.end_gap:
                raise ValueError("Move the section boundary away from the snap")
            p.ranges.append([a+p.end_gap,z-p.end_gap])
    return p


def get_trunking_zip_tie_cap(thing, **kwargs):
    import oobb

    piece = kwargs.get("cap_piece",0)
    p = cap_layout(**kwargs)
    b = p.base
    options = dict(h=p.depth,t=p.wall_mm,roof=p.roof_mm,inner=p.inner,top=p.top,step=p.step,
                   arm=p.arm,tip=p.tip,seat=p.seat,tab=p.finger_width_mm,relief=p.relief_mm,
                   spans=p.ranges,stations=p.hooks,ports=p.ports,hub=b.hub,length=b.l,
                   window=[p.window_offset_mm,p.window_width_mm,p.window_bottom_mm,p.window_height_mm],
                   overlap=p.overlap_mm,fit=p.lip_clearance_mm,clip=p.clip_width_mm,
                   bite=p.clip_engagement_mm,end_gap=p.end_gap,print_gap=p.print_gap_mm,piece=piece)
    if p.return_points:
        options["toe"] = p.return_points
    if b.fitting:
        options["relief_height"] = p.relief_height_mm
    oobb.append_full(thing,type="positive",shape="raw_scad",module="trunking_zip_tie_cap",
                     source=SOURCE.read_text(encoding="utf-8"),module_kwargs=options)
