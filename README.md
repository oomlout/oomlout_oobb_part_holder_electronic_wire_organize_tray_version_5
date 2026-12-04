# OOBB slotted wire trunking

AI-generated images and instructions. Errors possible.

## Summary

This open-slotted wire trunking carries a cable bundle along a mounting surface, around corners and out to individual devices. Lay the wires in from above, bring branches out through the side slots and press the lids over the rim. A bend turns the bundle through 90°. Tees and crosses split it into separate runs.

[3D print downloads for both widths](#3d-print)

### 15 mm trunking · servo and signal leads

Five 1.6 mm leads follow a bend into a tee. All three outer runs have rounded end plates. Three leads exit a side slot to the servo and two leave through the opposite branch’s side slot. The exploded view shows how the screw joiners bridge the seams. [Editable Blender scene](presentation/wired-trunking-1w-21mm.blend)

#### Exploded parts

[![Narrow bases, raised lids and screw joiners](presentation/wired-trunking-1w-21mm-exploded.png)](presentation/wired-trunking-1w-21mm-exploded.png)

#### Assembled and wired

[![Signal wires and servo leads routed through the open channel](presentation/wired-trunking-1w-21mm.png)](presentation/wired-trunking-1w-21mm.png)

#### Capped

[![Capped servo route with rounded end plates and visible side-slot exits](presentation/wired-trunking-1w-21mm-capped.png)](presentation/wired-trunking-1w-21mm-capped.png)

### 45 mm trunking · power cables

Four 8.2 mm power cables enter through side slots in the feed run. The tee splits them into two red-and-black pairs. Each pair exits through side slots to a two-pole plug. End plates close all three runs. The exploded view shows the paired puzzle keys at each seam. [Editable Blender scene](presentation/wired-trunking.blend)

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
| [1 OOBB unit](navigation_oobb/oobb/part/wire_trunking_upright/1_width/) | 15 mm | 21 mm | Two compact floor keys and an M3 screw joiner |
| [3 OOBB units](navigation_oobb/oobb/part/wire_trunking_upright/3_width/) | 45 mm | 27 mm | Two floor keys and an M3 screw joiner |

| Straight length | Installed length | Cable entries per side |
| --- | --- | --- |
| 5 units | 75 mm | 1 |
| 10 units | 150 mm | 2 |
| 15 units | 225 mm | 3 |

Print straight bases upright on their full-wall end. Every five units repeat 60 mm of wall and a 15 mm opening above a 7.5 mm sill. Interior slots lean at 45° and the terminal slot is vertical.

The straight lid is 10.5 mm deep and sits flush with the base width. Its ridge seats against the 45° locking face of the 0.82 mm finger. The sloping top of the tooth guides the finger inward as the lid is pressed on. Fittings carry the same seated tooth profile around their rounded walls. Their lids overlap the neighbouring straight lids by 3 mm. [Annotated snap interface](presentation/trunking-cap-interface.svg)

## Parts

[Browse trunking designs, dimensions and individual manufacturing files](navigation_oobb/oobb/part/wire_trunking_upright/).

## 3D Print

Choose a print folder by width. Each folder lists the plates in printing order and links to the editable Bambu Studio projects. Each plate holds a base, snap lid, two loose puzzle keys and a countersunk M3 screw joiner.

| Print collection | Designs | Editable Bambu Studio downloads |
| --- | ---: | --- |
| [All widths](output/main/) | 14 | [Plates 1–9](output/main/working.3mf) · [Plates 10–14](output/main/working_2.3mf) |
| [3 units wide · 45 mm](output/3_width/) | 7 | [All seven plates](output/3_width/working.3mf) |
| [1 unit wide · 15 mm](output/1_width/) | 7 | [All seven plates](output/1_width/working.3mf) |

Each individual design folder also contains its single-plate 3MF and separate STLs.

## Assembly

1. Butt the floors together and press two loose puzzle keys into the sockets, one on each side of the seam. Print one pair of keys per seam in the matching width.
2. For a screwed seam, insert an M3 nut from below into each centreline pad before mounting the bases. Seat the screw joiner skirt down over the pads and tighten two countersunk M3 screws from above.
3. Lay in the wires. Snap the straight lids on first, then fit each junction or end lid over its neighbouring straight lids. At the end plate, align the two tabs with the open notches.

The published checks cover digital fit and slicing. Physical snap force depends on filament and printer tolerances.

To regenerate the catalogue, run `python action_make_all.py` with OOBB, OOMP, OpenSCAD and Blender installed. Run `python working_3mf.py --slice` for a release check in Bambu Studio. Edit the size declarations in `working_oomp_populate.py` and the snap and puzzle dimensions in `working_trunking_upright.py`.
