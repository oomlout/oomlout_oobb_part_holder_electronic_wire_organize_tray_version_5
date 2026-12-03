"""Build OOBB studio sheets from the published production meshes."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image, PngImagePlugin
import trimesh

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent / "components/trunking_presentation"))
from studio import sheet

ROOT = Path(__file__).resolve().parent


def blender_executable(**kwargs):
    blender = kwargs.get("blender") or os.getenv("BLENDER_EXE") or shutil.which("blender")
    if not blender:
        installed = sorted(Path("C:/Program Files/Blender Foundation").glob("Blender */blender.exe"))
        blender = installed[-1] if installed else None
    if not blender:
        raise RuntimeError("Set BLENDER_EXE to build the studio images.")
    return str(blender)


def render_parts(designs, **kwargs):
    worker = ROOT / "components/trunking_presentation/render_catalogue.py"
    with TemporaryDirectory() as scratch:
        scratch = Path(scratch)
        jobs = []
        pending = []
        for record, part_id, title in designs:
            folder = ROOT / "parts" / part_id
            source = folder / "3dpr.stl"
            target = folder / "studio.png"
            digest = hashlib.sha256(source.read_bytes()+worker.read_bytes()+worker.with_name("studio.py").read_bytes()+title.encode()).hexdigest()
            if target.exists():
                with Image.open(target) as existing:
                    if existing.info.get("source_hash") == digest:
                        continue
            directory = scratch / part_id
            directory.mkdir()
            jobs.append(dict(key=part_id, source=str(source), directory=str(directory)))
            pending.append((directory, target, title, source, digest))
        if jobs:
            manifest = scratch / "jobs.json"
            manifest.write_text(json.dumps(jobs))
            subprocess.run([blender_executable(**kwargs), "-b", "--python-exit-code", "1", "-P", str(worker), "--", str(manifest)], check=True)
        for directory, target, title, source, digest in pending:
            picture = directory / "studio.png"
            sheet(directory, picture, title, trimesh.load_mesh(source).extents)
            metadata = PngImagePlugin.PngInfo()
            metadata.add_text("source_hash", digest)
            with Image.open(picture) as image:
                image.save(target, pnginfo=metadata, optimize=True)

def render_installation(entries, **kwargs):
    worker = ROOT / "components/trunking_presentation/render_route.py"
    target = ROOT / "presentation"
    target.mkdir(exist_ok=True)
    picture = target / "wired-trunking.png"
    scene = target / "wired-trunking.blend"
    signature = hashlib.sha256(worker.read_bytes())
    for _, identity, _ in entries:
        for piece in ("base", "cap"):
            signature.update((ROOT/"parts"/identity/f"3dpr_{piece}.stl").read_bytes())
    digest = signature.hexdigest()
    if picture.exists() and scene.exists():
        with Image.open(picture) as image:
            if image.info.get("source_hash") == digest:
                return
    with TemporaryDirectory(dir=target) as staging:
        staged = Path(staging)
        subprocess.run([blender_executable(**kwargs), "-b", "--python-exit-code", "1",
                        "-P", str(worker), "--", str(ROOT), str(staged)], check=True)
        metadata = PngImagePlugin.PngInfo()
        metadata.add_text("source_hash", digest)
        with Image.open(staged/picture.name) as image:
            image.save(staged/"release.png", pnginfo=metadata)
        (staged/scene.name).replace(scene)
        (staged/"release.png").replace(picture)
