<!-- oomp:readme:start -->
# Straight-wall run cap (33.16 mm profile, 25 mm high, 225 mm run) build notes

[Overview](README.md) · [Editable definition](../../config/part_details/oobb_part_wire_trunking_zip_tie_2_width_15_height_9_mm_depth_cap_straight_wall_25_mm_depth/working.yaml) · [Materialised metadata](working.yaml) · [Piece manifest](pieces.json)

## Sources and assumptions

One 225 mm upright cover over three joined 75 mm strips. Alternate materials by absolute height as in organization_storage_drawer_unit/action_make_layered.py. The [CAD recipe](../../working_zip_tie_cap.py) uses `trunking_zip_tie_cap`. Width and length use the 15 mm OOBB grid. Depth is in millimetres.

Digital fit only. Check snap travel, tie heads and release on a short print.

Repeat the [base definition](../../config/part_details/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/working.yaml) 3 times. The height token covers the complete run. The [profile](../../source_file/trunking_zip_tie_cap.scad) uses board coordinates before rotating the print.

Check the matching window and tongue dimensions together. The window is 5.8 × 3.4 mm and starts 11.6 mm above the board. Keep the same dimensions on runs and junctions. The [fit tests](../../tests/test_zip_tie_cap.py) use production meshes.

## Rebuild

From the repository root run `python action_make_all.py`. For a targeted rebuild use `python -c "import action_make_all as build; build.main(filter='oobb_part_wire_trunking_zip_tie_2_width_15_height_9_mm_depth_cap_straight_wall_25_mm_depth')"`. Rebuild the entire catalogue after a targeted change to update combined plates. See the [project guide](../../README_AI.md) for prerequisites and tests.
<!-- oomp:readme:end -->
