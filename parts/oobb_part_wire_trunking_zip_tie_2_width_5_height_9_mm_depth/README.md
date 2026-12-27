<!-- oomp:readme:start -->
# Zip-tie strip (30 mm wide, 9 mm high, 75 mm installed)

<!-- workshop:start -->
[Print project](working.3mf) · [Print layout](3dpr.stl)

[Recreate this exact design](README_AI.md) · [Project overview](../../README.md)
<!-- workshop:end -->

AI-generated CAD images and instructions. Errors possible.

## Summary

Hold wires against a board with 2 cable ties. The mounting surface closes the underside passages. Each strip adds **75 mm** to a run. The 12 mm tongue fits under the next piece. The loose strip measures 30 × 87 × 9 mm.

[Dimensioned sheet (PDF)](./contact_sheet.pdf) · [PNG](./contact_sheet.png) · [Blender scene](./working.blend)

[![Generated CAD with illustrative leads and ties](./render.png)](./render.png)

[![Generated CAD, angled and top views](./studio.png)](./studio.png)

## Details

Measure along the centreline from the square socket end. The 3MF places the strip at 0° from the P1S Y axis. Use the same rotation for the single STL. Keep brims off.

| Feature | Centres from socket end (mm) | Size |
| --- | --- | --- |
| Joint screw | 6 | M3 × 8 mm countersunk into the preceding tongue |
| Board mounts | 32.5, 62.5 | M3 countersunk, length to suit board |
| Tie passages | 17.5, 47.5 | 6.4 mm wide × 3 mm high |

Both rows have 30 mm pitch on each strip. Across a seam between identical strips the ties are 45 mm apart and the board screws are 45 mm apart.

### Recessed tie seat

The 1.6 mm recesses on both sides guide a 4.8 × 1.5 mm band around 2.5 mm radii. When seated, the band sits 0.1 mm inside each side face. Keep the locking head above the wires. [Section drawing (PDF)](./tie_section.pdf)

[![Section through the recessed tie and bridge](./tie_section.png)](./tie_section.png)

### Printing a stack

[Stack of 5 (3MF)](./3dpr_layered.3mf) · [Editable wrapper](./3dpr_layered.scad) · [Rebuild script](./make_layered.bat) · [Geometry only (STL)](./3dpr_layered.stl)

Print flat with supports off. Use slot 2 for teal PLA and slot 4 for black PETG. The 3MF alternates whole 9 mm parts to a total height of 45 mm. Each upper puzzle tongue starts over a 3.8 mm gap, which can trigger a floating cantilever warning. Try two copies first. After cooling, separate the parts, check the tongues for sag and feed a 4.8 × 1.5 mm trial tie against a flat board.

For a one-off quantity, edit `copies` in `3dpr_layered.scad` and run `make_layered.bat` from this repository. To change the default, edit `stack_copies` in the source definition and rebuild.

[Design and build notes](./README_AI.md) · [Canonical folder](./) · [Browse by width](../../navigation_oobb/oobb/part/wire_trunking_upright/)

## Parts

[Full print project](./working.3mf) · [Print STL](3dpr.stl) · [OpenSCAD](./3dpr.scad) · [Piece manifest](./pieces.json)

| Printed piece | Name | Plate | Alpha | Files |
| --- | --- | ---: | --- | --- |
| [<img src="./part_1/3dpr.png" alt="Zip-tie strip" width="112">](./part_1/) | [Zip-tie strip](./part_1/) | 1 | [4af6pz_1](https://oom.lt/a/4af6pz_1) | [STL](./part_1/3dpr.stl) · [SCAD](./part_1/3dpr.scad) |

### Print plates

Bambu Lab P1S · 0.4 mm nozzle · PLA

**[working.3mf](working.3mf)**

| Plate | Design | Pieces | Print notes |
| --- | --- | --- | --- |
| 1 | Zip-tie strip (30 mm wide, 9 mm high, 75 mm installed) | 1 | Print flat without a brim. Check the rounded tie recesses, bridges and socket. |

[Plate details (YAML)](plates.yaml)

## Assembly

[Zip-tie strip](./part_1/) [4af6pz_1](https://oom.lt/a/4af6pz_1)

1. Print two copies of the [strip](./part_1/) to test the joint. Check that the socket drops over the tongue and resists a lengthwise pull.
2. Seat one M3 hex nut in the underside of the first tongue. Lower the next socket over it. Start one M3 × 8 mm countersunk screw from above while holding the nut in place.
3. Fasten each strip through its 2 board mounts. Leave the first unpaired socket hole empty.
4. Feed the ties, lay the wires on top and close the ties.

Complete installations · [Zip-tie tee / 25 mm covers](../../installation/zip-25/README.md) · [Zip-tie tee / 45 mm covers](../../installation/zip-45/README.md)
<!-- oomp:readme:end -->
