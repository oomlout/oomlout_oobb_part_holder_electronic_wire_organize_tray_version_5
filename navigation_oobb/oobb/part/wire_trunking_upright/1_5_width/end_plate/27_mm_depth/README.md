# Rounded end (22.5 mm wide, 27 mm high)

AI-generated images and instructions. Errors possible.

## Summary

A rounded, one-piece termination with a roof, an adapter pocket and top access for the M3 screw. Use the 2.4 mm thick keys supplied for the 22.5 mm channel. They require the enlarged sockets.

![Production geometry, angled and top views](../../../../../../../parts/oobb_part_wire_trunking_upright_end_plate_1_5_width_27_mm_depth/studio.png)

## Details

Full OOMP ID `oobb_part_wire_trunking_upright_end_plate_1_5_width_27_mm_depth`. [Canonical folder](../../../../../../../parts/oobb_part_wire_trunking_upright_end_plate_1_5_width_27_mm_depth/) · [Browse trunking](../../../)

Print the integral roof and its overlap lip flat on the bed. The lip covers 3 mm of the adjoining straight lid. The nut seat bridges the 9.9 mm-wide adapter pocket. The mounting footprint is 22.5 mm wide at each port and the open rim is 27 mm high.

<details>
<summary>Populated part definition</summary>

```yaml
cap_catch_edge_inset_mm: 0.0
cap_interlock_depth_mm: 5.0
compact_floor_keys: true
depth: 27
driver_access_diameter_mm: 7.8
end_nut_depth_mm: 2.45
finger_flare_mm: 0.0
integral_end_roof: true
joint_boss_height_mm: 5.0
key_clearance_mm: 0.18
key_detent_mm: 0.26
key_head_width_mm: 5.0
key_lobe_length_mm: 2.2
key_neck_reach_mm: 2.0
key_neck_width_mm: 3.0
key_thickness_mm: 2.4
link_skirt_depth_mm: 1.75
oobb_details:
  cap_catch_edge_inset_mm: 0.0
  cap_interlock_depth_mm: 5.0
  compact_floor_keys: true
  depth: 27
  driver_access_diameter_mm: 7.8
  end_nut_depth_mm: 2.45
  finger_flare_mm: 0.0
  integral_end_roof: true
  joint_boss_height_mm: 5.0
  key_clearance_mm: 0.18
  key_detent_mm: 0.26
  key_head_width_mm: 5.0
  key_lobe_length_mm: 2.2
  key_neck_reach_mm: 2.0
  key_neck_width_mm: 3.0
  key_thickness_mm: 2.4
  link_skirt_depth_mm: 1.75
  oobb_type: trunking_upright_end
  paired_floor_sockets: true
  puzzle_joint: true
  rim_barb_mm: 3.0
  run_scad: true
  run_solidcraft: false
  scad_companions: &id001
  - link
  - screw_joiner
  scad_shared_recipes: &id002
    link: get_trunking_upright_link
    screw_joiner: get_trunking_screw_joiner
  skirt_wall_mm: 0.82
  straight_cap_depth_mm: 10.5
  taxonomy_1: oobb
  taxonomy_2: part
  taxonomy_3: wire_trunking_upright
  taxonomy_4: end_plate
  taxonomy_5: 1_5_width
  taxonomy_6: 27_mm_depth
  trunking_kind: upright_end
  wall_inset_mm: 3.0
  wall_mm: 0.82
  width: 1.5
oobb_type: trunking_upright_end
paired_floor_sockets: true
puzzle_joint: true
rim_barb_mm: 3.0
scad_companions: *id001
scad_shared_recipes: *id002
skirt_wall_mm: 0.82
straight_cap_depth_mm: 10.5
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
taxonomy_5: 1_5_width
taxonomy_6: 27_mm_depth
taxonomy_7: ''
taxonomy_8: ''
taxonomy_9: ''
trunking_kind: upright_end
wall_inset_mm: 3.0
wall_mm: 0.82
width: 1.5
```

[Full materialized metadata](../../../../../../../parts/oobb_part_wire_trunking_upright_end_plate_1_5_width_27_mm_depth/working.yaml)
</details>

## Parts

One [one-piece end cap](../../../../../../../parts/oobb_part_wire_trunking_upright_end_plate_1_5_width_27_mm_depth/3dpr_base.stl), two [puzzle keys](../../../../../../../parts/oobb_part_wire_trunking_upright_end_plate_1_5_width_27_mm_depth/3dpr_link.stl) and one [M3 screw joiner](../../../../../../../parts/oobb_part_wire_trunking_upright_end_plate_1_5_width_27_mm_depth/3dpr_screw_joiner.stl). [Combined print STL](3dpr.stl) · [Editable OpenSCAD model](../../../../../../../parts/oobb_part_wire_trunking_upright_end_plate_1_5_width_27_mm_depth/3dpr.scad)

### Print plates

Bambu Lab P1S · 0.4 mm nozzle · PLA

**[working.3mf](../../../../../../../parts/oobb_part_wire_trunking_upright_end_plate_1_5_width_27_mm_depth/working.3mf)**

| Plate | Design | Pieces | Print notes |
| --- | --- | --- | --- |
| 1 | Rounded end (22.5 mm wide, 27 mm high) | 4 | Print the one-piece end cap roof down with its overlap lip on the bed. Supports are disabled on this plate. Print both keys flat and install one on each side of the seam. Print the screw joiner countersinks down. |

[Plate details (YAML)](../../../../../../../parts/oobb_part_wire_trunking_upright_end_plate_1_5_width_27_mm_depth/plates.yaml)

## Assembly

Insert both nuts from below. Slide half the screw adapter into the end pocket, skirt down. Bring the end to the run and seat the other half over the run pad. Fit the two floor keys from below and fasten both screws, reaching the end screw through the roof access hole. Slip the straight lid under the lip and press it down.
