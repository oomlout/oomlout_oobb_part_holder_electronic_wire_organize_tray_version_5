"""Write the OOBB catalogue pages and printable navigation leaves."""
import os
from pathlib import Path
import shutil
import yaml

from print_project_readmes import render_part_print_summary
from working_oomp_populate import slugify
from working_catalogue_pages import NOTICE, assembly_links, build_notes, cap_text, check_links, generated, printed_table, strip_text
from working_image_main import main_image_markdown

ROOT = Path(__file__).resolve().parent
NAV = ROOT / "navigation_oobb/oobb/part/wire_trunking_upright"

DESCRIPTIONS = {
    "base_down_run": "A straight channel printed with the floor on the bed. The side walls are vertical up to the bevel below the snap tooth.",
    "run": "A straight channel with a flush-width, full-length snap lid. Each 75 mm repeat has 60 mm of solid rim and a 15 mm cable entry. Interior slots lean at 45° and the final slot is vertical.",
    "end": "A rounded, one-piece termination with a roof, an adapter pocket and top access for the M3 screw.",
    "bend": "A two-port fitting that turns a cable route through 90°.",
    "rise": "A square 90° corner that takes a horizontal run up onto a vertical face.",
    "tee": "A three-port fitting that branches a cable route to either side.",
    "cross": "A four-port fitting that connects runs on two perpendicular axes.",
}

NAV_LABELS = {
    "zip_tie": "Open zip-tie strips and junctions",
    "zip_tie_cap": "Snap caps for zip-tie strips and junctions",
    "straight_wall": "Straight walls",
    "stepped_4_width": "Stepped sides · 60 mm roof",
    "trunking": "Upright trunking · slots every 5 units (75 mm)",
    "base_down_3_pitch": "Base-down trunking · slots every 3 units (45 mm)",
    "base_down_2_pitch": "Base-down trunking · slots every 2 units (30 mm)",
    "end_plate": "End plate",
    "bend": "90° bend",
    "rise": "Upward 90° bend",
    "tee": "Tee",
    "cross": "Four-way cross",
}


def navigation_label(path):
    if path.name in NAV_LABELS:
        return NAV_LABELS[path.name]
    token, _, dimension = path.name.rpartition("_")
    if dimension in ("width", "length"):
        amount = float(token.replace("_", "."))
        axis = "wide" if dimension == "width" else "long"
        unit = "unit" if amount == 1 else "units"
        return f"{amount:g} {unit} {axis} ({amount * 15:g} mm)"
    return path.name.replace("_", " ")


def navigation_order(path):
    amount, _, dimension = path.name.rpartition("_")
    if dimension in ("width", "length") and path.name not in NAV_LABELS:
        return float(amount.replace("_", ".")), path.name
    return 0, path.name


def relative(path, page):
    return Path(os.path.relpath(path, page)).as_posix()


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip()+"\n", encoding="utf-8")


def publish_docs(entries, full_catalogue=True):
    import working_installations
    if full_catalogue:
        working_installations.main()
    children = {}
    leaves = {}
    pages = []
    for record, part_id, title in entries:
        kind = record["trunking_kind"].removeprefix("upright_")
        folder = ROOT / "parts" / part_id
        category = {"run":"trunking", "end":"end_plate"}.get(kind, kind)
        if kind == "base_down_run":
            category = f"base_down_{record['slot_pitch_units']}_pitch"
        leaf = NAV / f"{slugify(record['width'])}_width" / category
        if kind in ("zip_tie","zip_tie_cap") and record["zip_shape"] != "straight":
            leaf /= record["zip_shape"]
        elif kind in ("run", "base_down_run", "zip_tie", "zip_tie_cap"):
            leaf /= f"{record['height']}_length"
        if kind == "zip_tie_cap":
            leaf /= record["cap_profile"]
        leaf /= f"{record['depth']}_mm_depth"
        leaves[leaf] = (part_id, title)
        leaf.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(folder / "3dpr.stl", leaf / "3dpr.stl")
        write(leaf / "oomp_id.txt", part_id)
        cursor = leaf
        while cursor != NAV:
            children.setdefault(cursor.parent, set()).add(cursor)
            cursor = cursor.parent
        generated(folder/"README_AI.md",build_notes(folder,record,title))
        if kind not in ("zip_tie","zip_tie_cap"):
            summary,instruction,assembly = channel_text(record,kind)
        for page in (folder, leaf):
            dest = relative(folder, page)
            if kind == "zip_tie":
                summary,instruction,assembly = strip_text(record,dest)
            if kind == "zip_tie_cap":
                summary,instruction,assembly = cap_text(record,dest)
            inventory = printed_table(folder,dest)
            routes = working_installations.guide_links(part_id,page) if full_catalogue or working_installations.DEST.exists() else ""
            content = f"""# {title}

{NOTICE}

## Summary

{summary}

[![Generated CAD, angled and top views]({dest}/studio.png)]({dest}/studio.png)

## Details

{instruction}

[Design and build notes]({dest}/README_AI.md) · [Canonical folder]({dest}/) · [Browse by width]({relative(NAV,page)}/)

## Parts

[Full print project]({dest}/working.3mf) · [Print STL](3dpr.stl) · [OpenSCAD]({dest}/3dpr.scad) · [Piece manifest]({dest}/pieces.json)

{inventory}

{render_part_print_summary(folder, page, ROOT)}

## Assembly

{assembly_links(folder,dest)}

{assembly}

{routes}
"""
            generated(page/"README.md",content)
            pages.append(page/"README.md")
        pages.append(folder/"README_AI.md")
    if full_catalogue:
        for parent, folders in children.items():
            links = []
            for child in sorted(folders, key=navigation_order):
                label = navigation_label(child)
                target = child
                if child in leaves:
                    part_id, label = leaves[child]
                    target = ROOT / "parts" / part_id
                links.append(f"- [{label}]({relative(target, parent)}/)")
            heading = "OOBB wire trunking" if parent == NAV else navigation_label(parent)
            write(parent / "README.md", f"# {heading}\n\n" + "\n".join(links))
        template = (ROOT/"template/trunking_readme.md").read_text(encoding="utf-8-sig")
        widths = sorted({record["width"] for record, _, _ in entries})
        print_rows = []
        collections = [("main", "All widths")]
        for width in widths:
            slug = f"{slugify(width)}_width"
            collections.append((slug, navigation_label(Path(slug))))
        for slug, label in collections:
            folder = f"output/{slug}"
            index = yaml.safe_load((ROOT/folder/"plates.yaml").read_bytes())
            volumes = []
            for volume in index["files"]:
                start, end = (volume["plates"][i]["catalogue_plate"] for i in (0,-1))
                span = f"Plate {start}" if start == end else f"Plates {start}–{end}"
                volumes.append(f"[{span}]({folder}/{volume['file']})")
            print_rows.append(f"| [{label}]({folder}/) | {index['total_plates']} | {' · '.join(volumes)} |")
        family = []
        caps = {}
        bases = {}
        sample = None
        for record,identity,title in entries:
            if record["trunking_kind"] == "zip_tie_cap":
                dest = f"parts/{identity}"
                key = record["base_id"], record.get("base_count",1)
                links = f"[Part]({dest}/) · [3MF]({dest}/working.3mf) · [STL]({dest}/3dpr.stl)"
                if record.get("material_interval_mm"):
                    links += f" · [PLA/PETG]({dest}/working_pla_petg.3mf)"
                caps.setdefault(key,{})[record["cap_profile"]] = links
                continue
            if record["trunking_kind"] != "zip_tie":
                continue
            bases[identity] = title.split(" (")[0] if record["zip_shape"]!="straight" else f"{record['height']*record['pitch_mm']} mm strip"
            if sample is None:
                sample = identity
            path = f"parts/{identity}"
            family.append(f"| [{title}]({path}/) | [Single]({path}/working.3mf) | "
                          f"[Stack of {record['stack_copies']}]({path}/3dpr_layered.3mf) | [PDF]({path}/contact_sheet.pdf) |")
        example = f"parts/{sample}"
        cap_rows = []
        for (base,count),profiles in caps.items():
            label = bases[base] if count==1 else f"{count} × {bases[base]}s"
            cap_rows.append(f"| [{label}](parts/{base}/) | {profiles['straight_wall']} | {profiles['stepped_4_width']} |")
        hero = main_image_markdown(root=ROOT,alt="Wire trunking in use") or (
            f"[![Generated CAD of two strips securing three wires]({example}/render.png)]({example}/)")
        generated(ROOT/"README.md",template.format(navigation=relative(NAV,ROOT), strip=example,
                                                   hero=hero,print_rows="\n".join(print_rows),zip_rows="\n".join(family),
                                                   cap_rows="\n".join(cap_rows)))
        for name in ("README_AI.md","SLOTTED_TRUNKING.md"):
            template = (ROOT/"template"/name).read_text(encoding="utf-8")
            generated(ROOT/name, template.format(navigation=relative(NAV,ROOT),strip=example))
        for name in ("README.md","README_AI.md","SLOTTED_TRUNKING.md"):
            pages.append(ROOT/name)
    for page in pages:
        check_links(page)


def channel_text(record,kind):
    summary = DESCRIPTIONS[kind]
    if kind in ("run", "base_down_run"):
        cap_depth = record["straight_cap_depth_mm"]
        clearance = record["depth"] + record.get("cap_mm",1.6) - cap_depth - record.get("slot_sill_mm",7.5)
        orientation = "Stand the base on its full-wall end."
        if kind == "base_down_run":
            orientation = "Print the base floor down with supports off."
            pitch = record["slot_pitch_units"]
            count = record["height"] // pitch
            summary += (f" Each side has {count} vertical slots at {pitch*15:g} mm centres. "
                        f"Each repeat has {record['solid_span_mm']:g} mm of wall and a {record.get('gap_mm',15):g} mm opening. "
                        f"The {record['wall_mm']:g} mm walls use three nominal 0.41 mm lines.")
        instruction = (f"{orientation} Print the {cap_depth:g} mm lid roof down. "
                       f"With the lid fitted, the terminal slot has {clearance:g} mm of vertical clearance above the sill.")
        summary += " The two extra wall lines follow the foot of each slot and extend 5 mm into its neighbouring walls."
    elif kind == "end":
        instruction = ("Print the integral roof and its overlap lip flat on the bed. The lip covers 3 mm of "
                       "the adjoining straight lid. The nut seat bridges the 9.9 mm-wide adapter pocket.")
    elif kind == "rise":
        instruction = "Print the bend and lid on their sides with supports. Each port overlaps the adjoining straight lid by 3 mm."
    else:
        instruction = "Print the base floor down and the lid roof down. Each port hood overlaps the adjoining straight lid by 3 mm."
    if kind in ("tee","cross"):
        summary += " Two 1.2 mm rounded relief cuts per port free the straight latch tabs from the corner skirts."
    mounting = record.get("mounting_hole_size")
    straight = kind in ("run", "base_down_run")
    if mounting == "m6":
        if straight:
            summary += " Plain 6.5 mm M6 clearance holes pass through the flat 1.6 mm floor."
        else:
            summary += " A plain 6.5 mm M6 clearance hole passes through the centre of the flat 1.6 mm floor."
    if record.get("compact_floor_keys"):
        summary += (f" Use the {record['key_thickness_mm']:g} mm thick keys supplied for the "
                    f"{record['width']*15:g} mm channel. They require the enlarged sockets.")
    if straight and record["width"] == 1:
        instruction += (" Check head and driver clearance between the snap lips. Feed the screw head "
                        "through a side slot or open end before joining sections if needed.")
    assembly = "Butt the floors together and press the two keys in from below, one on each side of the seam."
    assembly += " Insert an M3 nut from below into each facing pad, seat the adapter skirt down and tighten the two countersunk screws from above."
    if mounting:
        holes = "holes" if straight else "hole"
        assembly += f" Fasten the base through the {mounting.upper()} floor mounting {holes}."
    assembly += " Lay in the wires and press on the lid."
    if kind == "end":
        assembly = ("Insert both nuts from below. Slide half the screw adapter into the end pocket, skirt down. "
                    "Bring the end to the run and seat the other half over the run pad. Fit the two floor keys from below "
                    "and fasten both screws, reaching the end screw through the roof access hole. Slip the straight lid under the lip and press it down.")
    return summary,instruction,assembly
