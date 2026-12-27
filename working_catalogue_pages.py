"""Reusable descriptions and documentation for config-driven trunking."""
import json
from pathlib import Path
import re

from working_zip_tie import layout
from working_zip_tie_cap import cap_layout

START = "<!-- oomp:readme:start -->"
END = "<!-- oomp:readme:end -->"
NOTICE = "AI-generated CAD images and instructions. Errors possible."


def generated(path, text):
    previous = path.read_text(encoding="utf-8") if path.exists() else ""
    block = f"{START}\n{text.strip()}\n{END}"
    if START in previous or END in previous:
        if previous.count(START) != 1 or previous.count(END) != 1 or previous.index(START) > previous.index(END):
            raise ValueError(f"Review README markers in {path}")
        block = previous.split(START)[0] + block + previous.split(END)[1]
    elif previous and "AI-generated images and instructions. Errors possible." not in previous:
        block = previous.rstrip()+"\n\n"+block
    path.write_text(block.rstrip()+"\n", encoding="utf-8")


def printed_table(folder,dest):
    pieces = json.loads((folder/"pieces.json").read_bytes())
    rows = ["| Printed piece | Name | Plate | Alpha | Files |","| --- | --- | ---: | --- | --- |"]
    for piece in pieces:
        path = f"{dest}/{piece['folder']}"
        name = piece["name"]
        alpha = piece["links"]["a"]
        thumb = f'[<img src="{path}/3dpr.png" alt="{name}" width="112">]({path}/)'
        rows.append(f"| {thumb} | [{name}]({path}/) | {piece['plate']} | [{alpha.split('/')[-1]}]({alpha}) | "
                    f"[STL]({path}/3dpr.stl) · [SCAD]({path}/3dpr.scad) |")
    return "\n".join(rows)


def assembly_links(folder,dest):
    pieces = json.loads((folder/"pieces.json").read_bytes())
    links = []
    for item in pieces:
        alpha = item["links"]["a"]
        links.append(f"[{item['name']}]({dest}/{item['folder']}/) [{alpha.split('/')[-1]}]({alpha})")
    return " · ".join(links)


def strip_text(record,dest):
    p = layout(**record)
    files = f"""[Dimensioned sheet (PDF)]({dest}/contact_sheet.pdf) · [PNG]({dest}/contact_sheet.png) · [Blender scene]({dest}/working.blend)

[![Generated CAD with illustrative leads and ties]({dest}/render.png)]({dest}/render.png)"""
    if p.fitting:
        summary = f"""Route cables from one incoming socket to {len(p.ports)} outgoing tongue{"s" if len(p.ports)>1 else ""}. Each arm mates with the 30 mm zip-tie strip. The board closes the underside passages.

{files}"""
        details = f"""The hub centre is {p.hub:g} mm from each seam. All arms are {p.w:g} mm wide and {p.depth:g} mm deep. Each arm has a {p.passage_width_mm:g} × {p.passage_height_mm:g} mm tie passage centred {p.first_passage_mm:g} mm from its seam. Use one central M3 board screw and {len(p.ports)+1} ties."""
        assembly = """1. Seat an M3 nut under the incoming strip's tongue. Lower the fitting onto it, keeping the socket underneath.
2. Fit a nut under each outgoing tongue and lower the next strip over it. Secure each connected seam with one M3 × 8 mm countersunk screw from above.
3. Secure the centre hole to the board. Feed one tie through each arm before routing the leads."""
    else:
        summary = f"""Hold wires against a board with {len(p.passages)} cable ties. The mounting surface closes the underside passages. Each strip adds **{p.l:g} mm** to a run. The {p.tongue_reach_mm:g} mm tongue fits under the next piece. The loose strip measures {p.w:g} × {p.l+p.tongue_reach_mm:g} × {p.depth:g} mm.

{files}"""
        details = f"""Measure along the centreline from the square socket end. The 3MF places the strip at {p.print_angle_deg:g}° from the P1S Y axis. Use the same rotation for the single STL. Keep brims off.

| Feature | Centres from socket end (mm) | Size |
| --- | --- | --- |
| Joint screw | {p.lock_center_mm:g} | M3 × {p.lock_length_mm:g} mm countersunk into the preceding tongue |
| Board mounts | {", ".join(f"{v:g}" for v in p.mounts)} | M3 countersunk, length to suit board |
| Tie passages | {", ".join(f"{v:g}" for v in p.passages)} | {p.passage_width_mm:g} mm wide × {p.passage_height_mm:g} mm high |

Both rows have {p.station_pitch_mm:g} mm pitch on each strip. Across a seam between identical strips the ties are {p.l+p.passages[0]-p.passages[-1]:g} mm apart and the board screws are {p.l+p.mounts[0]-p.mounts[-1]:g} mm apart."""
        assembly = f"""1. Print two copies of the [strip]({dest}/part_1/) to test the joint. Check that the socket drops over the tongue and resists a lengthwise pull.
2. Seat one M3 hex nut in the underside of the first tongue. Lower the next socket over it. Start one M3 × {p.lock_length_mm:g} mm countersunk screw from above while holding the nut in place.
3. Fasten each strip through its {len(p.mounts)} board mounts. Leave the first unpaired socket hole empty.
4. Feed the ties, lay the wires on top and close the ties."""
    details += f"""

### Recessed tie seat

The {p.side_recess:g} mm recesses on both sides guide a {p.tie_width_mm:g} × {p.tie_thickness_mm:g} mm band around {p.tie_bend_radius_mm:g} mm radii. When seated, the band sits {p.tie_side_clearance_mm:g} mm inside each side face. Keep the locking head above the wires. [Section drawing (PDF)]({dest}/tie_section.pdf)

[![Section through the recessed tie and bridge]({dest}/tie_section.png)]({dest}/tie_section.png)

### Printing a stack

[Stack of {p.stack_copies} (3MF)]({dest}/3dpr_layered.3mf) · [Editable wrapper]({dest}/3dpr_layered.scad) · [Rebuild script]({dest}/make_layered.bat) · [Geometry only (STL)]({dest}/3dpr_layered.stl)

Print flat with supports off. Use slot {p.stack_slots[0]} for teal PLA and slot {p.stack_slots[1]} for black PETG. The 3MF alternates whole {p.depth:g} mm parts to a total height of {p.stack_copies*p.depth:g} mm. Each upper puzzle tongue starts over a {p.depth-p.tongue_thickness_mm:g} mm gap, which can trigger a floating cantilever warning. Try two copies first. After cooling, separate the parts, check the tongues for sag and feed a {p.tie_width_mm:g} × {p.tie_thickness_mm:g} mm trial tie against a flat board.

For a one-off quantity, edit `copies` in `3dpr_layered.scad` and run `make_layered.bat` from this repository. To change the default, edit `stack_copies` in the source definition and rebuild."""
    return summary,details,assembly


def cap_text(record,dest):
    p = cap_layout(**record)
    b = p.base
    style = ("straight-wall" if p.top==p.foot else "stepped")
    base = f"[matching base]({dest}/../{p.base_id}/)"
    if p.base_count>1:
        base = f"{b.l:g} mm route made of {p.base_count} joined [{p.strip_length:g} mm strips]({dest}/../{p.base_id}/)"
    if b.fitting:
        summary = f"Fit this sleeve over the {base} and the ends of {len(p.ports)} adjoining {style} caps. It adds {p.installed_height-p.depth:g} mm above their roofs. The teal cover is shown installed on black runs."
        details = f"""Print **roof down** with supports off. Each arm reaches {p.overlap_mm:g} mm past the seam and has a {p.lip_clearance_mm:g} mm clearance over the mating cap. Each of the {2*len(p.ports)} spring fingers has two {p.relief_mm:g} mm relief slots and a {p.clip_engagement_mm:g} mm catch.

Leave all the junction tie passages available for ties. Retention comes from the windows in the adjoining {2*p.top:g} mm wide covers. Use the same profile on every arm."""
        assembly = """1. Secure the junction and strips to the board. Tie the wires and trim the tails.
2. Install the straight covers first, with the end windows clear.
3. Centre the sleeve over the junction and press each pair of fingers into the windows. Check that every arm is seated."""
    else:
        summary = f"Cover the {base} with a {style} profile. The roof sits {p.depth:g} mm above the board, leaving {p.depth-b.depth-p.roof_mm:g} mm above the base for wires and tie heads."
        profile = (f"The walls step out at {p.step:g} mm above the board to a {2*p.top:g} mm roof."
                   if p.top>p.foot else f"The straight walls measure {2*p.foot:g} mm across the outside.")
        if p.return_points:
            profile += (f" Each lower lip reaches {p.foot_engagement_mm:g} mm under the rounded side of the strip"
                        f" with {p.foot_clearance_mm:g} mm radial clearance. Press along both sides after aligning the hooks.")
        skipped = ", ".join(str(n) for n in p.skip_passages)
        offsets = ", ".join(f"{y:g}" for y in p.hooks)
        free = ", ".join(f"{y:g}" for y in b.passages if y not in p.hooks)
        details = f"""Print **on end** in the supplied orientation. {profile} The opposed hooks engage the rounded recesses in the unused tie passages. The side windows {p.window_offset_mm:g} mm from each outer seam receive the junction clips.

| From the socket end | Passage centres (mm) |
| --- | --- |
| Leave empty for the cap | {offsets} |
| Available for ties | {free} |"""
        if p.split_mm:
            details += f"\n\nBoth sections print together on one plate. The inlet section ends at the {p.split_mm:g} mm seam. The outlet section covers the remaining {b.l-p.split_mm:g} mm. Keep the windowed ends facing out."
        if record.get("material_interval_mm"):
            details += f"""

### Alternating PLA and PETG

[Download working_pla_petg.3mf]({dest}/working_pla_petg.3mf) for a single {b.l:g} mm upright cap. Use teal PLA in slot 2 and black PETG in slot 4. The material changes every {p.material_interval_mm:g} mm, with no gaps between bands. Keep the registered volumes together. PLA and PETG can separate at the interfaces. The [single-material project]({dest}/working.3mf) uses the same geometry."""
        assembly = f"""1. Count passages from the socket end starting at 1. **Skip {skipped}**. Fasten the cables at the other positions.
2. Align the hooks with the empty passages. Press both sides down evenly until the feet reach the board.
3. Fit any {style} junction sleeves last. Test a short assembly before printing a batch."""
    return summary,details,assembly


def build_notes(folder,record,title):
    identity = folder.name
    strip = record["trunking_kind"] == "zip_tie"
    module = "working_zip_tie" if strip else "working_trunking_upright"
    checks = record.get("fit_status","Check physical fit.")
    evidence = record.get("design_source","Project definition").rstrip(".")
    notes = "\n".join(f"- {item}" for item in record.get("assumptions",[]))
    if record["trunking_kind"]=="zip_tie_cap":
        module = "working_zip_tie_cap"
        p = cap_layout(**record)
        reference = f"[base definition](../../config/part_details/{p.base_id}/working.yaml)"
        match = f"The taxonomy prefix identifies the {reference}. The appended fields describe the cover."
        if p.base_count>1:
            match = f"Repeat the {reference} {p.base_count} times. The height token covers the complete run."
        notes += f"""{match} The [profile](../../source_file/trunking_zip_tie_cap.scad) uses board coordinates before rotating the print.

Check the matching window and tongue dimensions together. The window is {p.window_width_mm:g} × {p.window_height_mm:g} mm and starts {p.window_bottom_mm:g} mm above the board. Keep the same dimensions on runs and junctions. The [fit tests](../../tests/test_zip_tie_cap.py) use production meshes."""
    elif strip:
        p = layout(**record)
        notes += f"""

## Interface and stacked printing

Use the seam plane as the datum, Z = 0 at the board. The male key projects {p.tongue_reach_mm:g} mm and is {p.tongue_thickness_mm:g} mm thick. Its {p.neck_width_mm:g} mm neck widens to {p.head_width_mm:g} mm. The female pocket adds {p.socket_gap_mm:g} mm per side and {p.vertical_gap_mm:g} mm above. Locate the common screw axis {p.lock_center_mm:g} mm beyond the seam on the centreline. The shoulders take longitudinal load. The screw holds the layers together.

The corner turns right from the incoming socket. The tee branches left and right. The plus adds a straight exit. Every outlet accepts the same socket.

Stack source — {p.stack_source} Register one body per copy with no added supports. Use `overhang=True` for the OOBB nut pocket on each tongue. The nut pocket has two bridge steps. The {p.depth-p.tongue_thickness_mm:g} mm gap between tongues stays open. See [the layered publisher](../../action_make_layered.py).

The screw length includes the head. With a flush head, the tip is {p.depth-p.lock_length_mm:g} mm above the board. The nominal {p.nut_thickness_mm:g} mm nut seats at Z = {p.nut_seat_mm:g} mm. Check the actual head depth, nut retention, bridge sag and tie feed on two physical prints. The [review sheet](contact_sheet.pdf) uses the production mesh."""
    else:
        notes += "\nCheck the M6 mounting clearance, M3 seam adapter and both floor keys against parts of the same width. Test the printed fit before a long run."
    return f"""# {title} build notes

[Overview](README.md) · [Editable definition](../../config/part_details/{identity}/working.yaml) · [Materialised metadata](working.yaml) · [Piece manifest](pieces.json)

## Sources and assumptions

{evidence}. The [CAD recipe](../../{module}.py) uses `{record['oobb_type']}`. Width and length use the 15 mm OOBB grid. Depth is in millimetres.

{checks}

{notes}

## Rebuild

From the repository root run `python action_make_all.py`. For a targeted rebuild use `python -c "import action_make_all as build; build.main(filter='{identity}')"`. Rebuild the entire catalogue after a targeted change to update combined plates. See the [project guide](../../README_AI.md) for prerequisites and tests.
"""


def check_links(page):
    text = page.read_text(encoding="utf-8")
    if START in text:
        text = text.split(START)[1].split(END)[0]
    for link in re.findall(r'(?:\]\(|src=")([^)"\s]+)',text):
        if link.startswith(("http:", "https:", "#")):
            continue
        target = page.parent / link.split("#")[0]
        if not target.exists() or (target.is_file() and not target.stat().st_size):
            raise FileNotFoundError(f"{page} links to missing {link}")
