<!-- oomp:readme:start -->
# Zip-tie T junction (30 mm wide, 9 mm high)

<!-- workshop:start -->
[Print project](working.3mf) · [Print layout](3dpr.stl)

**Before you print** — Measure the bundle and bend radius. The example tee joins the 30 mm zip-tie strip.

[Recreate this exact design](README_AI.md) · [Project overview](../../README.md)
<!-- workshop:end -->

AI-generated CAD images and instructions. Errors possible.

## Summary

Route cables from one incoming socket to 2 outgoing tongues. Each arm mates with the 30 mm zip-tie strip. The board closes the underside passages.

[Dimensioned sheet (PDF)](./contact_sheet.pdf) · [PNG](./contact_sheet.png) · [Blender scene](./working.blend)

[![Generated CAD with illustrative leads and ties](./render.png)](./render.png)

[![Generated CAD, angled and top views](./studio.png)](./studio.png)

## Details

The hub centre is 37.5 mm from each seam. All arms are 30 mm wide and 9 mm deep. Each arm has a 6.4 × 3 mm tie passage centred 17.5 mm from its seam. Use one central M3 board screw and 3 ties.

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
| [<img src="./part_1/3dpr.png" alt="Zip-tie T junction" width="112">](./part_1/) | [Zip-tie T junction](./part_1/) | 1 | [6tdwhm_1](https://oom.lt/a/6tdwhm_1) | [STL](./part_1/3dpr.stl) · [SCAD](./part_1/3dpr.scad) |

### Print plates

Bambu Lab P1S · 0.4 mm nozzle · PLA

**[working.3mf](working.3mf)**

| Plate | Design | Pieces | Print notes |
| --- | --- | --- | --- |
| 1 | Zip-tie T junction (30 mm wide, 9 mm high) | 1 | Print flat without a brim. Check the rounded tie recesses, bridges and socket. |

[Plate details (YAML)](plates.yaml)

## Assembly

[Zip-tie T junction](./part_1/) [6tdwhm_1](https://oom.lt/a/6tdwhm_1)

1. Seat an M3 nut under the incoming strip's tongue. Lower the fitting onto it, keeping the socket underneath.
2. Fit a nut under each outgoing tongue and lower the next strip over it. Secure each connected seam with one M3 × 8 mm countersunk screw from above.
3. Secure the centre hole to the board. Feed one tie through each arm before routing the leads.

Complete installations · [Zip-tie tee / 25 mm covers](../../installation/zip-25/README.md) · [Zip-tie tee / 45 mm covers](../../installation/zip-45/README.md)
<!-- oomp:readme:end -->
