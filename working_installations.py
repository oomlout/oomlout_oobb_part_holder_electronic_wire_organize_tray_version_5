"""Make route-specific print lists and illustrated installation books from catalogue records."""
import csv
import hashlib
import json
from pathlib import Path
import yaml

from working_trunking import fixing_centres
from working_zip_tie_cap import cap_layout
from working_catalogue_pages import check_links, generated

ROOT = Path(__file__).resolve().parent
URL = "https://github.com/oomlout/oomlout_oobb_part_holder_electronic_wire_organize_tray_version_5"
CONFIG = ROOT/"config/installations.yaml"
DEST = ROOT/"installation"


def specifications():
    return yaml.safe_load(CONFIG.read_bytes())


def guide_links(identity, page):
    import os
    links = []
    for key,route in specifications().items():
        if identity in route.values():
            dest = Path(os.path.relpath(DEST/key,page)).as_posix()
            links.append(f"[{route['title']}]({dest}/README.md)")
    return "Complete installations · " + " · ".join(links) if links else ""


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def plan(key, spec, records):
    zipped = "strip" in spec
    narrow = "bend" in spec
    tee = records[spec["tee"]]
    kits = []
    rows = []
    hardware = []
    steps = []
    def supply(name,count,detail):
        hardware.append(dict(name=name,count=count,detail=detail))
    def kit(role,count,label):
        identity = spec[role]
        record = records[identity]
        folder = ROOT/"parts"/identity
        manifest = json.loads((folder/"pieces.json").read_bytes())
        if not zipped and (record["width"],record["depth"]) != (tee["width"],tee["depth"]):
            raise ValueError("Mixed channel families")
        if len(manifest)!=len(record["printed_pieces"]):
            raise ValueError(identity)
        kits.append(dict(role=role,label=label,identity=identity,count=count,pieces=len(manifest),
                         profile=digest(folder/"working.3mf")))
        for row,expected in zip(manifest,record["printed_pieces"],strict=True):
            index = row["index"]
            if (index,row["name"],row["role"],row["folder"]) != (
                    expected["index"],expected["name"],expected["role"],f"part_{index}"):
                raise ValueError(f"Invalid piece {identity}/{index}")
            spare = int(role=="tee" and row["role"] in ("key_left","key_right","screw_joiner"))
            source = f"parts/{identity}/part_{index}"
            rows.append(dict(kind="print",group=label,name=row["name"],index=index,quantity=count,
                             used=count-spare,spare=spare,source=source,link=f"{URL}/tree/main/{source}",
                             sha256=digest(ROOT/source/"3dpr.stl"),notes=row["links"]["a"]))
    def step(title,a,b,c):
        steps.append(dict(title=title,actions=[a,b,c]))
    if zipped:
        cover = cap_layout(**records[spec["lid"]])
        branch = cap_layout(**records[spec["sleeve"]])
        b = cover.base
        if (cover.base_id,branch.base_id)!=(spec["strip"],spec["tee"]):
            raise ValueError("Mismatched cover")
        if any(records[spec[role]]["cap_profile"] != spec["profile"] for role in ("lid","sleeve")):
            raise ValueError("Mixed cover profiles")
        if (b.l,b.passages,cover.hooks,branch.base.hub)!=(75,[17.5,47.5],[17.5],37.5):
            raise ValueError("Recheck strip orientation and tie placement")
        if len(branch.base.ports)!=2 or branch.hooks or b.lock_length_mm!=8:
            raise ValueError("Check tee stations and lock hardware")
        length = b.l
        reach = branch.base.hub
        width = b.w
        mounts = 3*len(b.mounts)+len(branch.base.mounts)
        seams = 3
        kit("strip",3,"75 mm strip")
        kit("tee",1,"Tee base")
        kit("lid",3,"Straight cover")
        kit("sleeve",1,"Tee sleeve")
        ties = 3*(len(b.passages)-len(cover.hooks))+1+len(branch.base.ports)
        supply("M3 x 8 mm countersunk screws",seams,"One per connected tongue, inserted from above.")
        supply("M3 hex nuts",seams,"Seat under each connected tongue before lowering the socket.")
        supply("M3 board screws",mounts,"Countersunk. Choose a length and thread for the support.")
        supply("Nylon cable ties",ties,f"Check a {b.tie_width_mm:g} x {b.tie_thickness_mm:g} mm tie first. Allow for the bundle and buckle.")
        subtitle = f"Four leads / two pairs / {cover.installed_height:g} mm run height"
        step("Lay out the tee",
             "Start with one strip pointing into the tee. Its tongue points towards the centre. Leave the socket at the start of the feed unpaired.",
             "Point the two branch tongues away from the tee. Each branch socket drops onto a tongue of the tee.",
             "Check the board space before drilling. The outer tongues extend beyond the last strip. Use the physical parts to mark support holes.")
        step("Lock the three joints",
             "Fit a nut under the feed tongue. Lower the tee socket straight onto it. Start one M3 x 8 mm screw from above.",
             "Repeat on each branch. Seat both shoulders of every joint, then tighten by hand. Leave the free ends empty.",
             f"Use {mounts} board screws. The tee has one central hole. Each straight has holes at {b.mounts[0]:g} and {b.mounts[1]:g} mm from its socket end.")
        step("Route and tie the leads",
             "On every straight, keep the first passage at 17.5 mm from the socket clear for the cover hooks. Thread a tie through the second at 47.5 mm.",
             "Thread one tie through each of the three tee arms. Feed four leads together. Turn two into each branch.",
             "Seat the ties in both side recesses. Keep buckles above the bundle. Check the insulation and leave room for the cover before trimming.")
        step("Fit the covers",
             "Align the hooks of each straight cover with the unused passage. Press each cover down until both sides seat.",
             "Lower the matching tee sleeve over the three straight covers last. Keep every wire clear of the overlap.",
             f"Allow {branch.installed_height:g} mm above the board at the hub. Check each catch and remove any trapped lead before pressing again.")
    else:
        width = tee["width"]*15
        run = records[spec["run"]]
        length = run["height"]*15
        reach = (tee["width"]+3)*7.5
        if (length,tee["width"]<3)!=(75 if narrow else 150,narrow):
            raise ValueError("Recheck the illustrated layout")
        runs = 4 if narrow else 3
        seams = runs + 3 + int(narrow)
        mounts = runs*len(fixing_centres(length))+1+int(narrow)
        kit("run",runs,f"{length:g} mm straight")
        if narrow:
            kit("bend",1,"90 degree bend")
        kit("tee",1,"Tee")
        kit("end",3,"Rounded end")
        supply("M3 countersunk screws",2*seams,"Two per seam. Check thread engagement and a flush underside on a trial joint.")
        supply("M3 hex nuts",2*seams,"One in each facing pad. Insert from below before mounting.")
        supply("Floor fixings",mounts,"For 6.5 mm clearance holes. Select heads and length to suit channel and support.")
        subtitle = "Five signal leads / bend and tee" if narrow else "Two pairs / straight tee"
        step("Arrange the floors",
             ("Turn the feed through the bend. Use one straight between bend and tee, then turn the tee outlets across the feed." if narrow else
              "Place the tee with one straight on the feed and one on each outlet. Point the horizontal branches in opposite directions."),
             "Put a rounded end on each of the three free ends. Align the full-width slots with the intended cable exits.",
             "Work on a flat surface with access underneath. Check screw head and driver clearance before closing the ends. Insert heads through a side slot first if needed.")
        step("Join the seams",
             "Insert a nut under each facing centre pad. Butt the floors and fit two matching puzzle keys from below, one on either side.",
             "Seat the screw joiner skirt down over both pads. Start two countersunk M3 screws from above. Check neither tip projects underneath.",
             "At each end slide the joiner halfway into the end pocket first. Mate it to the run, fit the keys, then reach the end screw through the roof.")
        step("Mount and route",
             f"Check all {seams} seams. Mark through the actual floors. Use the {mounts} mounting holes, keeping the heads below the cable path.",
             ("Feed five leads through the bend. Split three towards the servo and two to the opposite branch. Bring each group out through a side slot." if narrow else
              "Take one pair into each branch. Guide one wire through the angled slot and the other through the terminal slot before the rounded end."),
             "Keep bends relaxed. Check the bundle sits below the catches and does not rub on the fasteners. The pictures illustrate routing only.")
        step("Close the channel",
             "Slip each straight lid under the lip of any rounded end. Press along the straight runs until both sides catch.",
             ("Snap the bend and tee lids over the straight lids last. Inspect all five overlaps." if narrow else
              "Snap the tee lid over all three straight lids last. Inspect each overlap."),
             "Check the slots from both sides. Confirm that no wire lies between lid and wall and the cables can leave without a sharp bend.")
    for item in hardware:
        rows.append(dict(kind="supply",name=item["name"],quantity=item["count"],used=item["count"],
                         spare=0,notes=item["detail"]))
    images = {}
    for suffix in ("","-exploded","-capped"):
        name = "presentation/"+spec["scene"]+suffix+".png"
        images[name] = digest(ROOT/name)
    return dict(key=key,title=spec["title"],subtitle=subtitle,scene=spec["scene"],zipped=zipped,
                narrow=narrow,length=length,reach=reach,width=width,seams=seams,mounts=mounts,
                kits=kits,hardware=hardware,inventory=rows,steps=steps,images=images)

def page(p):
    base = f"{URL}/raw/main/installation/{p['key']}"
    lines = [f"# {p['title']}","",p["subtitle"],"",
             f"[All installations](../README.md) · [Assembly PDF](assembly_instructions.pdf) · [Download offline viewer]({base}/assembly_instructions.html) · [Piece counts and links](parts.csv)",
             "",f"![Wired route](../../presentation/{p['scene']}.png)","","## Print list","",
             "| Part | Complete sets | Pieces per set | Files |","| --- | ---: | ---: | --- |"]
    for kit in p["kits"]:
        dest = "../../parts/"+kit["identity"]
        lines.append(f"| [{kit['label']}]({dest}/README.md) | {kit['count']} | {kit['pieces']} | [3MF]({dest}/working.3mf) · [STL]({dest}/3dpr.stl) |")
    if not p["zipped"]:
        n = p["seams"]
        lines.extend(["",f"Use {2*n} keys and {n} screw joiners at the {n} seams. Keep the extra two keys and one joiner from the tee kit as spares."])
    lines.extend(["","## Hardware",""])
    for item in p["hardware"]:
        lines.append(f"- **{item['count']} × {item['name']}**. {item['detail']}")
    lines.extend(["","## Installation","",f"![Lifted covers](../../presentation/{p['scene']}-exploded.png)"])
    for n,step in enumerate(p["steps"],1):
        lines.extend(["",f"### {n}. {step['title']}",""," ".join(step["actions"])])
    lines.extend(["",f"![Closed route](../../presentation/{p['scene']}-capped.png)","",
                  "AI-generated CAD illustrations. Check a printed joint before making a full set. Cable routing is illustrative."])
    return "\n".join(lines)


def main(**kwargs):
    kwargs.setdefault("filter","")
    from working_3mf import designs
    from components.trunking_presentation.installation_book import publish
    records={identity:record for record,identity,_ in designs()}
    lines=["# Wire trunking installation guides","","[Catalogue](../README.md) · [Slotted channel details](../SLOTTED_TRUNKING.md)","",
           "Choose one complete layout. Each book includes an orientation map, print counts, hardware and four assembly steps. Save the HTML file to view it offline with its PDF and CSV included.",
           "","## Zip-tie rails","","| Layout | Connected seams | Board holes | Downloads |","| --- | ---: | ---: | --- |"]
    specs=specifications()
    for key,spec in specs.items():
        p=plan(key,spec,records)
        out=DEST/key
        out.mkdir(parents=True,exist_ok=True)
        if not kwargs["filter"] or any(kwargs["filter"] in value for value in spec.values()):
            with (out/"parts.csv").open("w",newline="",encoding="utf-8") as stream:
                writer=csv.DictWriter(stream,fieldnames=list(p["inventory"][0]),lineterminator="\n")
                writer.writeheader()
                writer.writerows(p["inventory"])
            publish(ROOT,out,p,URL)
            generated(out/"README.md",page(p))
            p["files"]={name:digest(out/name) for name in ("parts.csv","assembly_instructions.pdf","assembly_instructions.html")}
            (out/"assembly_manifest.json").write_text(json.dumps(p,indent=2)+"\n",encoding="utf-8",newline="\n")
            print("Published",p["title"],flush=True)
        raw=f"{URL}/raw/main/installation/{key}"
        if key=="slotted-15-21":
            lines.extend(["","## Slotted channels","","| Layout | Connected seams | Board holes | Downloads |","| --- | ---: | ---: | --- |"])
        lines.append(f"| [{p['title']}]({key}/README.md) | {p['seams']} | {p['mounts']} | [PDF]({key}/assembly_instructions.pdf) · [Offline viewer]({raw}/assembly_instructions.html) · [Inventory]({key}/parts.csv) |")
    if not kwargs["filter"]:
        generated(DEST/"README.md","\n".join(lines))
        check_links(DEST/"README.md")
        for key in specs:
            check_links(DEST/key/"README.md")


if __name__=="__main__":
    main()
