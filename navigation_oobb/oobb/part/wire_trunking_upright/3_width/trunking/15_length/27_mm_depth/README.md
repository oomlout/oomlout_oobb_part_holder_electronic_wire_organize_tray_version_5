# Straight run (45 mm wide, 27 mm high, 225 mm long)

AI-generated images and instructions. Errors possible.

## Summary

A straight channel with outward-flared walls, a full-length clip-over lid and one cable-entry position in the last 15 mm at the puzzle tongue.

![Production geometry, angled and top views](../../../../../../../../parts/oobb_part_wire_trunking_upright_3_width_15_height_27_mm_depth/studio.png)

## Details

Full OOMP ID `oobb_part_wire_trunking_upright_3_width_15_height_27_mm_depth`. [Canonical folder](../../../../../../../../parts/oobb_part_wire_trunking_upright_3_width_15_height_27_mm_depth/) · [Browse trunking](../../../../)

Stand the base on its recessed socket end. The tongue prints last. Print the 7.5 mm-deep lid roof down. The mounting footprint is 45 mm wide at each port and the open rim is 27 mm high.

<details>
<summary>Populated part definition</summary>

```yaml
depth: 27
height: 15
oobb_details:
  depth: 27
  height: 15
  oobb_type: trunking_upright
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
  taxonomy_4: 3_width
  taxonomy_5: 15_height
  taxonomy_6: 27_mm_depth
  trunking_kind: upright_run
  width: 3
oobb_type: trunking_upright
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
taxonomy_4: 3_width
taxonomy_5: 15_height
taxonomy_6: 27_mm_depth
taxonomy_7: ''
taxonomy_8: ''
taxonomy_9: ''
trunking_kind: upright_run
width: 3
```

[Full materialized metadata](../../../../../../../../parts/oobb_part_wire_trunking_upright_3_width_15_height_27_mm_depth/working.yaml)
</details>

## Parts

One [base](../../../../../../../../parts/oobb_part_wire_trunking_upright_3_width_15_height_27_mm_depth/3dpr_base.stl), one [lid](../../../../../../../../parts/oobb_part_wire_trunking_upright_3_width_15_height_27_mm_depth/3dpr_cap.stl), one [puzzle key](../../../../../../../../parts/oobb_part_wire_trunking_upright_3_width_15_height_27_mm_depth/3dpr_link.stl) and one [M3 screw joiner](../../../../../../../../parts/oobb_part_wire_trunking_upright_3_width_15_height_27_mm_depth/3dpr_screw_joiner.stl). [Combined print STL](3dpr.stl) · [Editable OpenSCAD model](../../../../../../../../parts/oobb_part_wire_trunking_upright_3_width_15_height_27_mm_depth/3dpr.scad)

### Print plates

Bambu Lab P1S · 0.4 mm nozzle · PLA

**[working.3mf](../../../../../../../../parts/oobb_part_wire_trunking_upright_3_width_15_height_27_mm_depth/working.3mf)**

| Plate | Design | Pieces | Print notes |
| --- | --- | --- | --- |
| 1 | Straight run (45 mm wide, 27 mm high, 225 mm long) | 4 | Stand the base on its full-wall end. Print the key flat. Print the lid roof down and the screw joiner countersinks down. |

[Plate details (YAML)](../../../../../../../../parts/oobb_part_wire_trunking_upright_3_width_15_height_27_mm_depth/plates.yaml)

## Assembly

Lower the tongue into the next floor socket. Use the loose key when joining two matching recessed ends. Fasten the base, route the wires and press the lid along both edges. To secure a seam with screws, insert an M3 nut from below into each facing centreline pad before mounting. Seat the screw joiner over the pads, skirt down, and tighten two M3 countersunk screws from above.
