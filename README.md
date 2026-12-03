# OOBB slotted wire trunking

AI-generated images and instructions. Errors possible.

## Summary

This open-slotted wire trunking carries a cable bundle along a mounting surface, around corners and out to individual devices. Lay the wires in from above, bring branches out through the side slots and press the lids over the rim. A bend turns the bundle through 90°. Tees and crosses split it into separate runs.

[3D print downloads for both widths](#3d-print)

### 15 mm trunking · servo and signal leads

Five 2 mm leads follow a bend into a tee. Three leads continue to the servo and two exit through the other branch. The exploded view shows how the screw joiners bridge the seams. [Editable Blender scene](presentation/wired-trunking-1w-21mm.blend)

#### Exploded parts

[![Narrow bases, raised lids and screw joiners](presentation/wired-trunking-1w-21mm-exploded.png)](presentation/wired-trunking-1w-21mm-exploded.png)

#### Assembled and wired

[![Signal wires and servo leads routed through the open channel](presentation/wired-trunking-1w-21mm.png)](presentation/wired-trunking-1w-21mm.png)

#### Capped

[![Narrow route with all six lids fitted and leads visible at the ends](presentation/wired-trunking-1w-21mm-capped.png)](presentation/wired-trunking-1w-21mm-capped.png)

### 45 mm trunking · power cables

Four 8.2 mm power cables enter the foot of a tee. A red and black pair leaves each side through a straight run and ends at a two-pole plug. The exploded view includes the loose puzzle key. [Editable Blender scene](presentation/wired-trunking.blend)

#### Exploded parts

[![Wide tee and straight bases with lids, joiners and puzzle key separated](presentation/wired-trunking-exploded.png)](presentation/wired-trunking-exploded.png)

#### Assembled and wired

[![Two pairs of heavy red and black cables routed through the open tee](presentation/wired-trunking.png)](presentation/wired-trunking.png)

#### Capped

[![Wide power cable route with every lid seated](presentation/wired-trunking-capped.png)](presentation/wired-trunking-capped.png)

The illustrations use the printable trunking meshes. Teal identifies straight bases and all lids. Black identifies bend, tee, cross and end-plate bodies. Yellow identifies loose screw joiners and puzzle keys. In either Blender file, frames 1, 2 and 3 show the exploded, wired and capped views respectively.

This is an entirely AI-generated coding project. The printable files and editable recipes are provided as a starting point for modifications with your own AI tools.

## Details

Choose a width before choosing a length. Each family includes a matching end plate, 90° bend, tee and cross.

| Family | Base width | Open rim height | Joint between sections |
| --- | --- | --- | --- |
| [1 OOBB unit](navigation_oobb/oobb/part/wire_trunking_upright/1_width/) | 15 mm | 21 mm | Flat ends with a countersunk M3 screw joiner |
| [3 OOBB units](navigation_oobb/oobb/part/wire_trunking_upright/3_width/) | 45 mm | 27 mm | Offset puzzle joint and countersunk M3 screw joiner |

| Length in OOBB units | 2 | 3 | 4 | 5 | 7 | 9 | 11 | 15 | 16 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Installed length in mm | 30 | 45 | 60 | 75 | 105 | 135 | 165 | 225 | 240 |

Print straight bases upright on the full-wall end. The 16-unit narrow base stands 240 mm tall. The wide base stands 249.15 mm tall with its puzzle tongue. Both fit the supplied 250 mm P1S profile.

Every straight run has a single cable-entry position. Both side walls are continuous up to the last 15 mm, where the opening sits above a 7.5 mm sill. On the five-unit run, the full-height wall is 60 mm long.

Each straight finger flares out by 3 mm and carries a 2.25 mm barb. The 7.5 mm-deep lid draws each tip inward by a nominal 1.5 mm when seated. Fitting lids overlap the adjoining straight lid by 3 mm. The slot pattern and clip-over lids draw on [CEF open-slotted trunking](https://www.cef.co.uk/catalogue/products/4349444-25mm-x-25mm-open-slotted-trunking-grey-2m-length) and [RS PRO cable trunking](https://uk.rs-online.com/web/p/cable-trunking/8793713).

## Parts

[Browse trunking designs, dimensions and individual manufacturing files](navigation_oobb/oobb/part/wire_trunking_upright/).

## 3D Print

Choose a print folder by width. Each folder lists the plates in printing order and links to the editable Bambu Studio projects. Each plate holds one base, one snap lid and one M3 screw joiner. The 45 mm plates also include a loose puzzle key.

| Print collection | Designs | 3MF downloads |
| --- | ---: | --- |
| [All widths](output/main/) | 26 | [45 mm straights](output/main/working.3mf) · [15 mm straights](output/main/working_2.3mf) · [All fittings](output/main/working_3.3mf) |
| [3 units wide · 45 mm](output/3_width/) | 13 | [Nine straights](output/3_width/working.3mf) · [Four fittings](output/3_width/working_2.3mf) |
| [1 unit wide · 15 mm](output/1_width/) | 13 | [Nine straights](output/1_width/working.3mf) · [Four fittings](output/1_width/working_2.3mf) |

Each individual design folder also contains its single-plate 3MF and separate STLs.

## Assembly

1. Lay out the route. Butt the flat ends together on the 15 mm family. For the 45 mm family, lower each projecting tongue into the next recessed socket until the undersides are flush.
2. For a screwed seam, insert an M3 nut from below into each facing centreline pad before mounting the bases. Place the screw joiner over both pads, skirt down, and secure it from above with two M3 countersunk screws.
3. Route the wires and press the lids onto the retaining rails. Follow the individual end-fitting instructions when closing a recessed run end.

The published checks cover digital fit and slicing. Physical snap force depends on filament and printer tolerances.

To regenerate the catalogue, run `python action_make_all.py` with OOBB, OOMP, OpenSCAD and Blender installed. Run `python working_3mf.py --slice` for a release check in Bambu Studio. Edit the size declarations in `working_oomp_populate.py` and the snap and puzzle dimensions in `working_trunking_upright.py`.
