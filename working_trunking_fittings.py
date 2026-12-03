"""Rounded horizontal fittings. Every port uses the straight section's joint pad."""

import math
import json
import os
import shutil
import subprocess
from pathlib import Path
from working_trunking_upright import upright_offsets

from working_trunking import PITCH, base_profiles, box, cap_profiles, dimensions, joint_pad, mounting_lifter

DIRECTIONS = ((0, -1), (1, 0), (0, 1), (-1, 0))


def cap_print_offset(**kwargs):
    kind = kwargs.get("trunking_kind", "straight")
    gap = kwargs.get("print_gap_mm", 6)
    angle = math.radians(kwargs.get("print_angle", 45))
    if not math.isfinite(gap) or gap <= 0:
        raise ValueError("Leave a positive print gap between the base and cap")
    if kind in ("upright_run", "upright_end"):
        return upright_offsets(**kwargs)[0]
    d = dimensions(**kwargs)
    if kind == "straight":
        distance = d.width + d.finger_flare + d.clip_clearance + d.skirt_wall + gap
        return [distance*math.cos(angle), distance*math.sin(angle), 0]
    corners, _ = fitting_plan(kind, d, **kwargs)
    ys = [y for _, y in corners]
    overhang = 0 if kind == "end_plate" else d.overlap
    return [0, max(ys)-min(ys) + overhang + d.cover_reach + gap, 0]


def joiner_print_offset(**kwargs):
    kind = kwargs.get("trunking_kind", "straight")
    gap = kwargs.get("print_gap_mm", 6)
    angle = math.radians(kwargs.get("print_angle", 45))
    if kind in ("upright_run", "upright_end"):
        return upright_offsets(**kwargs)[1]
    d = dimensions(**kwargs)
    if kind == "straight":
        projected_width = abs(math.cos(angle)) * d.link_width + abs(math.sin(angle)) * d.link_length
        distance = d.width / 2 + d.finger_flare + gap + projected_width / 2
        return [-distance * math.cos(angle), -distance * math.sin(angle), 0]
    corners, _ = fitting_plan(kind, d, **kwargs)
    return [min(x for x, y in corners) - gap - d.link_width / 2, 0, 0]


def fitting_plan(kind, d, **kwargs):
    arm = kwargs.get("fitting_arm_mm", 1.5 * PITCH)
    end_length = kwargs.get("end_plate_length_mm", PITCH)
    end_clearance = kwargs.get("end_joiner_clearance_mm", 0.5)
    h = d.width / 2
    r = d.corner_radius
    if kind == "end_plate":
        floor_gap = end_length - d.riser_wall - d.pad_length
        rim_setback = d.clip_clearance + d.skirt_wall + d.bead + d.wall
        entry_gap = end_length - rim_setback - d.link_length / 2
        if min(floor_gap, entry_gap) < end_clearance:
            raise ValueError("Leave a vertical insertion gap between the joiner and the closed end wall")
        return [(-h, 0), (h, 0), (h, end_length), (-h, end_length)], [(0, 0, 0, -1)]
    if min(arm, h) < r or r <= max(d.wall + d.bead, d.skirt_wall + d.clip_clearance):
        raise ValueError("The bend radius must fit the arm, channel width and snap profile")
    enabled = {"bend": (0, 1), "tee": (0, 1, 3), "cross": (0, 1, 2, 3)}[kind]
    square = [(-h, -h), (h, -h), (h, h), (-h, h)]
    boundary = []
    ports = []
    for i, (dx, dy) in enumerate(DIRECTIONS):
        a = square[i]
        b = square[(i + 1) % 4]
        boundary.append(a)
        if i in enabled:
            boundary.append((a[0] + dx * arm, a[1] + dy * arm))
            boundary.append((b[0] + dx * arm, b[1] + dy * arm))
            ports.append((dx * (h + arm), dy * (h + arm), dx, dy))
    # Discard straight-through vertices of the central square.
    corners = []
    for i, (x, y) in enumerate(boundary):
        ax, ay = boundary[i - 1]
        bx, by = boundary[(i + 1) % len(boundary)]
        if (x - ax) * (by - y) != (y - ay) * (bx - x):
            corners.append((x, y))
    return corners, ports


def rounded_stations(corners, ports, **kwargs):
    radius = kwargs.get("corner_radius_mm", 7)
    steps = kwargs.get("quarter_arc_segments", 16)
    # The mouths stay square to the straight run. Only the two wall ends move
    # along each port when the lid projects past the fitting.
    openings = {(x, y): (dx, dy) for x, y, dx, dy in ports}
    stations = []
    for i, (x, y) in enumerate(corners):
        ax, ay = corners[i - 1]
        bx, by = corners[(i + 1) % len(corners)]
        before = math.hypot(x - ax, y - ay)
        after = math.hypot(bx - x, by - y)
        ux, uy = (x - ax) / before, (y - ay) / before
        vx, vy = (bx - x) / after, (by - y) / after
        previous_port = openings.get(((ax + x) / 2, (ay + y) / 2))
        next_port = openings.get(((bx + x) / 2, (by + y) / 2))
        if previous_port or next_port:
            normal = (vy, -vx) if previous_port else (uy, -ux)
            stations.append([x, y, *normal, *(previous_port or next_port)])
            continue
        turn = ux * vy - uy * vx
        cx = x - radius * ux - radius * turn * uy
        cy = y - radius * uy + radius * turn * ux
        for step in range(steps + 1):
            angle = turn * math.pi / 2 * step / steps
            nx = uy * math.cos(angle) + ux * math.sin(angle)
            ny = uy * math.sin(angle) - ux * math.cos(angle)
            stations.append([cx + turn * radius * nx, cy + turn * radius * ny, nx, ny, 0, 0])
    return stations


def end_wall_rows(rows, d, setback):
    # Keep the full 15 mm floor behind the link. Above its seat the rear wall
    # moves inward at 45 degrees to make space for the wrap-around lid.
    stop = min(d.transition_z + d.bead + setback, d.depth - d.skirt - d.clip_axial_clearance)
    start = stop - setback
    result = []
    for (offset, z), (next_offset, next_z) in zip(rows, rows[1:]):
        result.append([offset, z, min(setback, max(0, stop-z))])
        for height in (start, stop):
            if z < height < next_z:
                fraction = (height-z) / (next_z-z)
                result.append([offset + fraction*(next_offset-offset), height, stop-height])
    offset, z = rows[-1]
    result.append([offset, z, min(setback, max(0, stop-z))])
    return result


def end_lid_stops(thing, d, straight_length, **kwargs):
    """Roof keys drop into open notches in the two side rims."""
    lid = kwargs.get("lid", False)
    length = kwargs.get("end_stop_length_mm", 3.0)
    depth = kwargs.get("end_stop_depth_mm", 1.8)
    clearance = kwargs.get("end_stop_clearance_mm", 0.2)
    station = kwargs.get("end_stop_from_mouth_mm", straight_length / 2)
    half_notch = length / 2 + clearance
    if min(length, depth, clearance) <= 0 or not half_notch < station < straight_length - half_notch:
        raise ValueError("The end lid keys and their notches must fit on the straight side rims")
    if depth + clearance >= d.bead_drop:
        raise ValueError("Leave the end plate's snap bead continuous below the key notches")
    x = d.width / 2 - d.bead - d.wall / 2
    for side in (-1, 1):
        if lid:
            box(thing, [d.wall, length, depth + 0.05], [side * x, station, d.roof + d.cover_rise - 0.05])
        else:
            size = [d.wall + 2 * (d.bead + clearance), 2 * half_notch, depth + clearance + 0.1]
            box(thing, size, [side * x, station, d.depth - depth - clearance], type="negative")


def open_cover_mouth(thing, port, reach, d, **kwargs):
    """Clear the roof and sides of the straight lid for the projecting 3 mm lip."""
    straight_depth = kwargs.get("straight_cap_depth_mm", PITCH / 2)
    if "skirt_height_mm" in kwargs:
        straight_depth = d.roof + kwargs["skirt_height_mm"]
    opening = d.width + 2 * (d.clip_clearance + d.cover_widen)
    skirt_end = d.roof + d.cover_clearance + straight_depth
    length = d.cover_reach + 0.2
    x, y, dx, dy = port
    station = reach + length / 2
    for width, z in ((opening, d.roof), (opening + 2 * d.skirt_wall + 1, skirt_end)):
        size = [length, width] if dx else [width, length]
        box(thing, [*size, d.roof + d.cover_rise + d.skirt + 1],
            [-(x + dx * station), y + dy * station, z], type="negative")


def cover_rows(profile, material, kind, d):
    """Enlarge the cover while keeping the latch tips at the original assembled datum."""
    if material == "positive":
        levels = [(x, z if z <= d.roof else z + d.cover_rise, d.cover_widen) for x, z in profile]
    else:
        inner = d.width / 2 + d.clip_clearance
        seat = d.roof + d.cover_rise
        early = d.lock_start - d.cover_widen * d.lock_slope
        late = d.lead_end + d.cover_widen * d.entry_slope
        if early <= 0 or late >= d.skirt:
            raise ValueError("The wider fitting skirts need room for the two snap ramps")
        levels = []
        if kind == "tee":
            # A narrow ledge seats on the base rim. The broad centre remains one roof thick.
            shelf = d.width / 2 - d.bead - d.wall - d.clip_clearance
            levels.extend([(shelf, d.roof, 0), (shelf, seat, 0)])
        levels.extend([(inner, seat, d.cover_widen), (inner, seat + early, d.cover_widen)])
        # Retain the original hook flanks and flat contact face between the two extensions.
        levels.extend((x, z + d.cover_rise, 0) for x, z in profile[1:5])
        levels.append((inner, seat + late, d.cover_widen))
        levels.extend((x, z + d.cover_rise, d.cover_widen) for x, z in profile[5:])
    if kind == "end_plate":
        # Widen both sides without pushing the rounded closed face beyond its 15 mm datum.
        return [[x - d.width / 2, z, 0, extra] for x, z, extra in levels]
    return [[x - d.width / 2 + extra, z] for x, z, extra in levels]


def build_fitting(thing, kind, **kwargs):
    import oobb

    lid = kwargs.get("lid", False)
    end_clearance = kwargs.get("end_joiner_clearance_mm", 0.5)
    d = dimensions(**dict(kwargs, trunking_kind=kind))
    corners, ports = fitting_plan(kind, d, **kwargs)
    radius = d.corner_radius
    if kind == "end_plate":
        setback = d.clip_clearance + d.skirt_wall
        corners = [(x, y-setback if y > 0 else y) for x, y in corners]
        # On narrow custom channels the square joiner's rear corners set the largest
        # usable fillet. Measure the free space to the two straight inner rim faces.
        rim_inset = d.wall + d.bead
        side_gap = d.width / 2 - rim_inset - d.link_width / 2
        rear_gap = max(0, corners[-1][1] - rim_inset - d.link_length / 2 - end_clearance)
        max_inner_radius = side_gap + rear_gap + math.sqrt(2 * side_gap * rear_gap)
        radius = min(radius, rim_inset + max_inner_radius)
        straight_length = corners[-1][1] - radius
        # The skirt is an outward offset. Compensate so its outside is also R7.
        if lid:
            radius -= setback
        if not 0 < radius <= min(d.width/2, corners[-1][1]):
            raise ValueError("The end radius must fit the closed end and its skirt")
    stations = rounded_stations(corners, ports, corner_radius_mm=radius)
    outside, inside = cap_profiles(d) if lid else base_profiles(d)
    reach = d.overlap if lid and kind != "end_plate" else 0
    if lid:
        # Turning a roof-down asymmetric lid over about Y restores the port layout.
        stations = [[-x, y, -nx, ny, -dx, dy] for x, y, nx, ny, dx, dy in reversed(stations)]
    # Every layer is a parallel contour of the R7 plan. Subtract the cavity
    # through the open mouths and past the rim, leaving the floor (or lid roof).
    source = (Path(__file__).parent / "source_file" / "trunking_loft.scad").read_text(encoding="utf-8")
    inside = inside + [[inside[-1][0], inside[-1][1] + 0.1]]
    mouth_reach = reach + d.cover_reach if lid else 0
    for material, profile, extension in (
        ("positive", outside, mouth_reach),
        ("negative", inside, mouth_reach + 0.1),
    ):
        rows = [[x - d.width / 2, z] for x, z in profile]
        if lid and d.cover_rise:
            rows = cover_rows(profile, material, kind, d)
            if kind == "tee" and radius <= max(abs(row[0]) for row in rows):
                raise ValueError("Allow room for the raised T roof around the inside corners")
        if kind == "end_plate" and not lid:
            rows = end_wall_rows(rows, d, setback)
        oobb.append_full(
            thing,
            type=material,
            shape="raw_scad",
            module="trunking_loft",
            source=source,
            module_kwargs=dict(stations=stations, profile=rows, reach=extension),
        )
    if lid and d.cover_rise:
        for port in ports:
            open_cover_mouth(thing, port, reach, d, **kwargs)
    if not lid or kind == "end_plate":
        # Finish the hollow shell before adding floor hardware or keys under the lid.
        shell = thing["components"]
        thing["components"] = []
        thing["components"].append({
            "type": "rotation", "typetype": "positive", "pos": [0, 0, 0],
            "rot": [0, 0, 0], "objects": shell,
        })
    if kind == "end_plate":
        end_lid_stops(thing, d, straight_length, **kwargs)
    if not lid:
        for port in ports:
            x, y, dx, dy = port
            joint_pad(thing, port, d)
            if kind != "end_plate":
                mounting_lifter(thing, x - dx * 1.5 * PITCH, y - dy * 1.5 * PITCH, d)


def get_trunking_bend(thing, **kwargs):
    build_fitting(thing, "bend", **kwargs)


def get_trunking_bend_cap(thing, **kwargs):
    build_fitting(thing, "bend", **dict(kwargs, lid=True))


def get_trunking_tee(thing, **kwargs):
    build_fitting(thing, "tee", **kwargs)


def get_trunking_tee_cap(thing, **kwargs):
    build_fitting(thing, "tee", **dict(kwargs, lid=True))


def get_trunking_cross(thing, **kwargs):
    build_fitting(thing, "cross", **kwargs)


def get_trunking_cross_cap(thing, **kwargs):
    build_fitting(thing, "cross", **dict(kwargs, lid=True))


def get_trunking_end_plate(thing, **kwargs):
    build_fitting(thing, "end_plate", **kwargs)


def get_trunking_end_plate_cap(thing, **kwargs):
    build_fitting(thing, "end_plate", **dict(kwargs, lid=True))


def fitting_preview(folder, **kwargs):
    d = dimensions(**kwargs)
    angle = kwargs.get("print_angle", 45)
    arm = kwargs.get("fitting_arm_mm", 1.5 * PITCH)
    openscad = kwargs["openscad"]
    kinds = ("bend", "tee", "cross", "end_plate")
    ports = [fitting_plan(kind, d, **kwargs)[1] for kind in kinds]
    spacing = d.width + 2 * (arm + d.overlap) + 14
    scene = Path(folder) / "fittings.scad"
    template = Path(__file__).parent / "source_file" / "trunking_fittings_view.scad"
    parameters = dict(
        width=d.width,
        run_length=d.length,
        depth=d.depth,
        roof=d.roof,
        cover_rises=[dimensions(**dict(kwargs, trunking_kind=kind)).cover_rise for kind in kinds],
        joiner_top=d.boss_height + d.link_thickness,
        print_angle=angle,
        spacing=spacing,
        fitting_ports=ports,
        fitting_folders=kwargs["fitting_folders"],
        straight_folder=kwargs["straight_folder"],
    )
    header = "".join(f"{key} = {json.dumps(value)};\n" for key, value in parameters.items())
    scene.write_text(header + template.read_text(encoding="utf-8"), encoding="utf-8")
    camera = f"{spacing*0.12},{-spacing*2.5},{spacing*4.6},0,0,{d.depth/3}"
    subprocess.run(
        [
            openscad,
            "-o",
            str(Path(folder) / "fittings.png"),
            "--imgsize",
            "1100,540",
            "--camera",
            camera,
            "--projection",
            "o",
            "--colorscheme",
            "Tomorrow",
            str(scene),
        ],
        check=True,
    )


def fitting_part_preview(folder, **kwargs):
    d = dimensions(**kwargs)
    kind = kwargs["trunking_kind"]
    openscad = kwargs["openscad"]
    corners, ports = fitting_plan(kind, d, **kwargs)
    span = max(max(x for x, y in corners)-min(x for x, y in corners),
               max(y for x, y in corners)-min(y for x, y in corners))
    separation = span + d.overlap*2 + 12
    scene = Path(folder) / "assembly.scad"
    scene.write_text(f"""// Select the assembled view to inspect the seated lid.
view = "parts"; // [parts, assembled]
color("#447f88") import("3dpr_base.stl", convexity=24);
if (view == "assembled") {{
    color("#c4d1d1") translate([0,0,{d.depth+d.roof+d.cover_rise}]) rotate([0,180,0]) import("3dpr_cap.stl", convexity=24);
}} else {{
    color("#c4d1d1") translate([{separation},0,0]) mirror([1,0,0]) import("3dpr_cap.stl", convexity=24);
}}
for (p = {json.dumps(ports)}) {{
    color("#d08b43") translate([p[0],p[1],{d.boss_height + d.link_thickness}])
        rotate([0,0,atan2(-p[2],p[3])]) rotate([0,180,0]) import("3dpr_link.stl");
}}
""", encoding="utf-8")
    cx = separation/2 + (max(x for x,y in corners)+min(x for x,y in corners))/2
    cy = (max(y for x,y in corners)+min(y for x,y in corners))/2
    camera = f"{cx+0.18*separation},{cy-1.7*separation},{separation*3.1},{cx},{cy},{d.depth/3}"
    subprocess.run([openscad, "-o", str(Path(folder)/"preview.png"), "--imgsize", "900,440",
                    "--camera", camera, "--projection", "o", "--colorscheme", "Tomorrow", str(scene)],
                   check=True)


def fitting_catalogues(parts, **kwargs):
    save_type = kwargs.get("save_type", "none")
    part_filter = kwargs.get("filter", "")
    if save_type != "all" or "3dpr" not in kwargs.get("modes", ["3dpr"]):
        return
    for part in parts:
        details = part.get("oobb_details", {})
        if details.get("trunking_kind") != "straight":
            continue
        straight_id = part["id"]
        ids = details["fitting_ids"]
        if part_filter and not any(part_filter in name for name in [straight_id, *ids.values()]):
            continue
        dirs = [Path("parts") / ids[kind] for kind in ("bend", "tee", "cross", "end_plate")]
        straight = Path("parts") / straight_id
        if not all((p/name).is_file() for p in [straight, *dirs] for name in ("3dpr_base.stl", "3dpr_cap.stl")):
            continue
        folder = Path("output") / straight_id
        folder.mkdir(parents=True, exist_ok=True)
        fitting_preview(folder, **dict(details,
            fitting_folders=[Path(os.path.relpath(p, folder)).as_posix() for p in dirs],
            straight_folder=Path(os.path.relpath(straight, folder)).as_posix(),
            openscad=shutil.which("openscad.com") or shutil.which("openscad")))
