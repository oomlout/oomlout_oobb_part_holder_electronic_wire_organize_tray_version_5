"""Write the OOBB catalogue pages and printable navigation leaves."""
import os
from pathlib import Path
import shutil

from print_project_readmes import render_part_print_summary

ROOT = Path(__file__).resolve().parent
NAV = ROOT / "navigation_oobb/oobb/part/wire_trunking_upright"

DESCRIPTIONS = {
    "run": "A straight channel with a flush-width, full-length snap lid. Each 75 mm repeat has 60 mm of solid rim and a 15 mm cable entry. Interior slots lean at 45° and the final slot is vertical.",
    "end": "A 15 mm end plate with a rounded back and a wraparound snap lid. The two open-front stops locate the lid with 0.5 mm clearance.",
    "bend": "A two-port fitting that turns a cable route through 90°.",
    "tee": "A three-port fitting that branches a cable route to either side.",
    "cross": "A four-port fitting that connects runs on two perpendicular axes.",
}

NAV_LABELS = {
    "trunking": "Straight trunking",
    "end_plate": "End plate",
    "bend": "90° bend",
    "tee": "Tee",
    "cross": "Four-way cross",
}


def navigation_label(path):
    amount, _, dimension = path.name.partition("_")
    if dimension in ("width", "length"):
        axis = "wide" if dimension == "width" else "long"
        unit = "unit" if amount == "1" else "units"
        return f"{amount} {unit} {axis} ({int(amount) * 15} mm)"
    return NAV_LABELS.get(path.name, path.name.replace("_", " "))


def relative(path, page):
    return Path(os.path.relpath(path, page)).as_posix()


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip()+"\n", encoding="utf-8")


def publish_docs(entries, full_catalogue=True):
    children = {}
    leaves = {}
    for record, part_id, title in entries:
        kind = record["trunking_kind"].removeprefix("upright_")
        folder = ROOT / "parts" / part_id
        leaf = NAV / f"{record['width']}_width" / {"run":"trunking", "end":"end_plate"}.get(kind, kind)
        if kind == "run":
            leaf /= f"{record['height']}_length"
        leaf /= f"{record['depth']}_mm_depth"
        leaves[leaf] = (part_id, title)
        leaf.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(folder / "3dpr.stl", leaf / "3dpr.stl")
        write(leaf / "oomp_id.txt", part_id)
        cursor = leaf
        while cursor != NAV:
            children.setdefault(cursor.parent, set()).add(cursor)
            cursor = cursor.parent
        recipe = (ROOT / "parts_source" / part_id / "working.yaml").read_text(encoding="utf-8").strip()
        summary = DESCRIPTIONS[kind]
        if kind == "run":
            instruction = "Stand the base on its full-wall end. Print the 10.5 mm lid roof down."
        else:
            instruction = "Print the base floor down and the lid roof down. Each port hood overlaps the adjoining straight lid by 3 mm."
        assembly = "Butt the floors together and press a loose puzzle key into each side of the seam."
        if kind == "end":
            assembly += " Align the two lid tabs with the open notches at the mouth."
        for page in (folder, leaf):
            dest = relative(folder, page)
            key_link = f", one [puzzle key]({dest}/3dpr_link.stl)" if record["puzzle_joint"] else ""
            if record.get("paired_floor_sockets"):
                key_link = f", two [puzzle keys]({dest}/3dpr_link.stl)"
            content = f"""# {title}

AI-generated images and instructions. Errors possible.

## Summary

{summary}

![Production geometry, angled and top views]({dest}/studio.png)

## Details

Full OOMP ID `{part_id}`. [Canonical folder]({dest}/) · [Browse trunking]({relative(NAV,page)}/)

{instruction} The mounting footprint is {record['width']*15:g} mm wide at each port and the open rim is {record['depth']:g} mm high.

<details>
<summary>Populated part definition</summary>

```yaml
{recipe}
```

[Full materialized metadata]({dest}/working.yaml)
</details>

## Parts

One [base]({dest}/3dpr_base.stl), one [lid]({dest}/3dpr_cap.stl){key_link} and one [M3 screw joiner]({dest}/3dpr_screw_joiner.stl). [Combined print STL](3dpr.stl) · [Editable OpenSCAD model]({dest}/3dpr.scad)

{render_part_print_summary(folder, page, ROOT)}

## Assembly

{assembly} To secure a seam with screws, insert an M3 nut from below into each facing centreline pad before mounting. Seat the screw joiner over the pads, skirt down, and tighten two M3 countersunk screws from above. Lay in the wires and press the lid onto the retaining faces.
"""
            write(page / "README.md", content)
    if full_catalogue:
        for parent, folders in children.items():
            links = []
            for child in sorted(folders, key=lambda f: (int(f.name.split("_")[0]) if f.name.split("_")[0].isdigit() else 0, f.name)):
                label = navigation_label(child)
                target = child
                if child in leaves:
                    part_id, label = leaves[child]
                    target = ROOT / "parts" / part_id
                links.append(f"- [{label}]({relative(target, parent)}/)")
            heading = "Upright wire trunking" if parent == NAV else navigation_label(parent)
            write(parent / "README.md", f"# {heading}\n\n" + "\n".join(links))
        template = (ROOT/"template/trunking_readme.md").read_text(encoding="utf-8-sig")
        write(ROOT/"README.md", template.format(navigation=relative(NAV, ROOT)))
