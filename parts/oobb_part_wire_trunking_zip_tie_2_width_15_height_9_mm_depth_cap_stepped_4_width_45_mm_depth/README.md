<!-- oomp:readme:start -->
# Stepped run cap (60 mm profile, 45 mm high, 225 mm run)

<!-- workshop:start -->
[Print project](working.3mf) · [Print layout](3dpr.stl)

[Recreate this exact design](README_AI.md) · [Project overview](../../README.md)
<!-- workshop:end -->

AI-generated CAD images and instructions. Errors possible.

## Summary

Cover the 225 mm route made of 3 joined [75 mm strips](./../oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/) with a stepped profile. The roof sits 45 mm above the board, leaving 34.4 mm above the base for wires and tie heads.

[![Generated CAD, angled and top views](./studio.png)](./studio.png)

## Details

Print **on end** in the supplied orientation. The walls step out at 9.6 mm above the board to a 60 mm roof. The opposed hooks engage the rounded recesses in the unused tie passages. The side windows 6 mm from each outer seam receive the junction clips.

| From the socket end | Passage centres (mm) |
| --- | --- |
| Leave empty for the cap | 17.5, 197.5 |
| Available for ties | 47.5, 92.5, 122.5, 167.5 |

### Alternating PLA and PETG

[Download working_pla_petg.3mf](./working_pla_petg.3mf) for a single 225 mm upright cap. Use teal PLA in slot 2 and black PETG in slot 4. The material changes every 15 mm, with no gaps between bands. Keep the registered volumes together. PLA and PETG can separate at the interfaces. The [single-material project](./working.3mf) uses the same geometry.

[Design and build notes](./README_AI.md) · [Canonical folder](./) · [Browse by width](../../navigation_oobb/oobb/part/wire_trunking_upright/)

## Parts

[Full print project](./working.3mf) · [Print STL](3dpr.stl) · [OpenSCAD](./3dpr.scad) · [Piece manifest](./pieces.json)

| Printed piece | Name | Plate | Alpha | Files |
| --- | --- | ---: | --- | --- |
| [<img src="./part_1/3dpr.png" alt="Stepped run cap" width="112">](./part_1/) | [Stepped run cap](./part_1/) | 1 | [5so52n_1](https://oom.lt/a/5so52n_1) | [STL](./part_1/3dpr.stl) · [SCAD](./part_1/3dpr.scad) |

### Print plates

Bambu Lab P1S · 0.4 mm nozzle · PLA

**[working.3mf](working.3mf)**

| Plate | Design | Pieces | Print notes |
| --- | --- | --- | --- |
| 1 | Stepped run cap (60 mm profile, 45 mm high, 225 mm run) | 1 | Print on end. Keep the hooks clear. |

[Plate details (YAML)](plates.yaml)

## Assembly

[Stepped run cap](./part_1/) [5so52n_1](https://oom.lt/a/5so52n_1)

1. Count passages from the socket end starting at 1. **Skip 1, 6**. Fasten the cables at the other positions.
2. Align the hooks with the empty passages. Press both sides down evenly until the feet reach the board.
3. Fit any stepped junction sleeves last. Test a short assembly before printing a batch.
<!-- oomp:readme:end -->
