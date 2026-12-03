"""OOBB recipes for a slotted wire channel, clip-on cap and floor splice."""

import math
from pathlib import Path
import subprocess
from types import SimpleNamespace

PITCH = 15.0


def joint_dimensions(**kwargs):
    """Square nut pads and mating screw joiner, common to both print orientations."""
    d = SimpleNamespace()
    d.floor = kwargs.get("floor_mm", 1.6)
    d.nut_depth = kwargs.get("nut_pocket_mm", 3.0)
    d.boss_height = kwargs.get("joint_boss_height_mm", d.nut_depth + 0.6)
    d.joint_inset = kwargs.get("joint_inset_mm", 5.0)
    d.link_width = kwargs.get("link_width_mm", 9.4)
    d.link_end_margin = kwargs.get("link_end_margin_mm", 4.9)
    d.link_thickness = kwargs.get("link_thickness_mm", 2.0)
    d.link_wall = kwargs.get("link_wall_mm", 0.8)
    d.link_clearance = kwargs.get("link_clearance_mm", 0.25)
    d.link_drop = kwargs.get("link_skirt_depth_mm", d.boss_height - d.floor - d.link_clearance)
    d.link_length = 2 * (d.joint_inset + d.link_end_margin)
    inset = d.link_wall + d.link_clearance
    d.pad_width = d.link_width - 2 * inset
    d.pad_length = d.link_length / 2 - inset
    if not 0 < d.nut_depth < d.boss_height:
        raise ValueError("The nut pockets need a roof above the hex recess")
    if d.pad_width <= 6.0 or min(d.joint_inset, d.pad_length - d.joint_inset) <= 3.462:
        raise ValueError("Leave material around the M3 hex nut in each rectangular pad")
    return d


def dimensions(**kwargs):
    """Shared mating dimensions. The datum is the underside of the base."""
    straight = kwargs.get("trunking_kind", "straight") == "straight"
    straight_inset = kwargs.get("straight_skirt_inset_mm", 0.4)
    straight_flare = kwargs.get("straight_finger_flare_mm", 0.2)
    d = joint_dimensions(**kwargs)
    d.width = kwargs.get("width", 3) * PITCH
    d.length = kwargs.get("height", 20) * PITCH
    d.depth = kwargs.get("depth", 27)
    d.wall = kwargs.get("wall_mm", 1.6)
    d.root = kwargs.get("slot_sill_mm", PITCH / 2)
    d.riser_wall = kwargs.get("riser_wall_mm", max(d.wall, 2.0))
    d.transition_z = kwargs.get("wall_transition_height_mm", 8.8)
    d.roof = kwargs.get("cap_mm", 1.6)
    d.cap_end_gap = kwargs.get("cap_end_clearance_mm", 0.2)
    straight_cap_depth = kwargs.get("straight_cap_depth_mm", PITCH / 2)
    default_skirt = straight_cap_depth - d.roof if straight else PITCH
    d.skirt = kwargs.get("skirt_height_mm", default_skirt)
    d.skirt_wall = kwargs.get("skirt_wall_mm", 1.6)
    d.edge_chamfer = kwargs.get("cap_edge_chamfer_mm", 0.6)
    d.clip_clearance = kwargs.get("clip_clearance_mm", 0.25)
    d.clip_axial_clearance = kwargs.get("clip_axial_clearance_mm", 0.2)
    d.bead = kwargs.get("wall_bead_mm", 1.1)
    d.tooth = kwargs.get("clip_tooth_mm", 1.27)
    d.tooth_land = kwargs.get("clip_contact_height_mm", 0.4)
    d.lock_angle = kwargs.get("locking_angle_deg", 45)
    d.entry_angle = kwargs.get("lead_in_angle_deg", 58)
    # One rim datum lets the deep fitting lids also latch over the straight runs.
    d.bead_drop = kwargs.get("wall_bead_drop_mm", 2.3)
    d.lifter_radius = kwargs.get("lifter_radius_mm", 5.2)
    d.lifter_height = kwargs.get("lifter_height_mm", 3.6)
    d.corner_radius = kwargs.get("corner_radius_mm", 7.0)
    d.overlap = kwargs.get("fitting_overlap_mm", PITCH)
    d.cover_lap = kwargs.get("cover_lap_mm", 3.0)
    d.cover_clearance = kwargs.get("cover_clearance_mm", 0.3)

    if any(not math.isfinite(value) or value <= 0 for value in vars(d).values()):
        raise ValueError("Trunking dimensions and clearances must be finite and positive")
    if d.length < 3 * PITCH:
        raise ValueError("Allow at least 3 units of length for both joints and a floor fixing")
    if min(d.link_width / 2, d.joint_inset, d.link_end_margin) <= 3.6 or d.link_thickness < 1.9:
        raise ValueError("The joiner roof must contain two separate M3 countersinks")
    if d.boss_height - d.link_drop <= d.floor:
        raise ValueError("Leave clearance between the joiner skirt and the floor")
    if d.width - 2 * (d.wall + d.bead) <= d.link_width:
        raise ValueError("The joiner cap must pass between the channel fingers")
    if d.width - 2 * d.riser_wall < max(d.link_width, 2 * d.lifter_radius):
        raise ValueError("The floor hardware must fit between the side walls")
    if d.width <= 2 * (d.wall + d.bead) or not d.wall <= d.riser_wall <= d.wall + d.bead:
        raise ValueError("Allow room for the finger walls and the tapered transition to the riser")
    if not d.clip_clearance < d.tooth < d.bead + d.clip_clearance:
        raise ValueError("The cap tooth must engage the bead and clear the side wall")
    if not 45 <= d.lock_angle < d.entry_angle < 90:
        raise ValueError(
            "Use a printable locking flank of at least 45 degrees and a steeper entry flank"
        )
    if not d.floor <= d.root < d.depth - d.skirt:
        raise ValueError("The base depth must leave a cable exit above the riser and below the skirt")
    if not d.floor < d.lifter_height or not d.nut_depth < d.boss_height:
        raise ValueError("The lifters must rise above the floor and the nut pockets need a roof")
    if d.depth <= max(d.lifter_height, d.boss_height + d.link_thickness):
        raise ValueError("Allow room under the cap for the installed hardware")
    d.lock_slope = math.tan(math.radians(d.lock_angle))
    d.entry_slope = math.tan(math.radians(d.entry_angle))
    d.finger_flare = straight_flare if straight else 0.0
    if not math.isfinite(d.finger_flare) or d.finger_flare < 0:
        raise ValueError("Use a finite, non-negative projection for the straight finger tips")
    lapped = kwargs.get("trunking_kind") in ("tee", "end_plate")
    d.cover_rise = d.roof + d.cover_clearance if lapped else 0.0
    d.cover_widen = d.skirt_wall + d.cover_clearance if lapped else 0.0
    d.cover_reach = d.cover_lap + d.cap_end_gap if lapped else 0.0
    d.skirt_inset = straight_inset if straight else 0.0
    d.skirt_slope = d.skirt_inset / d.skirt
    if not 0 <= d.skirt_slope < 1 / d.lock_slope:
        raise ValueError("The inward skirt angle must leave room for the retaining flank")
    d.engagement = d.tooth - d.clip_clearance
    d.tooth_drop = d.bead_drop + d.engagement * d.lock_slope + d.clip_axial_clearance
    # Intersect each fixed-angle flank with the canted skirt in its printed, relaxed shape.
    d.lock_start = d.tooth_drop - d.tooth * d.lock_slope / (1 - d.skirt_slope * d.lock_slope)
    lead_width = d.tooth - d.skirt_slope * d.tooth_land
    d.lead_end = d.tooth_drop + d.tooth_land + lead_width * d.entry_slope / (1 + d.skirt_slope * d.entry_slope)
    d.transition_z = max(d.transition_z, d.root, d.lifter_height, d.boss_height + d.link_thickness)
    if (
        not d.bead * d.entry_slope
        < d.bead_drop
        < d.depth - d.transition_z - d.bead * (1 + d.lock_slope)
    ):
        raise ValueError("The external bead must fit between the riser and rim")
    if d.lock_start <= 0 or lead_width <= 0 or d.lead_end >= d.skirt:
        raise ValueError("The locking rail and its lead-in must fit inside the skirt")
    if d.edge_chamfer >= min(d.roof, d.skirt_wall) or d.cap_end_gap * 2 >= d.length:
        raise ValueError("The cap chamfer and end clearances must fit the roof")
    return d


def wall_spans(length, **kwargs):
    """Centre the slot train. Whole five-unit repeats meet with two half fingers."""
    gap = kwargs.get("gap_mm", PITCH)
    finger = kwargs.get("finger_mm", 4 * PITCH)
    repeat = gap + finger
    slots = max(1, math.floor(length / repeat + 0.5))
    end_finger = (length - slots * gap - (slots - 1) * finger) / 2
    start = -length / 2
    spans = []
    for index in range(slots):
        stop = start + (end_finger if index == 0 else finger)
        spans.append((start, stop))
        start = stop + gap
    spans.append((start, length / 2))
    return spans


def fixing_centres(length, **kwargs):
    """The facing end fixings of any two sections are exactly three units apart."""
    spacing = kwargs.get("spacing_mm", 3 * PITCH)
    minimum_spacing = kwargs.get("minimum_spacing_mm", 10.4)
    last = (length - spacing) / 2
    centres = []
    station = -last
    while station <= last - minimum_spacing:
        centres.append(station)
        station += spacing
    centres.append(last)
    return centres


def box(thing, size, pos, **kwargs):
    import oobb

    kwargs.setdefault("type", "positive")
    kwargs.setdefault("shape", "oobb_cube_center")
    oobb.append_full(thing, size=size, pos=pos, **kwargs)


def section_profile(thing, points, start, stop, **kwargs):
    """Extrude an X/Z outline along Y, from start to stop."""
    import oobb

    kwargs.setdefault("type", "positive")
    kwargs.setdefault("shape", "polygon")
    kwargs.setdefault("rot", [90, 0, 0])
    oobb.append_full(thing, points=points, height=stop - start, pos=[0, stop, 0], **kwargs)


def countersink(thing, pos, **kwargs):
    import oobb

    kwargs.setdefault("depth", 3.6)
    kwargs.setdefault("type", "negative")
    kwargs.setdefault("shape", "oobb_screw_countersunk")
    kwargs.setdefault("radius_name", "m3")
    kwargs.setdefault("zz", "top")
    kwargs.setdefault("hole", True)
    kwargs.setdefault("nut_include", False)
    kwargs.setdefault("overhang", False)
    oobb.append_full(thing, pos=pos, **kwargs)


def place_for_print(thing, **kwargs):
    angle = kwargs.get("print_angle", 45)
    pos = kwargs.get("pos", [0, 0, 0])
    pieces = thing["components"]
    thing["components"] = []
    thing["components"].append(
        {
            "type": "rotation",
            "typetype": "positive",
            "objects": pieces,
            "rot": kwargs.get("print_rotation", [0, 0, angle]),
            "pos": pos,
        }
    )


def base_profiles(d):
    outer = d.width / 2
    finger_face = outer - d.bead
    inner = finger_face - d.wall
    ridge_z = d.depth - d.bead_drop
    shoulder_z = d.transition_z + d.bead
    if d.finger_flare:
        rim = outer + d.finger_flare
        slope = (rim - finger_face) / (d.depth - d.root)
        # Form a groove through both faces of the inclined wall for the existing lid hook.
        crest = rim - slope * d.bead_drop
        groove_top = ridge_z - (crest - finger_face) * d.lock_slope
        groove_bottom_drop = d.tooth_drop + d.tooth_land + d.clip_axial_clearance
        entry_drop = (groove_bottom_drop + (rim - finger_face) * d.entry_slope) / (1 + slope * d.entry_slope)
        if slope > 1 or d.depth - entry_drop <= d.root or groove_top <= d.depth - groove_bottom_drop:
            raise ValueError("Allow room for both printable ramps on the flared fingers")
        if d.root - d.bead < d.floor:
            raise ValueError("Allow room under the finger roots for the inner wall transition")
        finger = [
            [finger_face, d.root],
            [rim - slope * entry_drop, d.depth - entry_drop],
            [finger_face, d.depth - groove_bottom_drop],
            [finger_face, groove_top],
            [crest, ridge_z],
            [rim, d.depth],
        ]
        outside = [[outer, 0], [outer, d.root]] + finger
        inside = [[outer - d.riser_wall, d.floor], [outer - d.riser_wall, d.root - d.bead]]
        inside.extend([[x - d.wall, z] for x, z in finger])
        return outside, inside
    outside = [
        [outer, 0],
        [outer, d.transition_z],
        [finger_face, shoulder_z],
        [finger_face, ridge_z - d.bead * d.lock_slope],
        [outer, ridge_z],
        [finger_face, ridge_z + d.bead * d.entry_slope],
        [finger_face, d.depth],
    ]
    inside = [
        [outer - d.riser_wall, d.floor],
        [outer - d.riser_wall, d.transition_z],
        [inner, shoulder_z],
        [inner, d.depth],
    ]
    return outside, inside


def joint_pad(thing, port, d):
    import oobb

    x, y, dx, dy = port
    size = [d.pad_length, d.pad_width] if dx else [d.pad_width, d.pad_length]
    centre = [x - dx * d.pad_length / 2, y - dy * d.pad_length / 2, 0]
    box(thing, [*size, d.boss_height], centre)
    axis = [x - dx * d.joint_inset, y - dy * d.joint_inset, 0]
    oobb.append_full(
        thing,
        type="negative",
        shape="oobb_nut",
        radius_name="m3",
        zz="bottom",
        depth=d.nut_depth,
        rot=[0, 0, 0 if dx else 90],  # Put the flats against the two long sides.
        pos=axis,
    )
    oobb.append_full(
        thing, type="negative", shape="oobb_hole", radius_name="m3", depth=d.boss_height, pos=axis
    )


def mounting_lifter(thing, x, y, d):
    import oobb

    oobb.append_full(
        thing, type="positive", shape="cylinder", r=d.lifter_radius, h=d.lifter_height, pos=[x, y, 0]
    )
    countersink(thing, [x, y, d.lifter_height], depth=d.lifter_height)


def get_trunking(thing, **kwargs):
    d = dimensions(**kwargs)
    outer = d.width / 2
    spans = wall_spans(d.length)
    outside, inside = base_profiles(d)
    right_wall = outside + list(reversed(inside))
    outline = right_wall + [[-x, z] for x, z in reversed(right_wall)]
    section_profile(thing, outline, -d.length / 2, d.length / 2)
    for left_span, right_span in zip(spans, spans[1:]):
        start = left_span[1]
        stop = right_span[0]
        # Only cut the walls, so even an unusually low sill preserves the hardware.
        for side in (-1, 1):
            cut_width = d.wall + d.bead + d.finger_flare + 1
            cut_x = side * (outer + d.finger_flare + 0.5 - cut_width / 2)
            box(
                thing,
                [cut_width, stop - start, d.depth],
                [cut_x, (start + stop) / 2, d.root],
                type="negative",
            )

    for y in fixing_centres(d.length, minimum_spacing_mm=2 * d.lifter_radius):
        mounting_lifter(thing, 0, y, d)
    for end in (-1, 1):
        joint_pad(thing, (0, end * d.length / 2, 0, end), d)
    place_for_print(thing, **kwargs)


def cap_profiles(d):
    inner = d.width / 2 + d.clip_clearance
    outer = inner + d.skirt_wall
    tooth_x = inner - d.skirt_slope * d.tooth_drop - d.tooth
    outside = [
        [outer - d.edge_chamfer, 0],
        [outer, d.edge_chamfer],
        [outer, d.roof],
        [outer - d.skirt_inset, d.roof + d.skirt],
    ]
    inside = [
        [inner, d.roof],
        [inner - d.skirt_slope * d.lock_start, d.roof + d.lock_start],
        [tooth_x, d.roof + d.tooth_drop],
        [tooth_x, d.roof + d.tooth_drop + d.tooth_land],
        [inner - d.skirt_slope * d.lead_end, d.roof + d.lead_end],
        [inner - d.skirt_inset, d.roof + d.skirt],
    ]
    return outside, inside


def get_trunking_cap(thing, **kwargs):
    d = dimensions(**kwargs)
    fitting_ends = kwargs.get("fitting_ends", 0)
    half_length = (d.length - fitting_ends * d.overlap) / 2 - d.cap_end_gap
    if half_length <= 0:
        raise ValueError("The selected fittings leave no length for the straight cap")
    outside, inside = cap_profiles(d)
    right_skirt = outside + list(reversed(inside))
    outline = right_skirt + [[-x, z] for x, z in reversed(right_skirt)]
    section_profile(thing, outline, -half_length, half_length)
    place_for_print(thing, **kwargs)


def get_trunking_cap_one_fitting(thing, **kwargs):
    get_trunking_cap(thing, **dict(kwargs, fitting_ends=1))


def get_trunking_cap_two_fittings(thing, **kwargs):
    get_trunking_cap(thing, **dict(kwargs, fitting_ends=2))


def get_trunking_link(thing, **kwargs):
    d = dimensions(**kwargs)
    pos = kwargs.get("pos", [0, 0, 0])
    # Roof on the bed. The skirt is continuous around both pads once seated.
    box(thing, [d.link_width, d.link_length, d.link_thickness + d.link_drop], pos)
    cavity = [pos[0], pos[1], pos[2] + d.link_thickness]
    inside = [d.link_width - 2 * d.link_wall, d.link_length - 2 * d.link_wall, d.link_drop + 0.1]
    box(thing, inside, cavity, type="negative")
    for end in (-1, 1):
        y = pos[1] + end * d.joint_inset
        countersink(thing, [pos[0], y, pos[2]], depth=d.link_thickness, rot=[180, 0, 0])


def get_trunking_preview(folder, **kwargs):

    d = dimensions(**kwargs)
    angle = kwargs.get("print_angle", 45)
    mode = kwargs.get("mode", "3dpr")
    openscad = kwargs["openscad"]
    folder = Path(folder)
    scene = folder / "assembly.scad"
    scene.write_text(
        f"""// Select a view in the OpenSCAD Customizer.
view = "cutaway"; // [cutaway, section, parts, joint]
length = {d.length};
width = {d.width};
module base() {{
    color("#447f88") rotate([0, 0, {-angle}]) import("{mode}_base.stl", convexity=24);
}}
module cap() {{
    color("#c4d1d1") rotate([0, 0, {-angle}]) import("{mode}_cap.stl", convexity=24);
}}
module link() {{
    color("#d08b43") translate([0, 0, {d.link_thickness}]) rotate([0, 180, 0])
        import("{mode}_link.stl");
}}
module seated_cap() {{
    translate([0, 0, {d.depth+d.roof}]) rotate([0, 180, 0]) cap();
}}
module section_slab() {{
    translate([-width, -0.5, -1]) cube([2*width, 1, {d.depth+d.roof+2}]);
}}
if (view == "section") {{
    // Sample a solid finger close to the end, clear of the joint hardware.
    offset = {-(sum(wall_spans(d.length)[0]) / 2)};
    color("#447f88") render() intersection() {{ section_slab(); translate([0, offset, 0]) base(); }}
    color("#c4d1d1") render() intersection() {{ section_slab(); translate([0, offset, 0]) seated_cap(); }}
}} else if (view == "joint") {{
    base();
    translate([0, length, 0]) base();
    translate([0, length, 0]) seated_cap();
    translate([0, length/2, {d.boss_height}]) link();
}} else if (view == "parts") {{
    base();
    translate([-width-24, 6, 0]) cap();
    translate([0, -length/2, {d.boss_height+6}]) link();
}} else {{
    base();
    // Cut away the near half of the seated lid to expose the channel and riser.
    color("#c4d1d1") render() intersection() {{
        seated_cap();
        translate([-width, 0, -1]) cube([2*width, length, {d.depth+d.roof+2}]);
    }}
    translate([0, -length/2, {d.boss_height}]) link();
}}
""",
        encoding="utf-8",
    )
    scale = max(d.length / 300, d.width / 85, d.depth / 50)
    centre_z = d.depth / 3
    camera = [280 * scale, -125 * scale, centre_z + 315 * scale, 0, -3, centre_z]
    subprocess.run(
        [
            openscad,
            "-o",
            str(folder / "preview.png"),
            "--imgsize",
            "1100,520",
            "--camera",
            ",".join(str(value) for value in camera),
            "--projection",
            "o",
            "--colorscheme",
            "Tomorrow",
            str(scene),
        ],
        check=True,
    )
    centre_z = (d.depth + d.roof) / 2
    distance = max(d.width * 2.1, (d.depth + d.roof) * 3.1)
    subprocess.run(
        [
            openscad,
            "-o",
            str(folder / "section.png"),
            "-D",
            'view="section"',
            "--imgsize",
            "660,420",
            "--camera",
            f"0,{-distance},{centre_z},0,0,{centre_z}",
            "--projection",
            "o",
            "--colorscheme",
            "Tomorrow",
            str(scene),
        ],
        check=True,
    )
