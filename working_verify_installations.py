"""Audit all six installation books against the current catalogue and offline viewer."""
import argparse
import base64
import csv
import json
import fitz

from working_3mf import designs
from working_installations import DEST, ROOT, URL, digest, plan, specifications
from working_catalogue_pages import check_links

# Seams, board fixings, print count, installed count, ordered hardware quantities.
EXPECTED = {
    "zip-25": (3,7,8,8,[3,3,7,6]),
    "zip-45": (3,7,8,8,[3,3,7,6]),
    "slotted-15-21": (8,10,42,39,[16,16,10]),
    "slotted-15-27": (8,10,42,39,[16,16,10]),
    "slotted-22.5-27": (8,10,42,39,[16,16,10]),
    "slotted-45-27": (6,13,32,29,[12,12,13]),
}


def verify(key,p):
    out=DEST/key
    report=json.loads((out/"assembly_manifest.json").read_bytes())
    hashes=report.pop("files")
    assert report==p
    assert set(hashes)=={"assembly_instructions.pdf","assembly_instructions.html","parts.csv"}
    assert all(digest(out/path)==value for path,value in hashes.items())
    check_links(out/"README.md")
    assert key in (DEST/"README.md").read_text(encoding="utf-8")
    prints=[r for r in p["inventory"] if r["kind"]=="print"]
    hardware=[r["used"] for r in p["inventory"] if r["kind"]=="supply"]
    assert (p["seams"],p["mounts"],sum(r["quantity"] for r in prints),
            sum(r["used"] for r in prints),hardware)==EXPECTED[key]
    if not p["zipped"]:
        for label in ("Puzzle key 1","Puzzle key 2","M3 screw joiner"):
            group=[r for r in prints if r["name"]==label]
            assert sum(r["used"] for r in group)==p["seams"]
            assert len({r["sha256"] for r in group})==1
    with (out/"parts.csv").open(encoding="utf-8",newline="") as stream:
        for row,item in zip(csv.DictReader(stream),p["inventory"],strict=True):
            assert row=={k:str(item.get(k,"")) for k in row}
    for kit in p["kits"]:
        folder=ROOT/"parts"/kit["identity"]
        assert ("installation/"+key+"/README.md") in (folder/"README.md").read_text(encoding="utf-8")
    html=(out/"assembly_instructions.html").read_text(encoding="utf-8")
    payload=json.loads(html.split('<script id="viewer-data" type="application/json">')[1].split('</script>')[0])
    assert len(payload["slides"])==len(payload["images"])==8
    assert [s["steps"] for s in payload["slides"] if s["steps"]]==[[1],[2],[3],[4]]
    assert {r["name"]:base64.b64decode(r["base64"]) for r in payload["downloads"]}=={
        name:(out/name).read_bytes() for name in ("assembly_instructions.pdf","parts.csv")}
    with fitz.open(out/"assembly_instructions.pdf") as pdf:
        assert len(pdf)==8
        for i,page in enumerate(pdf):
            assert abs(page.rect.width-842)<1 and abs(page.rect.height-595)<1
            assert p["title"] in page.get_text()
            for word in page.get_text("words"):
                assert page.rect.contains(fitz.Rect(*word[:4]))
            if i in range(3,7):
                text=" ".join(page.get_text().split())
                assert all(a in text for a in p["steps"][i-3]["actions"])
            assert {r["uri"] for r in page.get_links()}=={r["url"] for r in payload["slides"][i]["links"]}
        links={r["uri"] for r in pdf[1].get_links()}
        assert links=={URL+prefix+kit["identity"]+suffix for kit in p["kits"]
                       for prefix,suffix in (("/raw/main/parts/","/working.3mf"),("/tree/main/parts/",""))}


def browser_check():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as client:
        browser=client.chromium.launch(channel="msedge",headless=True)
        for key in EXPECTED:
            out=DEST/key
            page=browser.new_page(offline=True,viewport={"width":390,"height":844},has_touch=True)
            errors=[]
            page.on("pageerror",lambda e:errors.append(str(e)))
            page.goto((out/"assembly_instructions.html").as_uri()+"#step-2")
            assert page.locator("#jump").input_value()=="page-05"
            page.locator("#page").evaluate("img=>img.decode()")
            page.locator("#zoom").click()
            assert page.locator("#viewer").evaluate("v=>v.scrollWidth>v.clientWidth")
            page.locator("#zoom").click()
            page.keyboard.press("ArrowRight")
            assert page.locator("#jump").input_value()=="page-06"
            page.locator("#jump").select_option("page-02")
            assert page.locator("#links a").count()==(6 if key=="slotted-45-27" else 8)
            for label,name in [("Save PDF","assembly_instructions.pdf"),("Parts CSV","parts.csv")]:
                with page.expect_download() as pending:
                    page.get_by_role("button",name=label).click()
                assert pending.value.path().read_bytes()==(out/name).read_bytes()
            page.emulate_media(media="print")
            assert page.locator(".print-page").count()==8 and page.locator(".print-page").first.is_visible()
            assert not errors,errors
            page.close()
        browser.close()
    print("All six offline viewers passed navigation, zoom, link, download and print checks.")


def main(**kwargs):
    kwargs.setdefault("browser",False)
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    entries={i:r for r,i,_ in designs()}
    specs=specifications()
    assert set(specs)==set(EXPECTED)
    check_links(DEST/"README.md")
    for key,spec in specs.items():
        verify(key,plan(key,spec,entries))
    print("Verified six illustrated installations, 48 pages and all inventory records.")
    if kwargs["browser"]:
        browser_check()


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--browser",action="store_true")
    main(**vars(parser.parse_args()))
