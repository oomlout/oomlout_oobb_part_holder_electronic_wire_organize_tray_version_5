<!-- oomp:readme:start -->
# Rebuilding OOBB wire trunking

<!-- workshop:start -->
## Recreate the featured design

[Design](parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/README.md) · [Part notes](parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/README_AI.md) · [Edit inputs](config/part_details/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/working.yaml) · [Resolved record](parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/working.yaml) · [Populated record](parts_source/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/working.yaml)

Full ID `oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth`

Input | Value
---|---
`catalogue_order` | `61`
`trunking_kind` | `zip_tie`
`width` | `2`
`depth` | `9`
`pitch_mm` | `15`
`material` | `PLA`
`revision` | `B`
`design_source` | `Workshop brief, 26 December 2026. Open strip for wires held by transverse cable ties.`
`station_pitch_mm` | `30`
`first_passage_mm` | `17.5`
`passage_width_mm` | `6.4`
`passage_height_mm` | `3`
`passage_flare_mm` | `1`
`tie_width_mm` | `4.8`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth"
output = Path("build") / "recreate" / part.name
output.mkdir(parents=True, exist_ok=True)
cad = shutil.which("openscad")
if not cad:
    raise FileNotFoundError("OpenSCAD")
files = ['3dpr.scad', 'part_1/3dpr.scad']
for name in files:
    dst = output / Path(name).with_suffix(".stl")
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([cad, "-o", str(dst), str(part / name)], check=True)
    assert dst.stat().st_size > 84, dst
```

Edit the full-ID YAML in `config/part_details/` and preserve its taxonomy. See [the build entry point](action_make_all.py) for downstream stages. The project publisher also updates related records.

**Check the result** — Check the socket and tongue direction at each end, then verify clearance with the intended cover and a sample cable. Measure the bundle and bend radius. The example tee joins the 30 mm zip-tie strip.

[Layout SCAD](parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/3dpr.scad) · [Layout STL](parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/3dpr.stl) · [Printer project](parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/working.3mf) · [Plate assignments](parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/plates.yaml) · [First of 1 indexed pieces](parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/part_1/)

## Rebuild the documentation

Edit the full-ID YAML in `config/part_details/` and preserve its taxonomy.

Edit [working_ai.yaml](working_ai.yaml) for descriptions, links and individual design notes. The [templates](showcase/templates/) control the layout. Install the documentation dependencies with `python -m pip install -r showcase/requirements.txt`.

Each design has its own `parts/<full-id>/README_AI.md`. Run `python working_showcase.py` to refresh the workshop sections and `python working_showcase.py --check` to detect drift. Run `python working_showcase.py --render` to rebuild the [Blender scene](presentation/zip-tie-route.blend).
<!-- workshop:end -->

Start at [the catalogue](README.md) and [part definitions](config/part_details/README.md). Each full ID has one editable YAML file. The original slotted families retain their IDs and catalogue order from 2bb482f. The [open strip](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/README_AI.md) shares the same joint as the zip-tie corner, tee and cross.

## Regenerate

Use Python 3.12 with the local OOBB and OOMP packages, OpenSCAD on PATH, Blender and the Python packages in [requirements](requirements-trunking.txt). The existing project also uses opsvg, svg_styles and oomlout_roboclick. Set BLENDER_EXE and BAMBU_STUDIO_EXE if the applications are installed outside their usual locations.

1. Run `python action_make_all.py` in the project root. This includes population, materialisation, OpenSCAD, STL, printable piece folders, printer projects, images, the review sheet and documentation.
2. Run `python working_3mf.py --slice` to slice all printer projects in Bambu Studio. Each plates.yaml records the tested file hashes. This is a digital check. No physical fit is certified.
3. Run `python -m pytest -q` to check the catalogue, print collections, channel fits, puzzle locking, nut seat and tie paths.
4. For documentation alone, run `python action_generate_readmes.py`. Keep manual notes outside the generated blocks. Optional workshop photography belongs at `source_file/image_main/working.jpg`.
5. After slicing, run `python action_verify_trunking.py`. It recompiles each distinct child SCAD in isolation and checks its volume, bounds, print plane, records and links. It also verifies the slice records against the current 3MF and source hashes.

## Where to edit

- [Population](working_oomp_populate.py) reads each definition using [project_base's loader](part_details.py). [OOMP](working_oomp.py) materialises the metadata. The build regenerates parts_source and parts.
- [Strip layout](working_zip_tie.py) supplies dimensions to [the OpenSCAD profile](source_file/trunking_zip_tie.scad) and OOBB hardware cutters. [Review views](working_zip_tie_render.py) use the same exported STL, with illustrative cable ties, wires and hardware. [The sheet](working_zip_tie_sheet.py) takes its section through the production mesh.
- [Upright and base-down runs](working_trunking_upright.py), [ports](working_trunking_fittings.py) and [fasteners](working_trunking.py) implement the earlier covered system. The [slotted guide](SLOTTED_TRUNKING.md) documents its use.
- [Printer projects](working_3mf.py) use the shared OOBB P1S profile and publish in catalogue order. [Indexed pieces](working_printed_pieces.py) keep two identical keys distinct. Generated short codes do not guarantee public redirects are active.
- [Shared material settings](helper/material/palette.yaml) and [Blender](helper/blender/pipeline.py) follow the project_base and OOBB presentation conventions. The older installation scenes retain their specified colours.

## Printing in stacks

The side recess equals the tie thickness plus the per-side clearance. Change `tie_thickness_mm`, `tie_side_clearance_mm` and `tie_bend_radius_mm` in the affected definitions. The SCAD cutter, rendered strap and [section drawing](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/tie_section.pdf) share those dimensions. The section uses the actual bridge mesh. Keep the buckle above the cables and check the outer width with your chosen tie.

[The stack publisher](action_make_layered.py) adapts the storage drawer workflow from organization_storage_drawer_unit at b83515b. Only zip-tie designs get layered files. Each 3MF contains one multipart object with one body per copy. Whole 9 mm parts alternate directly between PLA and PETG. Supports are off. Keep `overhang=True` on every OOBB nut pocket for the two bridge steps. Bambu Studio can flag the unsupported tongue on upper copies as a floating cantilever. The publisher records this warning and rejects other warnings.

Edit stack_copies in the relevant definition for a persistent change. For a one-off batch, edit copies in 3dpr_layered.scad and run make_layered.bat in the same folder. A full rebuild restores the configured default. The STL has no filament assignments. Use the layered 3MF for printing.

## Zip-tie caps

The 15-unit cap spans three 5-unit strips. The height token describes the full span. The `base_count` setting repeats the passage layout from `base_id`. Allow zero end setback for this 225 mm print. [The band publisher](working_zip_tie_bands.py) divides the production mesh at absolute Z multiples of `material_interval_mm`. It writes `working_pla_petg.3mf` alongside the single-material project. Run `python working_zip_tie_bands.py` to rebuild and slice both variants after the primary prints exist.

The straight-wall run definitions set `foot_engagement_mm` and `foot_clearance_mm`. The lower lip follows the rounded base edge. Check seated clearance, the free tie paths and straight lift at the middle of each section.

Run `python working_zip_tie_route.py` to rebuild both installations with [straight 25 mm caps](presentation/zip-tie-route.blend) and [four-unit 45 mm caps](presentation/zip-tie-route-4w-45mm.blend). Make All calls this step after generating the production parts. Frames 1, 2 and 3 show lifted caps, wired strips and the closed route. Both installations use the same wiring.

The four-unit sleeve adds height above the catches. Set `relief_height_mm` from the lower edge of the overlap to keep the springs the same length as on the straight-wall family.

Append cap, profile and depth tokens to the base taxonomy. Use `base_id` to inherit arm lengths and passage centres in [the cover layout](working_zip_tie_cap.py). The [OpenSCAD module](source_file/trunking_zip_tie_cap.scad) prints runs on end and junctions roof down. The cap projects are single-copy only. The 315 mm run has two indexed sections in one project. Check the shared window geometry on every mating profile with [the assembly tests](tests/test_zip_tie_cap.py).

## Installation guides

[Route selections](config/installations.yaml) point to the existing full part IDs and six Blender scenes. [Installation lists](working_installations.py) read each indexed print inventory and [the layout module](components/trunking_presentation/installation_book.py) draws the maps, cuts the straight strip section and publishes eight-page guides. Keep the route layout in sync with the corresponding Blender scene. Install one key pair and one screw joiner per slotted seam. Complete sets leave a spare pair and joiner from the tee.

The full documentation build refreshes [all six guides](installation/README.md), including the standalone offline viewers, CSV files and manifests. Run `python working_installations.py` to rebuild just these files after the models and scenes exist. Run `python working_verify_installations.py --browser` for a digital check including Edge downloads. Use an unfiltered documentation build to update all cross-links. The HTML viewer comes from the shared OOBB assembly components.

## Open checks

Test printed parts on a flat board. Check head seating, nut retention, bridge quality, tie feed, material separation and spacing across each seam. Keep a clear approach from above for the next socket.
<!-- oomp:readme:end -->
