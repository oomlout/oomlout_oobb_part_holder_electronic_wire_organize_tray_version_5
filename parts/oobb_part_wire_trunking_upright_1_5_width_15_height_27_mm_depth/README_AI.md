<!-- oomp:readme:start -->
# Straight run (22.5 mm wide, 27 mm high, 225 mm long) build notes

<!-- workshop:start -->
## Recreate this design

[Design](README.md) · [Edit inputs](../../config/part_details/oobb_part_wire_trunking_upright_1_5_width_15_height_27_mm_depth/working.yaml) · [Resolved record](working.yaml) · [Populated record](../../parts_source/oobb_part_wire_trunking_upright_1_5_width_15_height_27_mm_depth/working.yaml) · [Project workflow](../../README_AI.md)

Full ID `oobb_part_wire_trunking_upright_1_5_width_15_height_27_mm_depth`

Input | Value
---|---
`width` | `1.5`
`height` | `15`
`depth` | `27`
`trunking_kind` | `upright_run`
`mounting_hole_size` | `m6`
`solid_span_mm` | `60.0`
`slot_angle_deg` | `45.0`
`sill_extra_lines` | `2`
`sill_line_width_mm` | `0.41`
`sill_overlap_mm` | `5.0`
`paired_floor_sockets` | `True`
`cap_interlock_depth_mm` | `5.0`
`cap_catch_edge_inset_mm` | `0.0`
`wall_mm` | `0.82`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_wire_trunking_upright_1_5_width_15_height_27_mm_depth"
output = Path("build") / "recreate" / part.name
output.mkdir(parents=True, exist_ok=True)
cad = shutil.which("openscad")
if not cad:
    raise FileNotFoundError("OpenSCAD")
files = [
    '3dpr.scad',
    'part_1/3dpr.scad',
    'part_2/3dpr.scad',
    'part_3/3dpr.scad',
    'part_4/3dpr.scad',
    'part_5/3dpr.scad',
]
for name in files:
    dst = output / Path(name).with_suffix(".stl")
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([cad, "-o", str(dst), str(part / name)], check=True)
    assert dst.stat().st_size > 84, dst
```

Edit the full-ID YAML in `config/part_details/` and preserve its taxonomy. See [the build entry point](../../action_make_all.py) for downstream stages. The project publisher also updates related records.

**Check the result** — Check the socket and tongue direction at each end, then verify clearance with the intended cover and a sample cable.

[Layout SCAD](3dpr.scad) · [Layout STL](3dpr.stl) · [Printer project](working.3mf) · [Plate assignments](plates.yaml) · [First of 5 indexed pieces](part_1/)
<!-- workshop:end -->

[Overview](README.md) · [Editable definition](../../config/part_details/oobb_part_wire_trunking_upright_1_5_width_15_height_27_mm_depth/working.yaml) · [Materialised metadata](working.yaml) · [Piece manifest](pieces.json)

## Sources and assumptions

Existing trunking release 2bb482f. The [CAD recipe](../../working_trunking_upright.py) uses `trunking_upright`. Width and length use the 15 mm OOBB grid. Depth is in millimetres.

Digital fit only. Check printed key retention and lid force.


Check the M6 mounting clearance, M3 seam adapter and both floor keys against parts of the same width. Test the printed fit before a long run.

## Rebuild

From the repository root run `python action_make_all.py`. For a targeted rebuild use `python -c "import action_make_all as build; build.main(filter='oobb_part_wire_trunking_upright_1_5_width_15_height_27_mm_depth')"`. Rebuild the entire catalogue after a targeted change to update combined plates. See the [project guide](../../README_AI.md) for prerequisites and tests.
<!-- oomp:readme:end -->
