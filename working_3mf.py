"""Publish one editable P1S plate per trunking design."""
import argparse
from pathlib import Path
import sys

import trimesh
from working_oomp_populate import get_active_parts, build_part_id, slugify, RUN_KINDS

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "components/print_profiles"))
from print_projects import publish_print_projects, slice_print_projects
from project_summary import SummaryPlate

NAMES = {"run": "Straight run", "base_down_run": "Base-down run", "end": "Rounded end", "bend": "90° bend", "tee": "Tee",
         "cross": "Four-way cross", "rise": "Upward 90° bend"}


def designs(**kwargs):
    selected = kwargs.get("filter", "")
    for record in get_active_parts(**kwargs):
        kind = record.get("trunking_kind", "").removeprefix("upright_")
        part_id = build_part_id(record)
        if kind in NAMES and selected in part_id:
            size = f"{record['width']*15:g} mm wide, {record['depth']:g} mm high"
            if record["trunking_kind"] in RUN_KINDS:
                size += f", {record['height']*15:g} mm long"
            if kind == "base_down_run":
                size += f", {record['slot_pitch_units']*15:g} mm pitch"
            yield record, part_id, f"{NAMES[kind]} ({size})"


def publish_plates(entries, **kwargs):
    selected = kwargs.get("filter", "")
    if not entries:
        raise ValueError("No matching trunking designs")
    plates = []
    plates_by_width = {}
    for record, part_id, title in entries:
        source = Path("parts") / part_id / "3dpr.stl"
        bodies = sorted(trimesh.load_mesh(ROOT / source).split(only_watertight=False, repair=False),
                        key=lambda body: body.bounds[0, 0])
        puzzle = record["puzzle_joint"]
        paired = record.get("paired_floor_sockets", False)
        integral = record.get("integral_end_roof", False)
        flat = record["trunking_kind"] == "base_down_run"
        expected = 3 + int(puzzle) + int(paired) - int(integral)
        if len(bodies) != expected or not all(body.is_volume for body in bodies):
            raise ValueError(f"Expected {expected} printable solids in {source}")
        screw_joiner, *keys, base = bodies[:-1] if not integral else bodies
        note = "Stand the base on its full-wall end." if record["trunking_kind"] == "upright_run" else "Print the base floor down."
        pieces = [("End cap" if integral else "Base", base)]
        if integral:
            note = "Print the one-piece end cap roof down with its overlap lip on the bed. Supports are disabled on this plate."
        else:
            pieces.append(("Snap lid", bodies[-1]))
            note += " Print the lid roof down."
        if record["trunking_kind"] == "upright_rise":
            note = "Print the upward bend and its lid on their sides as laid out, with supports enabled."
        if flat:
            note += " The slots are vertical. Supports are disabled on this plate."
        if paired:
            pieces.append(("Puzzle key 1", keys[0]))
            pieces.append(("Puzzle key 2", keys[1]))
            note += " Print both keys flat and install one on each side of the seam."
        elif puzzle:
            pieces.append(("Puzzle key", keys[0]))
            note += " Print the key flat."
        pieces.append(("M3 screw joiner", screw_joiner))
        plate = SummaryPlate(part_id=part_id, name=title, pieces=pieces,
                             source_stls=[source.as_posix()], keep_layout=True, filaments=[2] * len(pieces),
                             notes=note + " Print the screw joiner countersinks down.",
                             supports_enabled=False if integral or flat else None)
        plates.append(plate)
        plates_by_width.setdefault(record["width"], []).append(plate)
    collections = {f"{slugify(width)}_width": (f"OOBB wire trunking · {width * 15:g} mm wide", members)
                   for width, members in plates_by_width.items()}
    return publish_print_projects(plates=plates, repo_root=ROOT, title="OOBB slotted wire trunking",
                                  description="Slotted cable runs, snap-lid junctions and integral end caps with M3 screw joiners.",
                                  template=ROOT / "source_file/print_profiles/default.3mf",
                                  full_catalogue=not selected, collections=collections)


def main(**kwargs):
    selected = kwargs.get("filter", "")
    entries = list(designs(**kwargs))
    indexes = publish_plates(entries, **kwargs)
    if kwargs.get("slice_profiles", False):
        slice_print_projects(indexes)
    from working_trunking_render import render_parts, render_installation
    from working_trunking_docs import publish_docs
    render_parts(entries, **kwargs)
    if not selected:
        render_installation(entries, **kwargs)
    publish_docs(entries, full_catalogue=not selected)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="")
    parser.add_argument("--slice", action="store_true", dest="slice_profiles")
    main(**vars(parser.parse_args()))
