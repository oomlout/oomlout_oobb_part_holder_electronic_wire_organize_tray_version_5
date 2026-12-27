"""Publish one editable P1S plate per trunking design."""
import argparse
from pathlib import Path
import sys

import numpy as np
import trimesh
from working_oomp_populate import get_active_parts, build_part_id, slugify, RUN_KINDS

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "components/print_profiles"))
from print_projects import publish_print_projects, slice_print_projects
from project_summary import SummaryPlate

NAMES = {"zip_tie_cap":"Zip-tie cap", "run": "Straight run", "base_down_run": "Base-down run", "end": "Rounded end", "bend": "90° bend", "tee": "Tee",
         "cross": "Four-way cross", "rise": "Upward 90° bend", "zip_tie": "Zip-tie strip"}


def designs(**kwargs):
    selected = kwargs.get("filter", "")
    for record in get_active_parts(**kwargs):
        kind = record.get("trunking_kind", "").removeprefix("upright_")
        part_id = build_part_id(record)
        if kind in NAMES and selected in part_id:
            size = f"{record['width']*15:g} mm wide, {record['depth']:g} mm high"
            if kind == "zip_tie_cap":
                from working_zip_tie_cap import cap_layout
                p = cap_layout(**record)
                label = record["printed_pieces"][0]["name"].removesuffix(" - inlet")
                size = f"{2*p.top:g} mm profile, {p.installed_height:g} mm high"
                if not p.base.fitting:
                    size += f", {p.base.l:g} mm run"
                yield record, part_id, f"{label} ({size})"
                continue
            if kind == "zip_tie":
                name = record["printed_pieces"][0]["name"]
                if record["zip_shape"] == "straight":
                    size += f", {record['height']*record['pitch_mm']:g} mm installed"
                yield record, part_id, f"{name} ({size})"
                continue
            if record["trunking_kind"] in RUN_KINDS:
                size += f", {record['height']*15:g} mm long"
            if kind == "base_down_run":
                size += f", {record['slot_pitch_units']*15:g} mm pitch"
            yield record, part_id, f"{NAMES[kind]} ({size})"


def plate_pieces(source, inventory):
    """Use the configured roles, matching the independently published meshes in the layout."""
    bodies = list(trimesh.load_mesh(ROOT / source).split(only_watertight=False, repair=False))
    if len(bodies) != len(inventory) or not all(body.is_volume for body in bodies):
        raise ValueError(f"Print inventory does not match {source}")
    pieces = []
    for item in inventory:
        reference = trimesh.load_mesh(ROOT / source.parent / (item["source"] + ".stl"))
        matches = [body for body in bodies if np.allclose(body.extents, reference.extents, atol=.001)
                   and np.isclose(body.volume,reference.volume,rtol=.0001)]
        if not matches:
            raise ValueError(f"{item['role']} missing from {source}")
        body = matches[0]
        bodies.remove(body)
        pieces.append((item["name"],body))
    return pieces


def publish_plates(entries, **kwargs):
    selected = kwargs.get("filter", "")
    if not entries:
        raise ValueError("No matching trunking designs")
    plates = []
    plates_by_width = {}
    for record, part_id, title in entries:
        source = Path("parts") / part_id / "3dpr.stl"
        pieces = plate_pieces(source,record["printed_pieces"])
        if record["trunking_kind"] == "zip_tie_cap":
            note = ("Print on end. Keep the hooks clear." if record["zip_shape"]=="straight"
                    else "Print roof down. Keep the spring fingers free.")
            plate = SummaryPlate(part_id=part_id, name=title, pieces=pieces,
                                 source_stls=[source.as_posix()], keep_layout=True, filaments=[2]*len(pieces),
                                 notes=note, supports_enabled=False)
            plates.append(plate)
            plates_by_width.setdefault(record["width"], []).append(plate)
            continue
        if record["trunking_kind"] == "zip_tie":
            angle = record["print_angle_deg"]
            if angle:
                pieces[0][1].apply_transform(trimesh.transformations.rotation_matrix(np.deg2rad(angle),[0,0,1]))
            note = "Print flat without a brim. Check the rounded tie recesses, bridges and socket."
            if angle:
                note += f" The plate includes the {angle:g}° rotation."
            plate = SummaryPlate(part_id=part_id, name=title, pieces=pieces,
                                 source_stls=[source.as_posix()], keep_layout=True, filaments=[2],
                                 notes=note, bed_margin_mm=record["bed_margin_mm"],
                                 supports_enabled=False)
            plates.append(plate)
            plates_by_width.setdefault(record["width"], []).append(plate)
            continue
        puzzle = record["puzzle_joint"]
        paired = record.get("paired_floor_sockets", False)
        integral = record.get("integral_end_roof", False)
        flat = record["trunking_kind"] == "base_down_run"
        note = "Stand the base on its full-wall end." if record["trunking_kind"] == "upright_run" else "Print the base floor down."
        if integral:
            note = "Print the one-piece end cap roof down with its overlap lip on the bed. Supports are disabled on this plate."
        else:
            note += " Print the lid roof down."
        if record["trunking_kind"] == "upright_rise":
            note = "Print the upward bend and its lid on their sides as laid out, with supports enabled."
        if flat:
            note += " The slots are vertical. Supports are disabled on this plate."
        if paired:
            note += " Print both keys flat and install one on each side of the seam."
        elif puzzle:
            note += " Print the key flat."
        plate = SummaryPlate(part_id=part_id, name=title, pieces=pieces,
                             source_stls=[source.as_posix()], keep_layout=True, filaments=[2] * len(pieces),
                             notes=note + " Print the screw joiner countersinks down.",
                             supports_enabled=False if integral or flat else None)
        plates.append(plate)
        plates_by_width.setdefault(record["width"], []).append(plate)
    collections = {f"{slugify(width)}_width": (f"OOBB wire trunking · {width * 15:g} mm wide", members)
                   for width, members in plates_by_width.items()}
    return publish_print_projects(plates=plates, repo_root=ROOT, title="OOBB wire trunking",
                                  description="Open zip-tie strips and slotted cable runs with snap lids and fittings.",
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
    import working_printed_pieces
    from working_zip_tie_sheet import publish_strip, family_sheets
    from action_make_layered import publish as publish_stack
    working_printed_pieces.main(**kwargs)
    channels = []
    caps = []
    for entry in entries:
        if entry[0]["trunking_kind"] == "zip_tie_cap":
            caps.append(entry)
            if entry[0].get("material_interval_mm"):
                from working_zip_tie_bands import publish as publish_bands
                publish_bands(ROOT/"parts"/entry[1],entry[0],**kwargs)
        elif entry[0]["trunking_kind"] == "zip_tie":
            publish_stack(ROOT/"parts"/entry[1],entry[0],**kwargs)
            publish_strip(*entry, **kwargs)
        else:
            channels.append(entry)
    if caps:
        from working_zip_tie_cap_render import render_caps
        render_caps(caps, **kwargs)
    if channels:
        render_parts(channels, **kwargs)
    if not selected:
        from working_zip_tie_route import render_zip_route
        render_zip_route(caps, **kwargs)
        render_installation(channels, **kwargs)
        family_sheets(entries)
    publish_docs(entries, full_catalogue=not selected)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="")
    parser.add_argument("--slice", action="store_true", dest="slice_profiles")
    main(**vars(parser.parse_args()))
