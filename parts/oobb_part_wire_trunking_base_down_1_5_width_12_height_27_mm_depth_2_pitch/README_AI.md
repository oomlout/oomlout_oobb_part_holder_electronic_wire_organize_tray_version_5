<!-- oomp:readme:start -->
# Base-down run (22.5 mm wide, 27 mm high, 180 mm long, 30 mm pitch) build notes

<!-- workshop:start -->
## Recreate this design

[Design](README.md) · [Edit inputs](../../config/part_details/oobb_part_wire_trunking_base_down_1_5_width_12_height_27_mm_depth_2_pitch/working.yaml) · [Resolved record](working.yaml) · [Populated record](../../parts_source/oobb_part_wire_trunking_base_down_1_5_width_12_height_27_mm_depth_2_pitch/working.yaml) · [Project workflow](../../README_AI.md)

Full ID `oobb_part_wire_trunking_base_down_1_5_width_12_height_27_mm_depth_2_pitch`

Input | Value
---|---
`width` | `1.5`
`depth` | `27`
`height` | `12`
`slot_pitch_units` | `2`
`wall_mm` | `1.23`
`socket_wall_mm` | `0.82`
`slot_angle_deg` | `0`
`solid_span_mm` | `15.0`
`trunking_kind` | `base_down_run`
`mounting_hole_size` | `m6`
`sill_extra_lines` | `2`
`sill_line_width_mm` | `0.41`
`sill_overlap_mm` | `5.0`
`paired_floor_sockets` | `True`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_wire_trunking_base_down_1_5_width_12_height_27_mm_depth_2_pitch"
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

[Overview](README.md) · [Editable definition](../../config/part_details/oobb_part_wire_trunking_base_down_1_5_width_12_height_27_mm_depth_2_pitch/working.yaml) · [Materialised metadata](working.yaml) · [Piece manifest](pieces.json)

## Sources and assumptions

Existing trunking release 2bb482f. The [CAD recipe](../../working_trunking_upright.py) uses `trunking_base_down`. Width and length use the 15 mm OOBB grid. Depth is in millimetres.

Digital fit only. Check printed key retention and lid force.


Check the M6 mounting clearance, M3 seam adapter and both floor keys against parts of the same width. Test the printed fit before a long run.

## Rebuild

From the repository root run `python action_make_all.py`. For a targeted rebuild use `python -c "import action_make_all as build; build.main(filter='oobb_part_wire_trunking_base_down_1_5_width_12_height_27_mm_depth_2_pitch')"`. Rebuild the entire catalogue after a targeted change to update combined plates. See the [project guide](../../README_AI.md) for prerequisites and tests.
<!-- oomp:readme:end -->
