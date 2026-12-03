"""Upright single-repeat channel, flat lids and a common press-in floor key."""

from pathlib import Path
import subprocess

from working_trunking import PITCH, countersink, fixing_centres, joint_dimensions, joint_pad, mounting_lifter, place_for_print
from working_trunking_fittings import fitting_plan, rounded_stations


def upright_part(thing, piece, **kwargs):
    import oobb

    width = kwargs.get("width", 3) * PITCH
    length = kwargs.get("height", 5) * PITCH
    depth = kwargs.get("depth", 27)
    puzzle_joint = kwargs.get("puzzle_joint", width != PITCH)
    key_offset = kwargs.get("key_offset_mm", width / 4)
    lifter = kwargs.get("lifter_height_mm", 3.6)
    floor = kwargs.get("floor_mm", 1.6)
    fixing_top = kwargs.get("fixing_half_length_mm", 5.3)
    stations = [y + length / 2 for y in fixing_centres(length)]
    joint = joint_dimensions(**kwargs)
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
        wall=kwargs.get("wall_mm", 1.6), floor_t=floor,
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
        end_clearance=kwargs.get("end_latch_clearance_mm", 0.5),
    )
    pad_half = options["key_head"]/2 + options["key_gap"] + 1.4
    if width - 2 * options["wall"] <= joint.link_width:
        raise ValueError("The screw joiner must fit between the channel walls")
    if puzzle_joint and (abs(key_offset) - pad_half <= joint.link_width/2 or abs(key_offset) + pad_half >= width/2 - options["wall"]):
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
        joint_pad(thing, (0, 0, 0, -1), joint)
    if piece == "junction":
        joint.lifter_height = lifter
        joint.lifter_radius = kwargs.get("lifter_radius_mm", 5.2)
        for port in ports:
            joint_pad(thing, port, joint)
        mounting_lifter(thing, 0, 0, joint)
    if piece == "run":
        joint_pad(thing, (0, length, 0, 1), joint)
        for y in stations:
            countersink(thing, [0, y, lifter], depth=lifter)
        # Cut hardware in assembly coordinates before standing the complete base on its socket end.
        place_for_print(thing, print_rotation=[90, 0, 0], pos=[0, depth/2, 0])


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
    if end:
        cap_edge += kwargs.get("cover_clearance_mm", 0.3) + wall
    key_edge = kwargs.get("key_head_width_mm", 9.0) / 2 + kwargs.get("key_detent_mm", 0.35)
    if kwargs.get("trunking_kind") in ("upright_bend", "upright_tee", "upright_cross"):
        arm = kwargs.get("fitting_arm_mm", 1.5 * PITCH)
        reach = half + arm + kwargs.get("cover_lap_mm", 3) + kwargs.get("cap_end_clearance_mm", 0.2)
        return [2*reach + 2*key_edge + gap, 0, 0], [-reach - 2*key_edge - gap, 0, 0]
    return [base_edge + cap_edge + gap, 0, 0], [-base_edge - key_edge - gap, 0, 0]


def upright_preview(folder, **kwargs):
    openscad = kwargs["openscad"]
    mode = kwargs.get("mode", "3dpr")
    folder = Path(folder)
    subprocess.run([openscad, "-o", str(folder / "preview.png"), "--imgsize", "900,540",
                    "--viewall", "--autocenter", "--projection", "o", "--colorscheme", "Tomorrow",
                    str(folder / f"{mode}.scad")], check=True)
