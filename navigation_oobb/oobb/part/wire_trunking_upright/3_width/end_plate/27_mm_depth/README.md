# Rounded end (45 mm wide, 27 mm high)

AI-generated images and instructions. Errors possible.

## Summary

A one-unit end plate with a rounded back, an open-front lid stop and a floor-through puzzle socket.

![Production geometry, angled and top views](../../../../../../../parts/oobb_part_wire_trunking_upright_end_plate_3_width_27_mm_depth/studio.png)

## Details

Full OOMP ID `oobb_part_wire_trunking_upright_end_plate_3_width_27_mm_depth`. [Canonical folder](../../../../../../../parts/oobb_part_wire_trunking_upright_end_plate_3_width_27_mm_depth/) · [Browse trunking](../../../)

Print the 15 mm end base floor down. Its lid overlaps the adjacent straight lid by 3 mm. The mounting footprint is 45 mm wide at each port and the open rim is 27 mm high.

<details>
<summary>Populated part definition</summary>

```yaml
depth: 27
oobb_details:
  depth: 27
  oobb_type: trunking_upright_end
  puzzle_joint: true
  run_scad: true
  run_solidcraft: false
  scad_companions: &id001
  - cap
  - link
  - screw_joiner
  scad_shared_recipes: &id002
    link: get_trunking_upright_link
    screw_joiner: get_trunking_screw_joiner
  taxonomy_1: oobb
  taxonomy_2: part
  taxonomy_3: wire_trunking_upright
  taxonomy_4: end_plate
  taxonomy_5: 3_width
  taxonomy_6: 27_mm_depth
  trunking_kind: upright_end
  width: 3
oobb_type: trunking_upright_end
puzzle_joint: true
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
taxonomy_4: end_plate
taxonomy_5: 3_width
taxonomy_6: 27_mm_depth
taxonomy_7: ''
taxonomy_8: ''
taxonomy_9: ''
trunking_kind: upright_end
width: 3
```

[Full materialized metadata](../../../../../../../parts/oobb_part_wire_trunking_upright_end_plate_3_width_27_mm_depth/working.yaml)
</details>

## Parts

One [base](../../../../../../../parts/oobb_part_wire_trunking_upright_end_plate_3_width_27_mm_depth/3dpr_base.stl), one [lid](../../../../../../../parts/oobb_part_wire_trunking_upright_end_plate_3_width_27_mm_depth/3dpr_cap.stl), one [puzzle key](../../../../../../../parts/oobb_part_wire_trunking_upright_end_plate_3_width_27_mm_depth/3dpr_link.stl) and one [M3 screw joiner](../../../../../../../parts/oobb_part_wire_trunking_upright_end_plate_3_width_27_mm_depth/3dpr_screw_joiner.stl). [Combined print STL](3dpr.stl) · [Editable OpenSCAD model](../../../../../../../parts/oobb_part_wire_trunking_upright_end_plate_3_width_27_mm_depth/3dpr.scad)

### Print plates

Bambu Lab P1S · 0.4 mm nozzle · PLA

**[working.3mf](../../../../../../../parts/oobb_part_wire_trunking_upright_end_plate_3_width_27_mm_depth/working.3mf)**

| Plate | Design | Pieces | Print notes |
| --- | --- | --- | --- |
| 1 | Rounded end (45 mm wide, 27 mm high) | 4 | Print the base floor down. Print the key flat. Print the lid roof down and the screw joiner countersinks down. |

[Plate details (YAML)](../../../../../../../parts/oobb_part_wire_trunking_upright_end_plate_3_width_27_mm_depth/plates.yaml)

## Assembly

For the tongue end, use the supplied base. For the recessed end, mirror the base across X or select `at_socket_end = true` in OpenSCAD, then insert the loose key. Align the lid tabs with the open mouth and press down. Each rear shoulder gives 0.5 mm of play. To secure a seam with screws, insert an M3 nut from below into each facing centreline pad before mounting. Seat the screw joiner over the pads, skirt down, and tighten two M3 countersunk screws from above.
