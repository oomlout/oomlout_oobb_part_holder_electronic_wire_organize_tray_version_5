# OOBB slotted wire trunking

AI-generated images and instructions. Errors possible.

## Summary

This open-slotted wire trunking carries a cable bundle along a mounting surface, around corners and out to individual devices. Lay the wires in from above, bring branches out through the side slots and press the lids over the rim. A bend turns the bundle through 90°. Tees and crosses split it into separate runs.

[3D print downloads for all widths](#3d-print)

### 15 mm trunking · servo and signal leads

Five 1.6 mm leads follow a bend into a tee. All three outer runs have rounded end plates. Three leads exit a side slot to the servo and two leave through the opposite branch’s side slot. The exploded view shows how the screw joiners bridge the seams. [Editable Blender scene](presentation/wired-trunking-1w-21mm.blend)

#### Exploded parts

[![Narrow bases, raised lids and screw joiners](presentation/wired-trunking-1w-21mm-exploded.png)](presentation/wired-trunking-1w-21mm-exploded.png)

#### Assembled and wired

[![Signal wires and servo leads routed through the open channel](presentation/wired-trunking-1w-21mm.png)](presentation/wired-trunking-1w-21mm.png)

#### Capped

[![Capped servo route with rounded end plates and visible side-slot exits](presentation/wired-trunking-1w-21mm-capped.png)](presentation/wired-trunking-1w-21mm-capped.png)

### 27 mm-deep signal trunking

| Channel width | Exploded parts | Assembled and wired | Capped | Editable scene |
| --- | --- | --- | --- | --- |
| 15 mm | [Exploded](presentation/wired-trunking-1w-27mm-exploded.png) | [Wired](presentation/wired-trunking-1w-27mm.png) | [Capped](presentation/wired-trunking-1w-27mm-capped.png) | [Blender](presentation/wired-trunking-1w-27mm.blend) |
| 22.5 mm | [Exploded](presentation/wired-trunking-1.5w-27mm-exploded.png) | [Wired](presentation/wired-trunking-1.5w-27mm.png) | [Capped](presentation/wired-trunking-1.5w-27mm-capped.png) | [Blender](presentation/wired-trunking-1.5w-27mm.blend) |

### 45 mm trunking · power cables

Four 8.2 mm power cables enter through side slots in the feed run. The tee splits them into two red-and-black pairs. Each pair exits through side slots to a two-pole plug. End plates close all three runs. The exploded view shows the paired puzzle keys at each seam. [Editable Blender scene](presentation/wired-trunking.blend)

#### Exploded parts

[![Wide tee and straight bases with lids, joiners and puzzle key separated](presentation/wired-trunking-exploded.png)](presentation/wired-trunking-exploded.png)

#### Assembled and wired

[![Two pairs of heavy red and black cables routed through the open tee](presentation/wired-trunking.png)](presentation/wired-trunking.png)

#### Capped

[![Wide power cable route with every lid seated](presentation/wired-trunking-capped.png)](presentation/wired-trunking-capped.png)

The illustrations use the printable trunking meshes. Teal identifies straight bases and all lids. Black identifies bend, tee, cross and end-plate bodies. Yellow identifies loose screw joiners and puzzle keys. In each Blender file, frames 1, 2 and 3 show the exploded, wired and capped views respectively.

This is an entirely AI-generated coding project. The printable files and editable recipes are provided as a starting point for modifications with your own AI tools.

## Details

Choose a width and depth before choosing a length. Each family includes a matching end plate, a sideways 90° bend, an upward 90° bend, a tee and a cross. The square upward bend connects a horizontal run to a vertical run. Its two ports take the same puzzle keys and M3 screw joiner as a straight seam.

| Family | Base width | Open rim height | Joint between sections |
| --- | --- | --- | --- |
| [1 OOBB unit](navigation_oobb/oobb/part/wire_trunking_upright/1_width/) | 15 mm | 21 or 27 mm | Two compact floor keys and an M3 screw joiner |
| [1.5 OOBB units](navigation_oobb/oobb/part/wire_trunking_upright/1_5_width/) | 22.5 mm | 27 mm | Two compact floor keys and an M3 screw joiner |
| [3 OOBB units](navigation_oobb/oobb/part/wire_trunking_upright/3_width/) | 45 mm | 27 mm | Two floor keys and an M3 screw joiner |

| Straight length | Installed length | Cable entries per side |
| --- | --- | --- |
| 5 units | 75 mm | 1 |
| 10 units | 150 mm | 2 |
| 15 units | 225 mm | 3 |

Print straight bases upright on their full-wall end. Every five units repeat 60 mm of wall and a 15 mm opening above a 7.5 mm sill. Interior slots lean at 45° and the terminal slot is vertical. Two additional 0.41 mm wall lines reinforce each low sill. They overlap the neighbouring fingers by 5 mm, including across a straight-to-straight seam.

The 15 mm-wide straight lid is 7.5 mm deep. With the lid fitted, the terminal slot has 7.6 mm of vertical clearance above the sill on the 21 mm channel and 13.6 mm on the 27 mm channel. The 22.5 and 45 mm-wide straight lids are 10.5 mm deep. Each lid sits flush with its base width. Its ridge seats against the 45° locking face of the 0.82 mm finger. The sloping top of the tooth guides the finger inward as the lid is pressed on. Tee and cross lids have two rounded relief cuts per port. Their straight latch tabs flex independently of the corner skirts. Their lids overlap the neighbouring straight lids by 3 mm. [Annotated snap interface](presentation/trunking-cap-interface.svg)

## Parts

The one-piece end cap adds 12.86 mm beyond the seam on 15 mm-wide runs, 11.01 mm on 22.5 mm-wide runs and 10.97 mm on 45 mm-wide runs. Its front lip overlaps the straight lid by 3 mm. The roof has an access hole for the end screw.

[Browse trunking designs, dimensions and individual manufacturing files](navigation_oobb/oobb/part/wire_trunking_upright/).

## 3D Print

Choose a print folder by width. Each folder lists the plates in printing order and links to the editable Bambu Studio projects. Each plate holds two loose puzzle keys and a countersunk M3 screw joiner. Runs and junctions have a separate base and lid. The short end cap prints as one piece with its roof and overlap lip on the bed.

| Print collection | Designs | Editable Bambu Studio downloads |
| --- | ---: | --- |
| [All widths](output/main/) | 32 | [Plates 1–9](output/main/working.3mf) · [Plates 10–18](output/main/working_2.3mf) · [Plates 19–27](output/main/working_3.3mf) · [Plates 28–32](output/main/working_4.3mf) |
| [1 unit wide (15 mm)](output/1_width/) | 16 | [Plates 1–9](output/1_width/working.3mf) · [Plates 10–16](output/1_width/working_2.3mf) |
| [1.5 units wide (22.5 mm)](output/1_5_width/) | 8 | [Plates 1–8](output/1_5_width/working.3mf) |
| [3 units wide (45 mm)](output/3_width/) | 8 | [Plates 1–8](output/3_width/working.3mf) |

Each individual design folder also contains its single-plate 3MF and separate STLs.

## Assembly

1. Butt the floors together and press two loose puzzle keys into the sockets, one on each side of the seam. Print one pair of keys per seam in the matching width.
2. For a screwed seam, insert an M3 nut from below into each centreline pad before mounting the bases. Seat the screw joiner skirt down over the pads and tighten two countersunk M3 screws from above.
3. Lay in the wires. Snap the straight lids on first, then snap the junction lids over them. At a terminal, slide the adapter into the end cap before joining it to the run, install the keys from below and tighten the end screw through the access hole in the roof. Slip the straight lid under the end lip.

The published checks cover digital fit and slicing. Physical snap force depends on filament and printer tolerances.

To regenerate the catalogue, run `python action_make_all.py` with OOBB, OOMP, OpenSCAD and Blender installed. Run `python working_3mf.py --slice` for a release check in Bambu Studio. Edit the size declarations in `working_oomp_populate.py` and the snap and puzzle dimensions in `working_trunking_upright.py`.
