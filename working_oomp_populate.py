from pathlib import Path

from oomp_populate_helper import build_oomp_id, write_extras

from webserver.config_app import TAXONOMY_FIELD_COUNT, taxonomy_key
from webserver.services.source_writer import load_manual_options
from webserver.services.taxonomy_builder import build_part_id, slugify
from working_trunking import PITCH

RUN_KINDS = ("upright_run", "base_down_run")


def manual_part(option, index):
    part = dict(option)
    keys = [taxonomy_key(level) for level in range(1, TAXONOMY_FIELD_COUNT + 1)]
    # Taxonomy segments become folder names in write_extras.
    for key in keys:
        if part.get(key):
            part[key] = slugify(part[key])

    if not any(part.get(key) for key in keys):
        if part.get("type_name") == "hole_cover":
            segments = ["oobb", "part", "hole_cover"]
            for field in ("diameter", "depth", "hole_top_diameter"):
                if part.get(field) is not None:
                    segments.append(f"{slugify(part[field])}_mm_{field}")
        else:
            segments = ["manual", f"entry_{index}"]
        part.update(zip(keys, segments))

    if part.get("type_name") == "hole_cover":
        part.setdefault("oobb_type", "hole_cover")
    return part


def upright_part(**kwargs):
    kind = kwargs.pop("kind", "run")
    width = kwargs.get("width", 3)
    height = kwargs.get("height", 5)
    depth = kwargs.get("depth", 27)
    part = dict(kwargs, width=width, depth=depth)
    part.setdefault("taxonomy_1", "oobb")
    part.setdefault("taxonomy_2", "part")
    part.setdefault("taxonomy_3", "wire_trunking_upright")
    if kind == "run":
        part["height"] = height
        part.setdefault("taxonomy_4", f"{slugify(width)}_width")
        part.setdefault("taxonomy_5", f"{slugify(height)}_height")
    else:
        part.pop("height", None)
        part.update(taxonomy_4="end_plate" if kind == "end" else kind, taxonomy_5=f"{slugify(width)}_width")
    part["taxonomy_6"] = f"{slugify(depth)}_mm_depth"
    part["oobb_type"] = {"run": "trunking_upright", "end": "trunking_upright_end",
                         "rise": "trunking_upright_rise"}.get(kind, "trunking_upright_junction")
    part["trunking_kind"] = f"upright_{kind}"
    if kind in ("run", "bend", "tee", "cross"):
        part.setdefault("mounting_hole_size", "m6")
    if kind == "run":
        part.setdefault("solid_span_mm", 60.0)
        part.setdefault("slot_angle_deg", 45.0)
        part.setdefault("sill_extra_lines", 2)
        part.setdefault("sill_line_width_mm", 0.41)
        part.setdefault("sill_overlap_mm", 5.0)
    if kind in ("tee", "cross"):
        part.setdefault("skirt_relief_width_mm", 1.2)
        part.setdefault("skirt_relief_inset_mm", 12.0)
    if kind == "rise":
        part.setdefault("rise_arm_mm", 15.0)
        part.setdefault("print_gap_mm", 18.0)  # Leave room for tree supports beside both bodies.
    if kind == "end":
        part.setdefault("integral_end_roof", True)
        part.setdefault("end_nut_depth_mm", 2.45)
        part.setdefault("driver_access_diameter_mm", 7.8)
    if width in (1, 1.5, 3):
        part.setdefault("paired_floor_sockets", True)
        part.setdefault("cap_interlock_depth_mm", 5.0)
        part.setdefault("cap_catch_edge_inset_mm", 0.0)  # Flat ridge face flush with the open skirt edge.
        part.setdefault("wall_mm", 0.82)
        part.setdefault("skirt_wall_mm", 0.82)
        part.setdefault("straight_cap_depth_mm", 7.5 if width == 1 else 10.5)
        part.setdefault("finger_flare_mm", 0.0)
        # The free crest projects this far beyond both the neck and the lid throat.
        part.setdefault("rim_barb_mm", 3.0)
        part.setdefault("wall_inset_mm", 3.0)
        part.setdefault("joint_boss_height_mm", 5.0)
        # Retain the shared screw cap; the taller nut boss raises its seating plane.
        part.setdefault("link_skirt_depth_mm", 1.75)
        if width in (1, 1.5):
            part.setdefault("compact_floor_keys", True)
            # Keep each pair either side of the M3 pad. Gain length along the
            # seam axis where the 15 mm family has little room to grow sideways.
            part.setdefault("key_head_width_mm", 2.35 if width == 1 else 5.0)
            part.setdefault("key_neck_width_mm", 1.65 if width == 1 else 3.0)
            part.setdefault("key_neck_reach_mm", 2.0)
            part.setdefault("key_lobe_length_mm", 3.8 if width == 1 else 2.2)
            part.setdefault("key_thickness_mm", 2.4)
            part.setdefault("key_clearance_mm", 0.18)
            part.setdefault("key_detent_mm", 0.26)
    part.setdefault("puzzle_joint", width != 1 or part.get("paired_floor_sockets", False))
    part["scad_companions"] = [] if part.get("integral_end_roof") else ["cap"]
    part["scad_companions"].append("screw_joiner")
    part["scad_shared_recipes"] = {"screw_joiner": "get_trunking_screw_joiner"}
    if part["puzzle_joint"]:
        part["scad_companions"].insert(-1, "link")
        part["scad_shared_recipes"]["link"] = "get_trunking_upright_link"
    return part


def base_down_part(**kwargs):
    pitch = kwargs.get("slot_pitch_units", 3)
    height = kwargs.get("height", 6)
    line_width = kwargs.get("sill_line_width_mm", 0.41)
    wall_lines = kwargs.get("wall_lines", 3)
    gap = kwargs.get("gap_mm", PITCH)
    if not 0 < gap < pitch*PITCH or height <= 0 or height % pitch:
        raise ValueError("Base-down runs need complete repeats of one finger and one slot")
    kwargs.setdefault("wall_mm", wall_lines*line_width)
    kwargs.setdefault("socket_wall_mm", 0.82)  # Keep the compact sockets on the fitting centres.
    kwargs.update(height=height, slot_pitch_units=pitch, slot_angle_deg=0,
                  solid_span_mm=pitch*PITCH-gap, taxonomy_3="wire_trunking_base_down",
                  taxonomy_7=f"{slugify(pitch)}_pitch")
    part = upright_part(kind="run", **kwargs)
    part.update(trunking_kind="base_down_run", oobb_type="trunking_base_down")
    return part


def get_active_parts(**kwargs):
    ddict_upright_sizes = []
    ddict_upright_sizes.append({"width": 3, "height": 5, "depth": 27})
    ddict_upright_sizes.append({"width": 3, "height": 10, "depth": 27})
    ddict_upright_sizes.append({"width": 3, "height": 15, "depth": 27})
    ddict_upright_sizes.append({"width": 1, "height": 5, "depth": 21})
    ddict_upright_sizes.append({"width": 1, "height": 10, "depth": 21})
    ddict_upright_sizes.append({"width": 1, "height": 15, "depth": 21})
    ddict_upright_sizes.append({"width": 1, "height": 5, "depth": 27})
    ddict_upright_sizes.append({"width": 1, "height": 10, "depth": 27})
    ddict_upright_sizes.append({"width": 1, "height": 15, "depth": 27})
    ddict_upright_sizes.append({"width": 1.5, "height": 5, "depth": 27})
    ddict_upright_sizes.append({"width": 1.5, "height": 10, "depth": 27})
    ddict_upright_sizes.append({"width": 1.5, "height": 15, "depth": 27})
    sizes = list(kwargs.get("upright_sizes", ddict_upright_sizes))
    ddict_repeats = []
    ddict_repeats.append({"slot_pitch_units": 3, "lengths": (6, 12, 15)})
    ddict_repeats.append({"slot_pitch_units": 2, "lengths": (6, 12, 16)})
    repeats = kwargs.get("base_down_repeats", ddict_repeats)
    ddict_parts = []
    for index, option in enumerate(load_manual_options(Path("working_manual.yaml")), start=1):
        if option.get("oobb_type", option.get("type_name")) in ("trunking", "trunking_upright"):
            sizes.append(option)
        else:
            ddict_parts.append(manual_part(option, index))
    declared = {}
    for kind in ("run", "end", "bend", "tee", "cross", "rise"):
        for size in sizes:
            part = upright_part(kind=kind, **size)
            part_id = build_part_id(part)
            if part_id in declared:
                if part != declared[part_id]:
                    raise ValueError(f"Conflicting dimensions for {part_id}")
                continue
            declared[part_id] = part
            ddict_parts.append(part)
    families = dict.fromkeys((p["width"], p["depth"]) for p in declared.values())
    for repeat in repeats:
        for width, depth in families:
            for height in repeat["lengths"]:
                ddict_parts.append(base_down_part(width=width, depth=depth, height=height,
                                                  slot_pitch_units=repeat["slot_pitch_units"]))
    for part in ddict_parts:
        if part.get("oobb_type"):
            details = {"run_scad": True, "run_solidcraft": False}
            details.update({key: value for key, value in part.items() if key != "oobb_details"})
            details.update(part.get("oobb_details", {}))
            part["oobb_details"] = details

    return ddict_parts


def active_straight_ids(**kwargs):
    return {build_part_id(part) for part in get_active_parts(**kwargs)
            if part.get("trunking_kind") in RUN_KINDS}


def main(**kwargs):
    parts = get_active_parts(**kwargs)
    import working_oomp_populate_extra_detail
    working_oomp_populate_extra_detail.main(extras=parts)
    write_extras(parts)


if __name__ == "__main__":
    main()
