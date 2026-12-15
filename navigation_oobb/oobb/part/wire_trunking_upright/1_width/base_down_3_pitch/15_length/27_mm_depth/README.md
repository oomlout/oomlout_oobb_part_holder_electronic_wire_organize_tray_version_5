# Base-down run (15 mm wide, 27 mm high, 225 mm long, 45 mm pitch)

AI-generated images and instructions. Errors possible.

## Summary

A straight channel printed with the floor on the bed. The side walls are vertical up to the bevel below the snap tooth. Each side has 5 vertical slots at 45 mm centres. Each repeat has 30 mm of wall and a 15 mm opening. The 1.23 mm walls use three nominal 0.41 mm lines. The two extra wall lines follow the foot of each slot and extend 5 mm into its neighbouring walls. Plain 6.5 mm M6 clearance holes pass through the flat 1.6 mm floor. Use the 2.4 mm thick keys supplied for the 15 mm channel. They require the enlarged sockets.

![Production geometry, angled and top views](../../../../../../../../parts/oobb_part_wire_trunking_base_down_1_width_15_height_27_mm_depth_3_pitch/studio.png)

## Details

Full OOMP ID `oobb_part_wire_trunking_base_down_1_width_15_height_27_mm_depth_3_pitch`. [Canonical folder](../../../../../../../../parts/oobb_part_wire_trunking_base_down_1_width_15_height_27_mm_depth_3_pitch/) · [Browse trunking](../../../../)

Print the base floor down with supports off. Print the 7.5 mm lid roof down. With the lid fitted, the terminal slot has 13.6 mm of vertical clearance above the sill. Check head and driver clearance between the snap lips. Feed the screw head through a side slot or open end before joining sections if needed. The mounting footprint is 15 mm wide at each port and the open rim is 27 mm high.

<details>
<summary>Populated part definition</summary>

```yaml
cap_catch_edge_inset_mm: 0.0
cap_interlock_depth_mm: 5.0
compact_floor_keys: true
depth: 27
finger_flare_mm: 0.0
height: 15
joint_boss_height_mm: 5.0
key_clearance_mm: 0.18
key_detent_mm: 0.26
key_head_width_mm: 2.35
key_lobe_length_mm: 3.8
key_neck_reach_mm: 2.0
key_neck_width_mm: 1.65
key_thickness_mm: 2.4
link_skirt_depth_mm: 1.75
mounting_hole_size: m6
oobb_details:
  cap_catch_edge_inset_mm: 0.0
  cap_interlock_depth_mm: 5.0
  compact_floor_keys: true
  depth: 27
  finger_flare_mm: 0.0
  height: 15
  joint_boss_height_mm: 5.0
  key_clearance_mm: 0.18
  key_detent_mm: 0.26
  key_head_width_mm: 2.35
  key_lobe_length_mm: 3.8
  key_neck_reach_mm: 2.0
  key_neck_width_mm: 1.65
  key_thickness_mm: 2.4
  link_skirt_depth_mm: 1.75
  mounting_hole_size: m6
  oobb_type: trunking_base_down
  paired_floor_sockets: true
  puzzle_joint: true
  rim_barb_mm: 3.0
  run_scad: true
  run_solidcraft: false
  scad_companions: &id001
  - cap
  - link
  - screw_joiner
  scad_shared_recipes: &id002
    link: get_trunking_upright_link
    screw_joiner: get_trunking_screw_joiner
  sill_extra_lines: 2
  sill_line_width_mm: 0.41
  sill_overlap_mm: 5.0
  skirt_wall_mm: 0.82
  slot_angle_deg: 0
  slot_pitch_units: 3
  socket_wall_mm: 0.82
  solid_span_mm: 30.0
  straight_cap_depth_mm: 7.5
  taxonomy_1: oobb
  taxonomy_2: part
  taxonomy_3: wire_trunking_base_down
  taxonomy_4: 1_width
  taxonomy_5: 15_height
  taxonomy_6: 27_mm_depth
  taxonomy_7: 3_pitch
  trunking_kind: base_down_run
  wall_inset_mm: 3.0
  wall_mm: 1.23
  width: 1
oobb_type: trunking_base_down
paired_floor_sockets: true
puzzle_joint: true
rim_barb_mm: 3.0
scad_companions: *id001
scad_shared_recipes: *id002
sill_extra_lines: 2
sill_line_width_mm: 0.41
sill_overlap_mm: 5.0
skirt_wall_mm: 0.82
slot_angle_deg: 0
slot_pitch_units: 3
socket_wall_mm: 0.82
solid_span_mm: 30.0
straight_cap_depth_mm: 7.5
taxonomy_1: oobb
taxonomy_10: ''
taxonomy_11: ''
taxonomy_12: ''
taxonomy_13: ''
taxonomy_14: ''
taxonomy_15: ''
taxonomy_2: part
taxonomy_3: wire_trunking_base_down
taxonomy_4: 1_width
taxonomy_5: 15_height
taxonomy_6: 27_mm_depth
taxonomy_7: 3_pitch
taxonomy_8: ''
taxonomy_9: ''
trunking_kind: base_down_run
wall_inset_mm: 3.0
wall_mm: 1.23
width: 1
```

[Full materialized metadata](../../../../../../../../parts/oobb_part_wire_trunking_base_down_1_width_15_height_27_mm_depth_3_pitch/working.yaml)
</details>

## Parts

One [base](../../../../../../../../parts/oobb_part_wire_trunking_base_down_1_width_15_height_27_mm_depth_3_pitch/3dpr_base.stl), one [lid](../../../../../../../../parts/oobb_part_wire_trunking_base_down_1_width_15_height_27_mm_depth_3_pitch/3dpr_cap.stl), two [puzzle keys](../../../../../../../../parts/oobb_part_wire_trunking_base_down_1_width_15_height_27_mm_depth_3_pitch/3dpr_link.stl) and one [M3 screw joiner](../../../../../../../../parts/oobb_part_wire_trunking_base_down_1_width_15_height_27_mm_depth_3_pitch/3dpr_screw_joiner.stl). [Combined print STL](3dpr.stl) · [Editable OpenSCAD model](../../../../../../../../parts/oobb_part_wire_trunking_base_down_1_width_15_height_27_mm_depth_3_pitch/3dpr.scad)

### Print plates

Bambu Lab P1S · 0.4 mm nozzle · PLA

**[working.3mf](../../../../../../../../parts/oobb_part_wire_trunking_base_down_1_width_15_height_27_mm_depth_3_pitch/working.3mf)**

| Plate | Design | Pieces | Print notes |
| --- | --- | --- | --- |
| 1 | Base-down run (15 mm wide, 27 mm high, 225 mm long, 45 mm pitch) | 5 | Print the base floor down. Print the lid roof down. The slots are vertical. Supports are disabled on this plate. Print both keys flat and install one on each side of the seam. Print the screw joiner countersinks down. |

[Plate details (YAML)](../../../../../../../../parts/oobb_part_wire_trunking_base_down_1_width_15_height_27_mm_depth_3_pitch/plates.yaml)

## Assembly

Butt the floors together and press the two keys in from below, one on each side of the seam. Insert an M3 nut from below into each facing pad, seat the adapter skirt down and tighten the two countersunk screws from above. Fasten the base through the M6 floor mounting holes. Lay in the wires and press on the lid.
