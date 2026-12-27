<!-- oomp:readme:start -->
# Zip-tie T junction (30 mm wide, 9 mm high)

AI-generated CAD images and instructions. Errors possible.

## Summary

Route cables from one incoming socket to 2 outgoing tongues. Each arm mates with the 30 mm zip-tie strip. The board closes the underside passages.

[Dimensioned sheet (PDF)](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/contact_sheet.pdf) · [PNG](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/contact_sheet.png) · [Blender scene](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/working.blend)

[![Generated CAD with illustrative leads and ties](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/render.png)](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/render.png)

[![Generated CAD, angled and top views](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/studio.png)](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/studio.png)

## Details

The hub centre is 37.5 mm from each seam. All arms are 30 mm wide and 9 mm deep. Each arm has a 6.4 × 3 mm tie passage centred 17.5 mm from its seam. Use one central M3 board screw and 3 ties.

### Recessed tie seat

The 1.6 mm recesses on both sides guide a 4.8 × 1.5 mm band around 2.5 mm radii. When seated, the band sits 0.1 mm inside each side face. Keep the locking head above the wires. [Section drawing (PDF)](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/tie_section.pdf)

[![Section through the recessed tie and bridge](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/tie_section.png)](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/tie_section.png)

### Printing a stack

[Stack of 5 (3MF)](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/3dpr_layered.3mf) · [Editable wrapper](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/3dpr_layered.scad) · [Rebuild script](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/make_layered.bat) · [Geometry only (STL)](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/3dpr_layered.stl)

Print flat with supports off. Use slot 2 for teal PLA and slot 4 for black PETG. The 3MF alternates whole 9 mm parts to a total height of 45 mm. Each upper puzzle tongue starts over a 3.8 mm gap, which can trigger a floating cantilever warning. Try two copies first. After cooling, separate the parts, check the tongues for sag and feed a 4.8 × 1.5 mm trial tie against a flat board.

For a one-off quantity, edit `copies` in `3dpr_layered.scad` and run `make_layered.bat` from this repository. To change the default, edit `stack_copies` in the source definition and rebuild.

[Design and build notes](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/README_AI.md) · [Canonical folder](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/) · [Browse by width](../../../../)

## Parts

[Full print project](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/working.3mf) · [Print STL](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/3dpr.stl) · [OpenSCAD](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/3dpr.scad) · [Piece manifest](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/pieces.json)

| Printed piece | Name | Plate | Alpha | Files |
| --- | --- | ---: | --- | --- |
| [<img src="../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/part_1/3dpr.png" alt="Zip-tie T junction" width="112">](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/part_1/) | [Zip-tie T junction](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/part_1/) | 1 | [6tdwhm_1](https://oom.lt/a/6tdwhm_1) | [STL](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/part_1/3dpr.stl) · [SCAD](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/part_1/3dpr.scad) |

### Print plates

Bambu Lab P1S · 0.4 mm nozzle · PLA

**[working.3mf](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/working.3mf)**

| Plate | Design | Pieces | Print notes |
| --- | --- | --- | --- |
| 1 | Zip-tie T junction (30 mm wide, 9 mm high) | 1 | Print flat without a brim. Check the rounded tie recesses, bridges and socket. |

[Plate details (YAML)](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/plates.yaml)

## Assembly

[Zip-tie T junction](../../../../../../../../parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/part_1/) [6tdwhm_1](https://oom.lt/a/6tdwhm_1)

1. Seat an M3 nut under the incoming strip's tongue. Lower the fitting onto it, keeping the socket underneath.
2. Fit a nut under each outgoing tongue and lower the next strip over it. Secure each connected seam with one M3 × 8 mm countersunk screw from above.
3. Secure the centre hole to the board. Feed one tie through each arm before routing the leads.

Complete installations · [Zip-tie tee / 25 mm covers](../../../../../../../../installation/zip-25/README.md) · [Zip-tie tee / 45 mm covers](../../../../../../../../installation/zip-45/README.md)
<!-- oomp:readme:end -->
