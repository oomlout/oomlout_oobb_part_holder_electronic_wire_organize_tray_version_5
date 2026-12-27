<!-- oomp:readme:start -->
# Stepped run cap (60 mm profile, 45 mm high, 315 mm run) build notes

<!-- workshop:start -->
## Recreate this design

[Design](README.md) · [Edit inputs](../../config/part_details/oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth_cap_stepped_4_width_45_mm_depth/working.yaml) · [Resolved record](working.yaml) · [Populated record](../../parts_source/oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth_cap_stepped_4_width_45_mm_depth/working.yaml) · [Project workflow](../../README_AI.md)

Full ID `oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth_cap_stepped_4_width_45_mm_depth`

Input | Value
---|---
`catalogue_order` | `68`
`trunking_kind` | `zip_tie_cap`
`base_id` | `oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth`
`width` | `2`
`depth` | `45`
`zip_shape` | `straight`
`cap_profile` | `stepped_4_width`
`height` | `21`
`material` | `PLA`
`revision` | `B`
`design_source` | `Workshop brief. Snap cover over the matching zip-tie path.`
`fit_status` | `Digital fit only. Check snap travel, tie heads and release on a short print.`
`wall_mm` | `1.23`
`roof_mm` | `1.6`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth_cap_stepped_4_width_45_mm_depth"
output = Path("build") / "recreate" / part.name
output.mkdir(parents=True, exist_ok=True)
cad = shutil.which("openscad")
if not cad:
    raise FileNotFoundError("OpenSCAD")
files = ['3dpr.scad', 'part_1/3dpr.scad', 'part_2/3dpr.scad']
for name in files:
    dst = output / Path(name).with_suffix(".stl")
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([cad, "-o", str(dst), str(part / name)], check=True)
    assert dst.stat().st_size > 84, dst
```

Edit the full-ID YAML in `config/part_details/` and preserve its taxonomy. See [the build entry point](../../action_make_all.py) for downstream stages. The project publisher also updates related records.

**Check the result** — Check the socket and tongue direction at each end, then verify clearance with the intended cover and a sample cable.

[Layout SCAD](3dpr.scad) · [Layout STL](3dpr.stl) · [Printer project](working.3mf) · [Plate assignments](plates.yaml) · [First of 2 indexed pieces](part_1/)
<!-- workshop:end -->

[Overview](README.md) · [Editable definition](../../config/part_details/oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth_cap_stepped_4_width_45_mm_depth/working.yaml) · [Materialised metadata](working.yaml) · [Piece manifest](pieces.json)

## Sources and assumptions

Workshop brief. Snap cover over the matching zip-tie path. The [CAD recipe](../../working_zip_tie_cap.py) uses `trunking_zip_tie_cap`. Width and length use the 15 mm OOBB grid. Depth is in millimetres.

Digital fit only. Check snap travel, tie heads and release on a short print.

The taxonomy prefix identifies the [base definition](../../config/part_details/oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth/working.yaml). The appended fields describe the cover. The [profile](../../source_file/trunking_zip_tie_cap.scad) uses board coordinates before rotating the print.

Check the matching window and tongue dimensions together. The window is 5.8 × 3.4 mm and starts 11.6 mm above the board. Keep the same dimensions on runs and junctions. The [fit tests](../../tests/test_zip_tie_cap.py) use production meshes.

## Rebuild

From the repository root run `python action_make_all.py`. For a targeted rebuild use `python -c "import action_make_all as build; build.main(filter='oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth_cap_stepped_4_width_45_mm_depth')"`. Rebuild the entire catalogue after a targeted change to update combined plates. See the [project guide](../../README_AI.md) for prerequisites and tests.
<!-- oomp:readme:end -->
