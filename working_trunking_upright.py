"""Upright slotted channels, flat lids and press-in floor keys."""

from pathlib import Path
from math import sqrt

from working_trunking import PITCH, countersink, fixing_centres, joint_dimensions, joint_pad, mounting_lifter, place_for_print
from working_trunking_fittings import fitting_plan, rounded_stations


def rise_dimensions(**kwargs):
    depth = kwargs.get("depth", 27)
    roof = kwargs.get("cap_mm", 1.6)
    lap_gap = kwargs.get("cover_clearance_mm", 0.3)
    arm = kwargs.get("rise_arm_mm", 15)
    return depth+2*roof+lap_gap, arm


def upright_part(thing, piece, **kwargs):
    import oobb

    width = kwargs.get("width", 3) * PITCH
    length = kwargs.get("height", 5) * PITCH
    depth = kwargs.get("depth", 27)
    puzzle_joint = kwargs.get("puzzle_joint", width != PITCH)
    paired_sockets = kwargs.get("paired_floor_sockets", False)
    compact_key = paired_sockets and kwargs.get("compact_floor_keys", width == PITCH)
    lifter = kwargs.get("lifter_height_mm", 3.6)
    cut_extra = kwargs.get("fixing_cut_extra_mm", 0.001)
    floor = kwargs.get("floor_mm", 1.6)
    fixing_top = kwargs.get("fixing_half_length_mm", 5.3)
    integral_end = piece == "end" and kwargs.get("integral_end_roof", False)
    stations = [y + length / 2 for y in fixing_centres(length)]
    joint = joint_dimensions(**kwargs)
    wall = kwargs.get("wall_mm", 1.6)
    base_down = kwargs.get("trunking_kind") == "base_down_run"
    socket_wall = kwargs.get("socket_wall_mm", wall)
    # Centre the compact socket in the strip of floor between the nut pad and the sill.
    socket_centre = (joint.pad_width/2 + width/2 - socket_wall)/2 if compact_key else width/4
    key_offset = kwargs.get("key_offset_mm", socket_centre)
    if piece == "run":
        # Leave space at both seams while retaining the support-free slope of the mounting boss.
        room = min(min(stations), length - max(stations)) - joint.link_length / 2 - joint.link_clearance
        fixing_top = min(fixing_top, max(4.0, room - (lifter - floor) - 0.1))
        lifter = min(lifter, floor + room - fixing_top - 0.1)
        if lifter < 1.9 or lifter <= floor:
            raise ValueError("The run needs more room between its screw joiner and mounting countersink")
    options = dict(
        piece=piece, width=width, length=length, depth=depth,
        fixings=stations, lifter=lifter, fixing_top=fixing_top, puzzle_joint=puzzle_joint,
        run_hook_start=kwargs.get("run_hook_start_mm", 1.8 if depth == 21 else 1.9),
        gap=kwargs.get("gap_mm", PITCH), sill=kwargs.get("slot_sill_mm", PITCH / 2),
        wall=wall, floor_t=floor,
        roof=kwargs.get("cap_mm", 1.6), skirt=kwargs.get("skirt_wall_mm", 1.6),
        lid_depth=kwargs.get("straight_cap_depth_mm", 7.5),
        barb=kwargs.get("rim_barb_mm", 2.25), hook_gap=kwargs.get("hook_clearance_mm", 0.2),
        flare=kwargs.get("finger_flare_mm", 3.0), preload=kwargs.get("finger_preload_mm", 1.5),
        end_gap=kwargs.get("cap_end_clearance_mm", 0.2),
        end_length=kwargs.get("end_plate_length_mm", PITCH), radius=kwargs.get("corner_radius_mm", 7),
        lap=kwargs.get("cover_lap_mm", 3.0), lap_gap=kwargs.get("cover_clearance_mm", 0.3),
        key_neck=kwargs.get("key_neck_width_mm", 4.0), key_head=kwargs.get("key_head_width_mm", 9.0),
        key_t=kwargs.get("key_thickness_mm", 2.2), key_gap=kwargs.get("key_clearance_mm", 0.2),
        key_bump=kwargs.get("key_detent_mm", 0.35),
        key_x=key_offset, end_notch=kwargs.get("end_notch_mm", 3.0),
        paired_sockets=paired_sockets, compact_key=compact_key,
        end_clearance=kwargs.get("end_latch_clearance_mm", 0.5),
    )
    if piece == "run" and "solid_span_mm" in kwargs:
        if base_down:
            options["base_down"] = True
        options["solid_span"] = kwargs["solid_span_mm"]
        options["slot_angle"] = kwargs.get("slot_angle_deg", 45.0)
        options["sill_extra"] = kwargs.get("sill_extra_lines", 0)*kwargs.get("sill_line_width_mm", 0.41)
        options["sill_overlap"] = kwargs.get("sill_overlap_mm", 5)
        options["adapter_half"] = [joint.link_width/2+joint.link_clearance, joint.link_length/2+joint.link_clearance]
        options["adapter_top"] = joint.boss_height+kwargs.get("link_thickness_mm", 2)+joint.link_clearance
    if piece == "junction_lid":
        options["relief_width"] = kwargs.get("skirt_relief_width_mm", 0)
        options["relief_inset"] = kwargs.get("skirt_relief_inset_mm", 12)
    if piece in ("rise", "rise_lid"):
        corner, arm = rise_dimensions(**kwargs)
        if arm <= joint.link_length/2+joint.link_clearance:
            raise ValueError("The rise needs straight ports deep enough for the screw joiner")
        options.update(rise_corner=corner, rise_arm=arm)
    if integral_end:
        pocket_half = joint.link_width/2 + joint.link_clearance
        pocket_reach = joint.link_length/2 + joint.link_clearance
        inner_radius = options["radius"]-wall
        corner_x = max(0, pocket_half-(width/2-options["radius"]))
        if corner_x >= inner_radius:
            raise ValueError("The adapter needs more width inside the rounded end")
        # Leave one wall around the two far corners of the rectangular adapter.
        end_length = pocket_reach + wall + inner_radius-sqrt(inner_radius**2-corner_x**2)
        joint.boss_height -= kwargs.get("link_skirt_depth_mm", 1.75)
        joint.nut_depth = kwargs.get("end_nut_depth_mm", 2.45)
        if joint.boss_height-joint.nut_depth < 0.79:
            raise ValueError("The end nut needs a retaining shoulder above the hex")
        options.update(integral_end=True, end_length=end_length, adapter_half=[pocket_half,pocket_reach],
                       end_deck=joint.boss_height, screw_inset=joint.joint_inset,
                       driver_diameter=kwargs.get("driver_access_diameter_mm", 7.8))
    if piece != "key" and "cap_interlock_depth_mm" in kwargs:
        options["interlock_depth"] = kwargs["cap_interlock_depth_mm"]
        if "wall_inset_mm" in kwargs:
            options["wall_inset"] = kwargs["wall_inset_mm"]
        if "cap_catch_edge_inset_mm" in kwargs:
            options["catch_edge_inset"] = kwargs["cap_catch_edge_inset_mm"]
    pad_half = options["key_head"]/2 + options["key_gap"] + 1.4
    if width - 2 * options["wall"] <= joint.link_width:
        raise ValueError("The screw joiner must fit between the channel walls")
    if compact_key:
        socket_half = options["key_head"]/2 + max(options["key_gap"], options["key_bump"]+0.06)
        if key_offset-socket_half <= joint.pad_width/2 or key_offset+socket_half >= width/2-socket_wall or options["key_t"] > floor:
            raise ValueError("The compact floor socket must clear the nut pad and side wall, with the key flush in the floor")
    elif puzzle_joint and (abs(key_offset) - pad_half <= joint.link_width/2 or abs(key_offset) + pad_half >= width/2 - options["wall"]):
        raise ValueError("The offset puzzle pad needs room between the centre screw joiner and the side wall")
    sources = Path(__file__).parent / "source_file"
    source = (sources / "trunking_upright.scad").read_text(encoding="utf-8")
    source += "\n" + (sources / "trunking_loft.scad").read_text(encoding="utf-8")
    if piece in ("junction", "junction_lid"):
        corners, ports = fitting_plan(kwargs["trunking_kind"].removeprefix("upright_"), **kwargs)
        options["stations"] = rounded_stations(corners, ports, **kwargs)
        options["ports"] = ports
    oobb.append_full(thing, type="positive", shape="raw_scad", module="trunking_upright",
                     source=source, module_kwargs=options)
    if piece in ("run", "end"):
        joint_pad(thing, (0, 0, 0, -1), joint, add_pad=not integral_end)
    if piece == "rise":
        joint_pad(thing, (0, -arm, 0, -1), joint)
        joint_pad(thing, (0, arm, 0, 1), joint, frame=([0,corner,corner],[90,0,0]))
    if piece in ("rise", "rise_lid"):
        stand_off = width/2 if piece == "rise" else width/2+options["lap_gap"]+options["skirt"]
        place_for_print(thing, print_rotation=[0,-90,0], pos=[0,0,stand_off])
    if integral_end:
        top = depth+2*options["roof"]+options["lap_gap"]
        place_for_print(thing, print_rotation=[0,180,0], pos=[0,0,top])
    if piece == "junction":
        joint.lifter_height = lifter
        joint.lifter_radius = kwargs.get("lifter_radius_mm", 5.2)
        for port in ports:
            joint_pad(thing, port, joint)
        mounting_lifter(thing, 0, 0, joint)
    if piece == "run":
        joint_pad(thing, (0, length, 0, 1), joint)
        for y in stations:
            # Extend the cutter past both planes to avoid a coincident skin over the cone.
            countersink(thing, [0, y, lifter+cut_extra], depth=lifter+2*cut_extra)
        # Keep the long floor centred beside its roof-down lid on the same plate.
        if base_down:
            place_for_print(thing, print_rotation=[0, 0, 0], pos=[0, -length/2, 0])
        else:
            place_for_print(thing, print_rotation=[90, 0, 0], pos=[0, depth/2, 0])


def get_trunking_base_down(thing, **kwargs):
    kwargs.setdefault("trunking_kind", "base_down_run")
    upright_part(thing, "run", **kwargs)


def get_trunking_upright(thing, **kwargs):
    upright_part(thing, "run", **kwargs)


def get_trunking_upright_cap(thing, **kwargs):
    upright_part(thing, "run_lid", **kwargs)


def get_trunking_upright_end(thing, **kwargs):
    upright_part(thing, "end", **kwargs)


def get_trunking_upright_end_cap(thing, **kwargs):
    upright_part(thing, "end_lid", **kwargs)


def get_trunking_upright_link(thing, **kwargs):
    upright_part(thing, "key", **kwargs)


def get_trunking_upright_rise(thing, **kwargs):
    upright_part(thing, "rise", **kwargs)


def get_trunking_upright_rise_cap(thing, **kwargs):
    upright_part(thing, "rise_lid", **kwargs)


def get_trunking_upright_junction(thing, **kwargs):
    upright_part(thing, "junction", **kwargs)


def get_trunking_upright_junction_cap(thing, **kwargs):
    upright_part(thing, "junction_lid", **kwargs)


def upright_offsets(**kwargs):
    half = kwargs.get("width", 3) * PITCH / 2
    flare = kwargs.get("finger_flare_mm", 3.0)
    preload = kwargs.get("finger_preload_mm", 1.5)
    barb = kwargs.get("rim_barb_mm", 2.25)
    wall = kwargs.get("skirt_wall_mm", 1.6)
    gap = kwargs.get("print_gap_mm", 6)
    end = kwargs.get("trunking_kind") == "upright_end"
    base_edge = half + barb + (0 if end else flare)
    cap_edge = half + flare - preload + barb + kwargs.get("hook_clearance_mm", 0.2) + wall
    if kwargs.get("paired_floor_sockets", False):
        cap_edge = half
    if end:
        cap_edge += kwargs.get("cover_clearance_mm", 0.3) + wall
    key_edge = kwargs.get("key_head_width_mm", 9.0) / 2 + kwargs.get("key_detent_mm", 0.35)
    if kwargs.get("trunking_kind") == "upright_rise":
        corner, arm = rise_dimensions(**kwargs)
        reach = corner+arm
        lid_reach = reach+kwargs.get("cover_lap_mm", 3)+kwargs.get("cap_end_clearance_mm", 0.2)
        return [lid_reach+gap,0,0], [-reach-key_edge-gap,0,0]
    if kwargs.get("trunking_kind") in ("upright_bend", "upright_tee", "upright_cross"):
        arm = kwargs.get("fitting_arm_mm", 1.5 * PITCH)
        reach = half + arm + kwargs.get("cover_lap_mm", 3) + kwargs.get("cap_end_clearance_mm", 0.2)
        return [2*reach + 2*key_edge + gap, 0, 0], [-reach - 2*key_edge - gap, 0, 0]
    return [base_edge + cap_edge + gap, 0, 0], [-base_edge - key_edge - gap, 0, 0]


def upright_preview(folder, **kwargs):
    from working_trunking_render import render_print_preview
    render_print_preview(folder, **kwargs)
