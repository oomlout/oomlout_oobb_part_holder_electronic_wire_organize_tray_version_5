"""Write the OOBB catalogue pages and printable navigation leaves."""
import os
from pathlib import Path
import shutil

from print_project_readmes import render_part_print_summary

ROOT = Path(__file__).resolve().parent
NAV = ROOT / "navigation_oobb/oobb/part/wire_trunking_upright"

DESCRIPTIONS = {
    "run": "A straight channel with outward-flared fingers, a full-length clip-over lid and an offset puzzle tongue.",
    "end": "A one-unit end plate with a rounded back, an open-front lid stop and a floor-through puzzle socket.",
    "bend": "Turn a cable route through 90° with one recessed inlet and one projecting outlet.",
    "tee": "Branch one incoming cable route into two outgoing runs with a three-port tee.",
    "cross": "Distribute one incoming route to three outlets with a four-port crossing.",
}


def relative(path, page):
    return Path(os.path.relpath(path, page)).as_posix()


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip()+"\n", encoding="utf-8")


def publish_docs(entries, full_catalogue=True):
    children = {}
    for record, part_id, title in entries:
        kind = record["trunking_kind"].removeprefix("upright_")
        folder = ROOT / "parts" / part_id
        leaf = NAV.joinpath(*(record[f"taxonomy_{i}"] for i in (4,5,6)))
        leaf.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(folder / "3dpr.stl", leaf / "3dpr.stl")
        write(leaf / "oomp_id.txt", part_id)
        cursor = leaf
        while cursor != NAV:
            children.setdefault(cursor.parent, set()).add(cursor)
            cursor = cursor.parent
        recipe = (ROOT / "parts_source" / part_id / "working.yaml").read_text(encoding="utf-8").strip()
        if kind == "run":
            instruction = "Stand the base on its recessed socket end. The tongue prints last. Print the 7.5 mm-deep lid roof down."
            assembly = "Lower the tongue into the next floor socket. Use the loose key when joining two matching recessed ends. Fasten the base, route the wires and press the lid along both edges."
        elif kind == "end":
            instruction = "Print the 15 mm end base floor down. Its lid overlaps the adjacent straight lid by 3 mm."
            assembly = "For the tongue end, use the supplied base. For the recessed end, mirror the base across X or select `at_socket_end = true` in OpenSCAD, then insert the loose key. Align the lid tabs with the open mouth and press down. Each rear shoulder gives 0.5 mm of play."
        else:
            instruction = "Print the fitting floor down and its lid roof down. The channel has 7 mm corner radii and a 3 mm lid overlap at each mouth."
            assembly = "Seat the incoming tongue in the recessed inlet. Lower the socket ends of outgoing runs over the projecting tongues. Secure the mounting pad, route the cables and press the lid down over the adjoining straight lids."
        for page in (folder, leaf):
            dest = relative(folder, page)
            content = f"""# {title}

AI-generated images and instructions. Errors possible.

## Summary

{DESCRIPTIONS[kind]}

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

One [base]({dest}/3dpr_base.stl), one [lid]({dest}/3dpr_cap.stl) and one [puzzle key]({dest}/3dpr_link.stl). [Combined print STL](3dpr.stl) · [Editable OpenSCAD model]({dest}/3dpr.scad)

{render_part_print_summary(folder, page, ROOT)}

## Assembly

{assembly} The centreline M3 nut pockets are 5 mm back from each seam. Insert nuts from below before mounting if needed.
"""
            write(page / "README.md", content)
    if full_catalogue:
        for parent, folders in children.items():
            links = []
            for child in sorted(folders):
                leaves = list(child.rglob("oomp_id.txt"))
                if len(leaves) == 1:
                    part_id = leaves[0].read_text(encoding="utf-8").strip()
                    title = next(name for _, identity, name in entries if identity == part_id)
                    target = ROOT / "parts" / part_id
                    links.append(f"- [{title}]({relative(target, parent)}/)")
                else:
                    links.append(f"- [{child.name.replace('_',' ')}]({child.name}/)")
            write(parent / "README.md", "# Upright trunking\n\n" + "\n".join(links))
        run = next(part_id for record, part_id, title in entries if record["trunking_kind"]=="upright_run")
        template = (ROOT/"template/trunking_readme.md").read_text(encoding="utf-8-sig")
        write(ROOT/"README.md", template.format(run_folder=f"parts/{run}", navigation=relative(NAV, ROOT)))
