from pathlib import Path

from oomp_populate_helper import build_oomp_id, write_extras

from webserver.config_app import TAXONOMY_FIELD_COUNT, taxonomy_key
from webserver.services.source_writer import load_manual_options
from webserver.services.taxonomy_builder import build_part_id, slugify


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


def trunking_part(**kwargs):
    width = kwargs.get("width", 3)
    height = kwargs.get("height", 20)
    depth = kwargs.get("depth", 27)
    kind = kwargs.pop("kind", "straight")
    part = dict(kwargs)
    part.update(width=width, height=height, depth=depth, oobb_type="trunking")
    part.setdefault("taxonomy_1", "oobb")
    part.setdefault("taxonomy_2", "part")
    part.setdefault("taxonomy_3", "wire_trunking")
    part["scad_companions"] = ["cap", "link"]
    part["trunking_kind"] = kind
    if kind == "straight":
        part.setdefault("taxonomy_4", f"{slugify(width)}_width")
        part.setdefault("taxonomy_5", f"{slugify(height)}_height")
        part.setdefault("taxonomy_6", f"{slugify(depth)}_mm_depth")
        part["scad_companions"].extend(["cap_one_fitting", "cap_two_fittings"])
    else:
        part.pop("height")
        part.pop("type_name", None)
        part["oobb_type"] = f"trunking_{kind}"
        part["taxonomy_4"] = kind
        part["taxonomy_5"] = f"{slugify(width)}_width"
        part["taxonomy_6"] = f"{slugify(depth)}_mm_depth"
        part["scad_shared_recipes"] = {"link": "get_trunking_link"}
    return part


def upright_part(**kwargs):
    kind = kwargs.pop("kind", "upright_run")
    kwargs.setdefault("taxonomy_3", "wire_trunking_upright")
    end = kind == "upright_end"
    part = trunking_part(kind="end_plate" if end else "straight", **kwargs)
    part["oobb_type"] = "trunking_upright_end" if end else "trunking_upright"
    part["trunking_kind"] = kind
    part["scad_companions"] = ["cap", "link"]
    part["scad_shared_recipes"] = {"link": "get_trunking_upright_link"}
    return part


def main(**kwargs):
    # Width and height (run length) are in OOBB units. Depth is in mm.
    sizes = []
    sizes.append({"width": 3, "height": 20, "depth": 27})
    sizes.append({"width": 3, "height": 5, "depth": 27})

    parts = []
    sizes = list(kwargs.get("sizes", sizes))
    options = load_manual_options(Path("working_manual.yaml"))
    for index, option in enumerate(options, start=1):
        if option.get("oobb_type", option.get("type_name")) == "trunking":
            sizes.append(option)
        else:
            parts.append(manual_part(option, index))

    fittings = {}
    for size in sizes:
        straight = trunking_part(**size)
        straight["fitting_ids"] = {}
        parts.append(straight)
        for kind in ("bend", "tee", "cross", "end_plate"):
            fitting = trunking_part(kind=kind, **size)
            part_id = build_part_id(fitting)
            straight["fitting_ids"][kind] = part_id
            if part_id in fittings and fittings[part_id] != fitting:
                raise ValueError(f"Use a distinct taxonomy variant for conflicting fitting definitions: {part_id}")
            fittings[part_id] = fitting
    for fitting in fittings.values():
        parts.append(fitting)
    ddict_upright_sizes = []
    ddict_upright_sizes.append({"width": 3, "height": 5, "depth": 27})
    for size in kwargs.get("upright_sizes", ddict_upright_sizes):
        parts.append(upright_part(kind="upright_run", **size))
        end = upright_part(kind="upright_end", **size)
        if end not in parts:
            parts.append(end)
    for part in parts:
        if part.get("oobb_type"):
            details = {"run_scad": True, "run_solidcraft": False}
            details.update({key: value for key, value in part.items() if key != "oobb_details"})
            details.update(part.get("oobb_details", {}))
            part["oobb_details"] = details

    import working_oomp_populate_extra_detail
    working_oomp_populate_extra_detail.main(extras=parts)
    write_extras(parts)


if __name__ == "__main__":
    main()
