"""OOBB hardware and print transforms for the upright trunking system."""

from types import SimpleNamespace

PITCH = 15.0


def joint_dimensions(**kwargs):
    """Centreline M3 nut pads shared by the runs, ends and junctions."""
    d = SimpleNamespace()
    d.floor = kwargs.get("floor_mm", 1.6)
    d.nut_depth = kwargs.get("nut_pocket_mm", 3.0)
    d.boss_height = kwargs.get("joint_boss_height_mm", d.nut_depth + 0.6)
    d.joint_inset = kwargs.get("joint_inset_mm", 5.0)
    d.link_width = kwargs.get("link_width_mm", 9.4)
    d.link_end_margin = kwargs.get("link_end_margin_mm", 4.9)
    d.link_wall = kwargs.get("link_wall_mm", 0.8)
    d.link_clearance = kwargs.get("link_clearance_mm", 0.25)
    d.link_length = 2 * (d.joint_inset + d.link_end_margin)
    inset = d.link_wall + d.link_clearance
    d.pad_width = d.link_width - 2 * inset
    d.pad_length = d.link_length / 2 - inset
    if not 0 < d.nut_depth < d.boss_height:
        raise ValueError("The nut pockets need a roof above the hex recess")
    if d.pad_width <= 6.0 or min(d.joint_inset, d.pad_length - d.joint_inset) <= 3.462:
        raise ValueError("Leave material around the M3 hex nut in each rectangular pad")
    return d


def fixing_centres(length, **kwargs):
    """The facing end fixings of any two sections are exactly three units apart."""
    spacing = kwargs.get("spacing_mm", 3 * PITCH)
    minimum_spacing = kwargs.get("minimum_spacing_mm", 10.4)
    if length <= spacing:
        return [0.0]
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
