"""Check every indexed piece offline, including standalone OpenSCAD recompilation."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

import numpy as np
from PIL import Image
import trimesh
import yaml

from working_3mf import ROOT, designs
from working_catalogue_pages import check_links


def verify_model(pair):
    model, expected = pair
    with TemporaryDirectory() as tmp:
        source = Path(tmp)/"3dpr.scad"
        target = source.with_suffix(".stl")
        shutil.copyfile(model,source)
        exe = shutil.which("openscad.com") or "openscad"
        subprocess.run([exe,"--hardwarnings","-o",str(target),"--export-format","binstl",str(source)],
                       check=True, capture_output=True)
        part = trimesh.load_mesh(target)
        reference = trimesh.load_mesh(expected)
        if not part.is_volume or part.body_count != 1 or abs(part.bounds[0,2]) > .001:
            raise ValueError(f"Invalid print solid in {model}")
        np.testing.assert_allclose(part.bounds, reference.bounds, atol=.001, err_msg=str(model))
        np.testing.assert_allclose(part.volume,reference.volume,rtol=.00001,err_msg=str(model))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(**kwargs):
    workers = kwargs.get("workers",4)
    sliced = kwargs.get("sliced",True)
    jobs = {}
    codes = set()
    pieces = 0
    projects = 0
    indexes = list((ROOT/"output").glob("*/plates.yaml"))
    for record, identity, _ in designs(**kwargs):
        folder = ROOT/"parts"/identity
        if record.get("material_interval_mm"):
            from working_zip_tie_bands import KIT as band_file, REPORT as band_report
            if not (folder/band_file).stat().st_size:
                raise ValueError(folder/band_file)
            if sliced:
                report = json.loads((folder/band_report).read_bytes())
                step = record["material_interval_mm"]
                length = trimesh.load_mesh(folder/"3dpr.stl").extents[2]
                count = round(length/step)
                slots = [record["stack_slots"][i%2] for i in range(count)]
                if (report["sha256"]!=sha(folder/band_file) or report["warnings"]
                        or report["source_sha256"]!=sha(folder/"3dpr.stl")
                        or report["copies"]!=1 or report["bands"]!=count
                        or report["slots"]!=slots or not np.isclose(report["height_mm"],length)
                        or report["changes_after_mm"]!=[i*step for i in range(1,count)]
                        or [slot for _,slot in report["tool_changes_z_and_slot"]]!=slots[1:]):
                    raise ValueError(f"Rebuild and slice the banded cover in {folder}")
            projects += 1
        if record["trunking_kind"]=="zip_tie":
            from action_make_layered import SCAD, KIT, STL, REPORT, check_stack_warning
            for name in (SCAD, KIT, STL,"make_layered.bat"):
                if not (folder/name).stat().st_size:
                    raise ValueError(folder/name)
            if sliced:
                report = json.loads((folder/REPORT).read_bytes())
                count = record["stack_copies"]
                check_stack_warning(report["warnings"],count)
                slots = [record["stack_slots"][i%2] for i in range(count)]
                if (report["sha256"]!=sha(folder/KIT) or not report.get("support_free")
                        or report["copies"]!=count or report["slots"]!=slots
                        or [slot for z,slot in report["tool_changes_z_and_slot"]]!=slots[1:]):
                    raise ValueError(f"Rebuild and slice the layered project in {folder}")
            projects += 1
        indexes.append(folder/"plates.yaml")
        rows = json.loads((folder/"pieces.json").read_bytes())
        plate = yaml.safe_load((folder/"plates.yaml").read_bytes())["files"][0]["plates"][0]
        if [row["name"] for row in rows] != [obj["name"] for obj in plate["objects"]]:
            raise ValueError(f"Inventory differs from 3MF for {identity}")
        for row, spec in zip(rows,record["printed_pieces"],strict=True):
            leaf = folder/row["folder"]
            if yaml.safe_load((leaf/"piece.yaml").read_bytes()) != row or row["role"] != spec["role"]:
                raise ValueError(leaf)
            check_links(leaf/"README.md")
            for url in row["links"].values():
                if url in codes:
                    raise ValueError(f"Duplicate {url}")
                codes.add(url)
            with Image.open(leaf/"3dpr.png") as image:
                image.verify()
            model = leaf/"3dpr.scad"
            expected = leaf/"3dpr.stl"
            if sha(expected) != sha(folder/(spec["source"]+".stl")):
                raise ValueError(f"Child mesh mismatch in {leaf}")
            jobs[(sha(model),sha(expected))] = (model,expected)
            pieces += 1
    for index in indexes:
        data = yaml.safe_load(index.read_bytes())
        checks = {check["file"]:check for check in data.get("slice_validation",[])}
        for volume in data["files"]:
            path = index.parent/volume["file"]
            if sha(path) != volume["sha256"]:
                raise ValueError(path)
            for plate in volume["plates"]:
                if [sha(ROOT/src) for src in plate["source_stls"]] != plate["source_sha256"]:
                    raise ValueError(f"Rebuild {path} from current meshes")
            if sliced:
                check = checks[volume["file"]]
                if (check["sha256"] != volume["sha256"] or len(check["plates"]) != len(volume["plates"])
                        or any(p["warnings"] or not p["gcode_bytes"] for p in check["plates"])):
                    raise ValueError(f"Re-slice {path}")
            projects += 1
    with ThreadPoolExecutor(workers) as pool:
        list(pool.map(verify_model,jobs.values()))
    print(f"Verified {pieces} indexed pieces, {len(jobs)} distinct SCAD/STL pairs and {projects} print files.")


if __name__ == "__main__":
    main()
