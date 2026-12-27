<!-- oomp:readme:start -->
# Base-down run (15 mm wide, 27 mm high, 240 mm long, 30 mm pitch)

<!-- workshop:start -->
[Print project](working.3mf) · [Print layout](3dpr.stl)

[Recreate this exact design](README_AI.md) · [Project overview](../../README.md)
<!-- workshop:end -->

AI-generated CAD images and instructions. Errors possible.

## Summary

A straight channel printed with the floor on the bed. The side walls are vertical up to the bevel below the snap tooth. Each side has 8 vertical slots at 30 mm centres. Each repeat has 15 mm of wall and a 15 mm opening. The 1.23 mm walls use three nominal 0.41 mm lines. The two extra wall lines follow the foot of each slot and extend 5 mm into its neighbouring walls. Plain 6.5 mm M6 clearance holes pass through the flat 1.6 mm floor. Use the 2.4 mm thick keys supplied for the 15 mm channel. They require the enlarged sockets.

[![Generated CAD, angled and top views](./studio.png)](./studio.png)

## Details

Print the base floor down with supports off. Print the 7.5 mm lid roof down. With the lid fitted, the terminal slot has 13.6 mm of vertical clearance above the sill. Check head and driver clearance between the snap lips. Feed the screw head through a side slot or open end before joining sections if needed.

[Design and build notes](./README_AI.md) · [Canonical folder](./) · [Browse by width](../../navigation_oobb/oobb/part/wire_trunking_upright/)

## Parts

[Full print project](./working.3mf) · [Print STL](3dpr.stl) · [OpenSCAD](./3dpr.scad) · [Piece manifest](./pieces.json)

| Printed piece | Name | Plate | Alpha | Files |
| --- | --- | ---: | --- | --- |
| [<img src="./part_1/3dpr.png" alt="Base" width="112">](./part_1/) | [Base](./part_1/) | 1 | [3rfpeb_1](https://oom.lt/a/3rfpeb_1) | [STL](./part_1/3dpr.stl) · [SCAD](./part_1/3dpr.scad) |
| [<img src="./part_2/3dpr.png" alt="Snap lid" width="112">](./part_2/) | [Snap lid](./part_2/) | 1 | [3rfpeb_2](https://oom.lt/a/3rfpeb_2) | [STL](./part_2/3dpr.stl) · [SCAD](./part_2/3dpr.scad) |
| [<img src="./part_3/3dpr.png" alt="Puzzle key 1" width="112">](./part_3/) | [Puzzle key 1](./part_3/) | 1 | [3rfpeb_3](https://oom.lt/a/3rfpeb_3) | [STL](./part_3/3dpr.stl) · [SCAD](./part_3/3dpr.scad) |
| [<img src="./part_4/3dpr.png" alt="Puzzle key 2" width="112">](./part_4/) | [Puzzle key 2](./part_4/) | 1 | [3rfpeb_4](https://oom.lt/a/3rfpeb_4) | [STL](./part_4/3dpr.stl) · [SCAD](./part_4/3dpr.scad) |
| [<img src="./part_5/3dpr.png" alt="M3 screw joiner" width="112">](./part_5/) | [M3 screw joiner](./part_5/) | 1 | [3rfpeb_5](https://oom.lt/a/3rfpeb_5) | [STL](./part_5/3dpr.stl) · [SCAD](./part_5/3dpr.scad) |

### Print plates

Bambu Lab P1S · 0.4 mm nozzle · PLA

**[working.3mf](working.3mf)**

| Plate | Design | Pieces | Print notes |
| --- | --- | --- | --- |
| 1 | Base-down run (15 mm wide, 27 mm high, 240 mm long, 30 mm pitch) | 5 | Print the base floor down. Print the lid roof down. The slots are vertical. Supports are disabled on this plate. Print both keys flat and install one on each side of the seam. Print the screw joiner countersinks down. |

[Plate details (YAML)](plates.yaml)

## Assembly

[Base](./part_1/) [3rfpeb_1](https://oom.lt/a/3rfpeb_1) · [Snap lid](./part_2/) [3rfpeb_2](https://oom.lt/a/3rfpeb_2) · [Puzzle key 1](./part_3/) [3rfpeb_3](https://oom.lt/a/3rfpeb_3) · [Puzzle key 2](./part_4/) [3rfpeb_4](https://oom.lt/a/3rfpeb_4) · [M3 screw joiner](./part_5/) [3rfpeb_5](https://oom.lt/a/3rfpeb_5)

Butt the floors together and press the two keys in from below, one on each side of the seam. Insert an M3 nut from below into each facing pad, seat the adapter skirt down and tighten the two countersunk screws from above. Fasten the base through the M6 floor mounting holes. Lay in the wires and press on the lid.
<!-- oomp:readme:end -->
