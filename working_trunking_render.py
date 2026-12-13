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
from palette import SWATCHES, component_colour
from print_layout import export_display_pieces

ROOT = Path(__file__).resolve().parent


def blender_executable(**kwargs):
    blender = kwargs.get("blender") or os.getenv("BLENDER_EXE") or shutil.which("blender")
    if not blender:
        installed = sorted(Path("C:/Program Files/Blender Foundation").glob("Blender */blender.exe"))
        blender = installed[-1] if installed else None
    if not blender:
        raise RuntimeError("Set BLENDER_EXE to build the studio images.")
    return str(blender)


def render_print_preview(folder, **kwargs):
    openscad = kwargs["openscad"]
    mode = kwargs.get("mode", "3dpr")
    kind = kwargs.get("trunking_kind", "upright_run").removeprefix("upright_").removeprefix("base_down_")
    puzzle = kwargs.get("puzzle_joint", kwargs.get("width", 3) != 1)
    folder = Path(folder)
    with TemporaryDirectory() as scratch:
        scratch = Path(scratch)
        pieces = export_display_pieces(folder / f"{mode}.stl", scratch, puzzle_joint=puzzle,
                                      paired_floor_sockets=kwargs.get("paired_floor_sockets", False),
                                      integral_end_roof=kwargs.get("integral_end_roof", False))
        scene = scratch / "preview.scad"
        lines = []
        for component, path in pieces.items():
            colour = SWATCHES[component_colour(kind, component)]
            lines.append(f'color("{colour}") import("{Path(path).name}");')
        scene.write_text("\n".join(lines), encoding="utf-8")
        subprocess.run([openscad, "-o", str(scratch / "preview.png"), "--imgsize", "900,540",
                        "--viewall", "--autocenter", "--projection", "o", "--colorscheme", "Tomorrow",
                        str(scene)], check=True)
        (folder / "preview.png").write_bytes((scratch / "preview.png").read_bytes())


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
            signature = hashlib.sha256(source.read_bytes() + worker.read_bytes() + title.encode())
            for name in ("studio.py", "palette.py", "print_layout.py"):
                signature.update(worker.with_name(name).read_bytes())
            kind = record["trunking_kind"].removeprefix("upright_").removeprefix("base_down_")
            signature.update(kind.encode())
            digest = signature.hexdigest()
            if target.exists():
                with Image.open(target) as existing:
                    if existing.info.get("source_hash") == digest:
                        continue
            directory = scratch / part_id
            directory.mkdir()
            pieces = export_display_pieces(source, directory, **record)
            jobs.append(dict(key=part_id, kind=kind, pieces=pieces, directory=str(directory)))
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
    from working_oomp_populate import slugify
    families = {}
    for record, identity, _ in entries:
        families.setdefault((record["width"], record["depth"]), []).append(identity)
    for (width, depth), identities in families.items():
        lengths = (5,) if width < 3 else (10,)
        fittings = ("bend", "tee", "end_plate") if width < 3 else ("tee", "end_plate")
        suffixes = [f"{slugify(width)}_width_{n}_height_{depth}_mm_depth" for n in lengths]
        suffixes.extend(f"{kind}_{slugify(width)}_width_{depth}_mm_depth" for kind in fittings)
        route_ids = ["oobb_part_wire_trunking_upright_" + suffix for suffix in suffixes]
        if not set(route_ids).issubset(identities):
            raise ValueError(f"Route references an inactive part in the {width}-unit family")
        render_family_route(width, depth, route_ids, **kwargs)


def render_family_route(width, depth, route_ids, **kwargs):
    worker = ROOT / "components/trunking_presentation/render_route.py"
    target = ROOT / "presentation"
    target.mkdir(exist_ok=True)
    stem = "wired-trunking" if (width, depth) == (3, 27) else f"wired-trunking-{width}w-{depth}mm"
    pictures = [target / f"{stem}{suffix}.png" for suffix in ("-exploded", "", "-capped")]
    scene = target / f"{stem}.blend"
    signature = hashlib.sha256(worker.read_bytes())
    signature.update(worker.with_name("palette.py").read_bytes())
    for identity in route_ids:
        pieces = ["base", "screw_joiner"] if "_end_plate_" in identity else ["base", "cap", "screw_joiner"]
        if "_tee_" in identity:
            pieces.append("link")
        for piece in pieces:
            signature.update((ROOT/"parts"/identity/f"3dpr_{piece}.stl").read_bytes())
    digest = signature.hexdigest()
    if scene.exists() and all(p.is_file() for p in pictures):
        for picture in pictures:
            with Image.open(picture) as image:
                if image.info.get("source_hash") != digest:
                    break
        else:
            return
    with TemporaryDirectory(dir=target) as staging:
        staged = Path(staging)
        subprocess.run([blender_executable(**kwargs), "-b", "--python-exit-code", "1",
                        "-P", str(worker), "--", str(ROOT), str(staged), str(width), str(depth), stem], check=True)
        metadata = PngImagePlugin.PngInfo()
        metadata.add_text("source_hash", digest)
        for picture in pictures:
            with Image.open(staged/picture.name) as image:
                image.save(staged/("release-"+picture.name), pnginfo=metadata)
        (staged/scene.name).replace(scene)
        for picture in pictures:
            (staged/("release-"+picture.name)).replace(picture)
