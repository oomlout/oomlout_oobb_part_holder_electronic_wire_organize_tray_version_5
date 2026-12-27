<!-- oomp:readme:start -->
# Zip-tie strip (30 mm wide, 9 mm high, 75 mm installed)

AI-generated CAD images and instructions. Errors possible.

## Summary

Hold wires against a board with 2 cable ties. The mounting surface closes the underside passages. Each strip adds **75 mm** to a run. The 12 mm tongue fits under the next piece. The loose strip measures 30 × 87 × 9 mm.

[Dimensioned sheet (PDF)](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/contact_sheet.pdf) · [PNG](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/contact_sheet.png) · [Blender scene](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/working.blend)

[![Generated CAD with illustrative leads and ties](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/render.png)](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/render.png)

[![Generated CAD, angled and top views](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/studio.png)](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/studio.png)

## Details

Measure along the centreline from the square socket end. The 3MF places the strip at 0° from the P1S Y axis. Use the same rotation for the single STL. Keep brims off.

| Feature | Centres from socket end (mm) | Size |
| --- | --- | --- |
| Joint screw | 6 | M3 × 8 mm countersunk into the preceding tongue |
| Board mounts | 32.5, 62.5 | M3 countersunk, length to suit board |
| Tie passages | 17.5, 47.5 | 6.4 mm wide × 3 mm high |

Both rows have 30 mm pitch on each strip. Across a seam between identical strips the ties are 45 mm apart and the board screws are 45 mm apart.

### Recessed tie seat

The 1.6 mm recesses on both sides guide a 4.8 × 1.5 mm band around 2.5 mm radii. When seated, the band sits 0.1 mm inside each side face. Keep the locking head above the wires. [Section drawing (PDF)](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/tie_section.pdf)

[![Section through the recessed tie and bridge](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/tie_section.png)](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/tie_section.png)

### Printing a stack

[Stack of 5 (3MF)](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/3dpr_layered.3mf) · [Editable wrapper](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/3dpr_layered.scad) · [Rebuild script](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/make_layered.bat) · [Geometry only (STL)](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/3dpr_layered.stl)

Print flat with supports off. Use slot 2 for teal PLA and slot 4 for black PETG. The 3MF alternates whole 9 mm parts to a total height of 45 mm. Each upper puzzle tongue starts over a 3.8 mm gap, which can trigger a floating cantilever warning. Try two copies first. After cooling, separate the parts, check the tongues for sag and feed a 4.8 × 1.5 mm trial tie against a flat board.

For a one-off quantity, edit `copies` in `3dpr_layered.scad` and run `make_layered.bat` from this repository. To change the default, edit `stack_copies` in the source definition and rebuild.

[Design and build notes](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/README_AI.md) · [Canonical folder](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/) · [Browse by width](../../../../)

## Parts

[Full print project](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/working.3mf) · [Print STL](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/3dpr.stl) · [OpenSCAD](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/3dpr.scad) · [Piece manifest](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/pieces.json)

| Printed piece | Name | Plate | Alpha | Files |
| --- | --- | ---: | --- | --- |
| [<img src="../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/part_1/3dpr.png" alt="Zip-tie strip" width="112">](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/part_1/) | [Zip-tie strip](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/part_1/) | 1 | [4af6pz_1](https://oom.lt/a/4af6pz_1) | [STL](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/part_1/3dpr.stl) · [SCAD](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/part_1/3dpr.scad) |

### Print plates

Bambu Lab P1S · 0.4 mm nozzle · PLA

**[working.3mf](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/working.3mf)**

| Plate | Design | Pieces | Print notes |
| --- | --- | --- | --- |
| 1 | Zip-tie strip (30 mm wide, 9 mm high, 75 mm installed) | 1 | Print flat without a brim. Check the rounded tie recesses, bridges and socket. |

[Plate details (YAML)](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/plates.yaml)

## Assembly

[Zip-tie strip](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/part_1/) [4af6pz_1](https://oom.lt/a/4af6pz_1)

1. Print two copies of the [strip](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/part_1/) to test the joint. Check that the socket drops over the tongue and resists a lengthwise pull.
2. Seat one M3 hex nut in the underside of the first tongue. Lower the next socket over it. Start one M3 × 8 mm countersunk screw from above while holding the nut in place.
3. Fasten each strip through its 2 board mounts. Leave the first unpaired socket hole empty.
4. Feed the ties, lay the wires on top and close the ties.

Complete installations · [Zip-tie tee / 25 mm covers](../../../../../../../../installation/zip-25/README.md) · [Zip-tie tee / 45 mm covers](../../../../../../../../installation/zip-45/README.md)
<!-- oomp:readme:end -->
