<!-- oomp:readme:start -->
# Base-down run (22.5 mm wide, 27 mm high, 180 mm long, 30 mm pitch) build notes

[Overview](README.md) · [Editable definition](../../config/part_details/oobb_part_wire_trunking_base_down_1_5_width_12_height_27_mm_depth_2_pitch/working.yaml) · [Materialised metadata](working.yaml) · [Piece manifest](pieces.json)

## Sources and assumptions

Existing trunking release 2bb482f. The [CAD recipe](../../working_trunking_upright.py) uses `trunking_base_down`. Width and length use the 15 mm OOBB grid. Depth is in millimetres.

Digital fit only. Check printed key retention and lid force.


Check the M6 mounting clearance, M3 seam adapter and both floor keys against parts of the same width. Test the printed fit before a long run.

## Rebuild

From the repository root run `python action_make_all.py`. For a targeted rebuild use `python -c "import action_make_all as build; build.main(filter='oobb_part_wire_trunking_base_down_1_5_width_12_height_27_mm_depth_2_pitch')"`. Rebuild the entire catalogue after a targeted change to update combined plates. See the [project guide](../../README_AI.md) for prerequisites and tests.
<!-- oomp:readme:end -->
