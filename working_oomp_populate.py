"""Populate from project_base definitions. Preserve published plate order."""
from pathlib import Path

import working_cad
from oomp_populate_helper import build_oomp_id, write_extras
from part_details import build_part_id, load_definitions, slugify

ROOT = Path(__file__).resolve().parent
RUN_KINDS = ("upright_run", "base_down_run")


def get_active_parts(**kwargs):
    root = Path(kwargs.get("root", ROOT))
    ddict_parts = load_definitions(root)
    ddict_parts.sort(key=lambda record: record.get("catalogue_order", 1000000))
    for part in ddict_parts:
        overrides = part.get("oobb_details", {})
        if not isinstance(overrides, dict):
            raise ValueError(f"{build_part_id(part)} needs an oobb_details mapping")
        if "oobb_type" in part or "oobb_type" in overrides:
            fields = {key: value for key, value in part.items() if key != "oobb_details"}
            details = {"run_scad": True, "run_solidcraft": False, **fields, **overrides}
            working_cad.validate(details)
            part["oobb_details"] = details
        if part.get("trunking_kind") == "base_down_run":
            if part["height"] % part["slot_pitch_units"] or part["height"] <= 0:
                raise ValueError("Base-down runs need complete repeats of one finger and one slot")
        if part.get("trunking_kind") and not part.get("printed_pieces"):
            raise ValueError(f"{build_part_id(part)} needs a print inventory")
    return ddict_parts


def active_ids(**kwargs):
    return {build_part_id(part) for part in get_active_parts(**kwargs)}


def main(**kwargs):
    import working_oomp_populate_extra_detail
    kwargs.setdefault("root", Path.cwd())
    parts = get_active_parts(**kwargs)
    working_oomp_populate_extra_detail.main(extras=parts)
    write_extras(parts)


if __name__ == "__main__":
    main()
