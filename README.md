# OOBB slotted wire trunking

AI-generated images and instructions. Errors possible.

## Summary

This open-slotted wire trunking carries a cable bundle along a mounting surface, around corners and out to individual devices. Lay the wires in from above, bring branches out through the side slots and press the lids over the rim. A bend turns the bundle through 90°. Tees and crosses split it into separate runs.

[Base-down runs](#base-down-straight-runs) · [Upright runs](#upright-straight-runs) · [3D print downloads for all widths](#3d-print)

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
| [1 OOBB unit](navigation_oobb/oobb/part/wire_trunking_upright/1_width/) | 15 mm | 21 or 27 mm | Two 15 mm family keys and an M3 screw joiner |
| [1.5 OOBB units](navigation_oobb/oobb/part/wire_trunking_upright/1_5_width/) | 22.5 mm | 27 mm | Two 22.5 mm family keys and an M3 screw joiner |
| [3 OOBB units](navigation_oobb/oobb/part/wire_trunking_upright/3_width/) | 45 mm | 27 mm | Two floor keys and an M3 screw joiner |

### Mounting and joining

Straight runs, sideways bends, tees and crosses have plain M6 mounting holes through the flat 1.6 mm floor. The printed diameter is 6.5 mm. The screw head sits above the floor. The centre pads at the seams still take M3 nuts for the screw joiner.

On 15 mm runs, check the head and driver clearance before assembly. The snap lips narrow the top opening. Feed the screw head through a side slot or an open end before joining sections if it cannot pass between the lips.

Use the two keys supplied with the matching width. The 15 mm and 22.5 mm families now have longer, thicker keys and matching sockets. They install from below and sit flush with the mounting surface. Earlier narrow sockets will not accept these keys. Use the M3 joiner when connecting to an older section.

| Channel width | Key length | Maximum width including detents | Thickness |
| --- | --- | --- | --- |
| 15 mm | 14.24 mm | 2.87 mm | 2.4 mm |
| 22.5 mm | 14.8 mm | 5.52 mm | 2.4 mm |
| 45 mm | 18.3 mm | 9.7 mm | 2.2 mm |

### Base-down straight runs

Print the floor against the bed and the lid roof down, with supports off. The vertical walls are 1.23 mm thick (three nominal 0.41 mm lines). Only the latch area angles inward. Two extra lines reinforce the sill under each opening and extend 5 mm into the adjacent walls. Both versions use the existing snap lid, floor keys and M3 screw joiner.

| Slot spacing | Solid wall then vertical opening | Lengths | Openings per side |
| --- | --- | --- | --- |
| Every 3 units (45 mm) | 30 mm then 15 mm | 90, 180, 225 mm | 2, 4, 5 |
| Every 2 units (30 mm) | 15 mm then 15 mm | 90, 180, 240 mm | 3, 6, 8 |

Each run ends with a full opening. Join runs of the same pitch to keep the spacing continuous across the seam.

| 90 mm sample with two openings per side | 90 mm sample with three openings per side |
| --- | --- |
| [![45 mm pitch](parts/oobb_part_wire_trunking_base_down_3_width_6_height_27_mm_depth_3_pitch/studio.png)](parts/oobb_part_wire_trunking_base_down_3_width_6_height_27_mm_depth_3_pitch/) | [![30 mm pitch](parts/oobb_part_wire_trunking_base_down_3_width_6_height_27_mm_depth_2_pitch/studio.png)](parts/oobb_part_wire_trunking_base_down_3_width_6_height_27_mm_depth_2_pitch/) |
| [Download 45 mm pitch 3MF](parts/oobb_part_wire_trunking_base_down_3_width_6_height_27_mm_depth_3_pitch/working.3mf) | [Download 30 mm pitch 3MF](parts/oobb_part_wire_trunking_base_down_3_width_6_height_27_mm_depth_2_pitch/working.3mf) |

### Upright straight runs

| Straight length | Installed length | Cable entries per side |
| --- | --- | --- |
| 5 units | 75 mm | 1 |
| 10 units | 150 mm | 2 |
| 15 units | 225 mm | 3 |

Print these bases upright on their full-wall end. Every five units repeat 60 mm of wall and a 15 mm opening above a 7.5 mm sill. Interior slots lean at 45° and the terminal slot is vertical. Two additional 0.41 mm wall lines reinforce each low sill. They overlap the neighbouring fingers by 5 mm, including across a straight-to-straight seam.

### Lids and fittings

The 15 mm-wide straight lid is 7.5 mm deep. With the lid fitted, the terminal slot has 7.6 mm of vertical clearance above the sill on the 21 mm channel and 13.6 mm on the 27 mm channel. The 22.5 and 45 mm-wide straight lids are 10.5 mm deep. Each lid sits flush with its base width. Its ridge seats against the 45° locking face of the finger. The sloping top of the tooth guides the finger inward as the lid is pressed on. Tee and cross lids have two rounded relief cuts per port. Their straight latch tabs flex independently of the corner skirts. Their lids overlap the neighbouring straight lids by 3 mm. [Annotated upright snap interface](presentation/trunking-cap-interface.svg)

## Parts

The one-piece end cap adds 12.86 mm beyond the seam on 15 mm-wide runs, 11.01 mm on 22.5 mm-wide runs and 10.97 mm on 45 mm-wide runs. Its front lip overlaps the straight lid by 3 mm. The roof has an access hole for the end screw.

[Browse trunking designs, dimensions and individual manufacturing files](navigation_oobb/oobb/part/wire_trunking_upright/).

## 3D Print

Choose a print folder by width. Each folder lists the plates in printing order and links to the editable Bambu Studio projects. Each plate holds two loose puzzle keys and a countersunk M3 screw joiner. Runs and junctions have a separate base and lid. The short end cap prints as one piece with its roof and overlap lip on the bed.

| Print collection | Designs | Editable Bambu Studio downloads |
| --- | ---: | --- |
| [All widths](output/main/) | 56 | [Plates 1–9](output/main/working.3mf) · [Plates 10–18](output/main/working_2.3mf) · [Plates 19–27](output/main/working_3.3mf) · [Plates 28–36](output/main/working_4.3mf) · [Plates 37–45](output/main/working_5.3mf) · [Plates 46–54](output/main/working_6.3mf) · [Plates 55–56](output/main/working_7.3mf) |
| [1 unit wide (15 mm)](output/1_width/) | 28 | [Plates 1–9](output/1_width/working.3mf) · [Plates 10–18](output/1_width/working_2.3mf) · [Plates 19–27](output/1_width/working_3.3mf) · [Plate 28](output/1_width/working_4.3mf) |
| [1.5 units wide (22.5 mm)](output/1_5_width/) | 14 | [Plates 1–9](output/1_5_width/working.3mf) · [Plates 10–14](output/1_5_width/working_2.3mf) |
| [3 units wide (45 mm)](output/3_width/) | 14 | [Plates 1–9](output/3_width/working.3mf) · [Plates 10–14](output/3_width/working_2.3mf) |

Each individual design folder also contains its single-plate 3MF and separate STLs.

## Assembly

1. Butt the floors together and press two loose puzzle keys into the sockets from below, one on each side of the seam. Print one pair of keys per seam in the matching width.
2. For a screwed seam, insert an M3 nut from below into each centreline pad before mounting the bases. Seat the screw joiner skirt down over the pads and tighten two countersunk M3 screws from above.
3. At a terminal, slide the adapter into the end cap before joining it to the run, install the keys from below and tighten the end screw through the access hole in the roof.
4. Mount the bases through the M6 clearance holes and lay in the wires. Slip the straight lid under any end lip and press it down. Snap the junction lids over the straight lids.

The published checks cover digital fit and slicing. Physical snap force depends on filament and printer tolerances.

To regenerate the catalogue, run `python action_make_all.py` with OOBB, OOMP, OpenSCAD and Blender installed. Run `python working_3mf.py --slice` for a release check in Bambu Studio. Edit the size declarations in `working_oomp_populate.py` and the snap and puzzle dimensions in `working_trunking_upright.py`.
