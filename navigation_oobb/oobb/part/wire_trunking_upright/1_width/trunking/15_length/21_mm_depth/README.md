# Straight run (15 mm wide, 21 mm high, 225 mm long)

AI-generated images and instructions. Errors possible.

## Summary

A straight channel with one cable-entry position in the last 15 mm and a full-length snap lid.

![Production geometry, angled and top views](../../../../../../../../parts/oobb_part_wire_trunking_upright_1_width_15_height_21_mm_depth/studio.png)

## Details

Full OOMP ID `oobb_part_wire_trunking_upright_1_width_15_height_21_mm_depth`. [Canonical folder](../../../../../../../../parts/oobb_part_wire_trunking_upright_1_width_15_height_21_mm_depth/) · [Browse trunking](../../../../)

Stand the base on its full-wall end. Print the 7.5 mm-deep lid roof down. The mounting footprint is 15 mm wide at each port and the open rim is 21 mm high.

<details>
<summary>Populated part definition</summary>

```yaml
depth: 21
height: 15
oobb_details:
  depth: 21
  height: 15
  oobb_type: trunking_upright
  puzzle_joint: false
  run_scad: true
  run_solidcraft: false
  scad_companions: &id001
  - cap
  - screw_joiner
  scad_shared_recipes: &id002
    screw_joiner: get_trunking_screw_joiner
  taxonomy_1: oobb
  taxonomy_2: part
  taxonomy_3: wire_trunking_upright
  taxonomy_4: 1_width
  taxonomy_5: 15_height
  taxonomy_6: 21_mm_depth
  trunking_kind: upright_run
  width: 1
oobb_type: trunking_upright
puzzle_joint: false
scad_companions: *id001
scad_shared_recipes: *id002
taxonomy_1: oobb
taxonomy_10: ''
taxonomy_11: ''
taxonomy_12: ''
taxonomy_13: ''
taxonomy_14: ''
taxonomy_15: ''
taxonomy_2: part
taxonomy_3: wire_trunking_upright
taxonomy_4: 1_width
taxonomy_5: 15_height
taxonomy_6: 21_mm_depth
taxonomy_7: ''
taxonomy_8: ''
taxonomy_9: ''
trunking_kind: upright_run
width: 1
```

[Full materialized metadata](../../../../../../../../parts/oobb_part_wire_trunking_upright_1_width_15_height_21_mm_depth/working.yaml)
</details>

## Parts

One [base](../../../../../../../../parts/oobb_part_wire_trunking_upright_1_width_15_height_21_mm_depth/3dpr_base.stl), one [lid](../../../../../../../../parts/oobb_part_wire_trunking_upright_1_width_15_height_21_mm_depth/3dpr_cap.stl) and one [M3 screw joiner](../../../../../../../../parts/oobb_part_wire_trunking_upright_1_width_15_height_21_mm_depth/3dpr_screw_joiner.stl). [Combined print STL](3dpr.stl) · [Editable OpenSCAD model](../../../../../../../../parts/oobb_part_wire_trunking_upright_1_width_15_height_21_mm_depth/3dpr.scad)

### Print plates

Bambu Lab P1S · 0.4 mm nozzle · PLA

**[working.3mf](../../../../../../../../parts/oobb_part_wire_trunking_upright_1_width_15_height_21_mm_depth/working.3mf)**

| Plate | Design | Pieces | Print notes |
| --- | --- | --- | --- |
| 1 | Straight run (15 mm wide, 21 mm high, 225 mm long) | 3 | Stand the base on its full-wall end. Print the lid roof down and the screw joiner countersinks down. |

[Plate details (YAML)](../../../../../../../../parts/oobb_part_wire_trunking_upright_1_width_15_height_21_mm_depth/plates.yaml)

## Assembly

Butt the flat ends together. Route the wires and snap the lids on after securing each seam. To secure a seam with screws, insert an M3 nut from below into each facing centreline pad before mounting. Seat the screw joiner over the pads, skirt down, and tighten two M3 countersunk screws from above.
