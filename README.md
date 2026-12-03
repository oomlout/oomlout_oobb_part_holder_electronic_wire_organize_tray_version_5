# OOBB slotted wire trunking

AI-generated images and instructions. Errors possible.

## Summary

Build a cable route from 45 mm-wide straight runs, rounded ends, 90° bends, tees and four-way crosses. One OOBB unit is 15 mm. The five-unit straight has 60 mm fingers and a 15 mm exit slot above a continuous 7.5 mm sill. Each channel is 27 mm high at the rim.

[![Production straight base, snap lid and puzzle key](parts/oobb_part_wire_trunking_upright_3_width_5_height_27_mm_depth/studio.png)](parts/oobb_part_wire_trunking_upright_3_width_5_height_27_mm_depth/)

This is an entirely AI-generated coding project. The printable files and editable recipes are provided as a starting point for modifications with your own AI tools.

## Details

Each straight finger flares out by 3 mm and carries a 2.25 mm barb. The 7.5 mm-deep lid draws each tip inward by a nominal 1.5 mm when seated. Fitting lids overlap the adjoining straight lid by 3 mm. The slot pattern and clip-over lids draw on [CEF open-slotted trunking](https://www.cef.co.uk/catalogue/products/4349444-25mm-x-25mm-open-slotted-trunking-grey-2m-length) and [RS PRO cable trunking](https://uk.rs-online.com/web/p/cable-trunking/8793713).

## Parts

[Browse trunking designs, dimensions and individual manufacturing files](navigation_oobb/oobb/part/wire_trunking_upright/).

## 3D Print

[Download the complete editable P1S project](output/main/working.3mf) or [browse its named plates and print notes](output/main/README.md). Each design also has its own one-plate project. Each plate supplies one base, one lid and one loose puzzle key.

## Assembly

1. Lay out the route. Lower each projecting tongue into the next recessed socket until the undersides are flush. The puzzle joint sits 11.25 mm off-centre.
2. Insert any required M3 nuts from below before fastening the mounting pads. Choose fasteners for the mounting surface.
3. Route the wires and press the lids onto the retaining rails. Follow the individual end-fitting instructions when closing a recessed run end.

The published checks cover digital fit and slicing. Physical snap force depends on filament and printer tolerances.

To regenerate the catalogue, run `python action_make_all.py` with OOBB, OOMP, OpenSCAD and Blender installed. Run `python working_3mf.py --slice` for a release check in Bambu Studio. Size declarations live in `working_oomp_populate.py`; snap and puzzle dimensions live in `working_trunking_upright.py`.
