<!-- oomp:readme:start -->
# Zip-tie strip (30 mm wide, 9 mm high, 315 mm installed) build notes

<!-- workshop:start -->
## Recreate this design

[Design](README.md) · [Edit inputs](../../config/part_details/oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth/working.yaml) · [Resolved record](working.yaml) · [Populated record](../../parts_source/oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth/working.yaml) · [Project workflow](../../README_AI.md)

Full ID `oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth`

Input | Value
---|---
`catalogue_order` | `59`
`trunking_kind` | `zip_tie`
`width` | `2`
`height` | `21`
`depth` | `9`
`pitch_mm` | `15`
`material` | `PLA`
`revision` | `B`
`design_source` | `Workshop brief, 26 December 2026. Open strip for wires held by transverse cable ties.`
`station_pitch_mm` | `30`
`first_mount_mm` | `32.5`
`first_passage_mm` | `17.5`
`passage_width_mm` | `6.4`
`passage_height_mm` | `3`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth"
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

Edit the full-ID YAML in `config/part_details/` and preserve its taxonomy. See [the build entry point](../../action_make_all.py) for downstream stages. The project publisher also updates related records.

**Check the result** — Check the socket and tongue direction at each end, then verify clearance with the intended cover and a sample cable.

[Layout SCAD](3dpr.scad) · [Layout STL](3dpr.stl) · [Printer project](working.3mf) · [Plate assignments](plates.yaml) · [First of 1 indexed pieces](part_1/)
<!-- workshop:end -->

[Overview](README.md) · [Editable definition](../../config/part_details/oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth/working.yaml) · [Materialised metadata](working.yaml) · [Piece manifest](pieces.json)

## Sources and assumptions

Workshop brief, 26 December 2026. Open strip for wires held by transverse cable ties. The [CAD recipe](../../working_zip_tie.py) uses `trunking_zip_tie`. Width and length use the 15 mm OOBB grid. Depth is in millimetres.

Digital checks only. Test tie seating in both rounded side recesses, the bridges, stacked release, screw seating and joint fit before batch production.

- The 315 mm installed pitch excludes the projecting tongue.
- Mount size and tie dimensions are proposed. No general hole grid across tie paths.
- Square seam faces mate across the full width. The side recesses guide the tie clear of the outer faces.
- Rotate 45 degrees on the plate, from front right to back left to avoid the exclusion area.

## Interface and stacked printing

Use the seam plane as the datum, Z = 0 at the board. The male key projects 12 mm and is 5.2 mm thick. Its 10 mm neck widens to 15 mm. The female pocket adds 0.25 mm per side and 0.25 mm above. Locate the common screw axis 6 mm beyond the seam on the centreline. The shoulders take longitudinal load. The screw holds the layers together.

The corner turns right from the incoming socket. The tee branches left and right. The plus adds a straight exit. Every outlet accepts the same socket.

Stack source — organization_storage_drawer_unit b83515b, action_make_layered.py. Alternate whole 9 mm copies. Register one body per copy with no added supports. Use `overhang=True` for the OOBB nut pocket on each tongue. The nut pocket has two bridge steps. The 3.8 mm gap between tongues stays open. See [the layered publisher](../../action_make_layered.py).

The screw length includes the head. With a flush head, the tip is 1 mm above the board. The nominal 2.4 mm nut seats at Z = 3.8 mm. Check the actual head depth, nut retention, bridge sag and tie feed on two physical prints. The [review sheet](contact_sheet.pdf) uses the production mesh.

## Rebuild

From the repository root run `python action_make_all.py`. For a targeted rebuild use `python -c "import action_make_all as build; build.main(filter='oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth')"`. Rebuild the entire catalogue after a targeted change to update combined plates. See the [project guide](../../README_AI.md) for prerequisites and tests.
<!-- oomp:readme:end -->
