# OOBB slotted wire trunking

AI-generated images and instructions. Errors possible.

## Summary

This open-slotted wire trunking carries a cable bundle along a mounting surface, around corners and out to individual devices. Lay the wires in from above, bring branches out through the side slots and press the lids over the rim. A bend turns the bundle through 90°. Tees and crosses split it into separate runs.

[![Servo leads routed through open teal trunking, a 90° bend and a tee with a covered branch](presentation/wired-trunking.png)](presentation/wired-trunking.png)

In the illustration, five wires follow the straight trunking around a 90° bend. At the tee, three leads turn toward the servo and two follow the covered branch. The scene uses the printable trunking meshes. [Download the editable Blender scene](presentation/wired-trunking.blend).

This is an entirely AI-generated coding project. The printable files and editable recipes are provided as a starting point for modifications with your own AI tools.

## Details

The channel is 3 OOBB units (45 mm) wide and 27 mm high. Each straight length fits the same end plate, bend, tee and cross.

| Length in OOBB units | 2 | 3 | 4 | 5 | 7 | 9 | 11 | 15 | 16 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Installed length in mm | 30 | 45 | 60 | 75 | 105 | 135 | 165 | 225 | 240 |

The straight base prints standing on its socket end. The integral tongue adds 9.15 mm to the print height. The 16-unit run reaches 249.15 mm in the supplied 250 mm P1S profile. An additional whole unit would need 264.15 mm, exceeding even the printer’s nominal 256 mm build height. [Bambu Lab P1S specifications](https://cdn1.bambulab.com/documentation/quick-start-2024-01-17/Quick-Start-P1S_en.pdf#page=13).

Every straight run has a single cable-entry position at the tongue end. Both side walls are continuous up to the last 15 mm, where the opening sits above a 7.5 mm sill. On the five-unit run, the full-height wall is 60 mm long.

Each straight finger flares out by 3 mm and carries a 2.25 mm barb. The 7.5 mm-deep lid draws each tip inward by a nominal 1.5 mm when seated. Fitting lids overlap the adjoining straight lid by 3 mm. The slot pattern and clip-over lids draw on [CEF open-slotted trunking](https://www.cef.co.uk/catalogue/products/4349444-25mm-x-25mm-open-slotted-trunking-grey-2m-length) and [RS PRO cable trunking](https://uk.rs-online.com/web/p/cable-trunking/8793713).

## Parts

[Browse trunking designs, dimensions and individual manufacturing files](navigation_oobb/oobb/part/wire_trunking_upright/).

## 3D Print

The P1S collection contains 13 named plates in two editable projects. Each plate supplies a base, a snap lid, a loose puzzle key and a low-profile M3 screw joiner. Each design folder also has its own single-plate download and a separate STL for each piece.

- [Straight trunking, nine lengths](output/main/working.3mf)
- [End, bend, tee and cross](output/main/working_2.3mf)
- [All plates, print notes and slice records](output/main/README.md)

## Assembly

1. Lay out the route. Lower each projecting tongue into the next recessed socket until the undersides are flush. The puzzle joint sits 11.25 mm off-centre.
2. For a screwed seam, insert an M3 nut from below into each facing centreline pad before mounting the bases. Place the screw joiner over both pads, skirt down, and secure it from above with two M3 countersunk screws.
3. Route the wires and press the lids onto the retaining rails. Follow the individual end-fitting instructions when closing a recessed run end.

The published checks cover digital fit and slicing. Physical snap force depends on filament and printer tolerances.

To regenerate the catalogue, run `python action_make_all.py` with OOBB, OOMP, OpenSCAD and Blender installed. Run `python working_3mf.py --slice` for a release check in Bambu Studio. Edit the size declarations in `working_oomp_populate.py` and the snap and puzzle dimensions in `working_trunking_upright.py`.
