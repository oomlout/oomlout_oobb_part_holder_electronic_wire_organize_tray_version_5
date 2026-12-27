<!-- oomp:readme:start -->
# OOBB wire trunking

<!-- workshop:start -->
Route leads through a tee on an open strip or inside a slotted channel. Choose the route before choosing covers and joining pieces.

[Example design](parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/) · [Print project](parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/working.3mf) · [Print layout](parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/3dpr.stl) · [Open assembly guide](https://oomlout.github.io/oomlout_oobb_part_holder_electronic_wire_organize_tray_version_5/installation/zip-25/assembly_instructions.html) · [Assembly PDF](installation/zip-25/assembly_instructions.pdf) · [Browse sizes](navigation_oobb/)

[![a tied cable branch](showcase/in-use.jpg)](presentation/zip-tie-route.blend)

*Four leads enter the strip and leave the tee in two pairs. The ties hold each group close to its branch.* [Open the Blender scene](presentation/zip-tie-route.blend) · [Rebuild this example](README_AI.md)

**Before you print** — Measure the bundle and bend radius. The example tee joins the 30 mm zip-tie strip.

[OOBB system](https://github.com/oomlout/oomlout_oobb_version_5) · AI-generated CAD illustration. Check physical fit before use.
<!-- workshop:end -->

Secure wires to a board with an open zip-tie strip or route them inside a slotted channel with a snap-on lid. The slotted designs take inspiration from [open trunking at CEF](https://www.cef.co.uk/catalogue/products/4349444-25mm-x-25mm-open-slotted-trunking-grey-2m-length) and [RS PRO cable trunking](https://uk.rs-online.com/web/p/cable-trunking/8793713). The zip-tie strip comes from a separate workshop brief.

AI-generated CAD images and instructions. Errors possible.

> This is an entirely AI-generated coding project. The source code is largely unreadable by humans, but usable generated files are included. It is published so others can use their own AI tools to understand, modify and regenerate the design.

**[Six illustrated installations](installation/README.md)** · Print counts, hardware lists, joint maps, assembly PDFs and offline viewers.

## Summary

| [Zip-tie strips with snap caps](#zip-tie-caps) | [Slotted channels with snap lids](SLOTTED_TRUNKING.md) |
| --- | --- |
| [![Four leads secured by yellow ties and split into two pairs at a tee](presentation/zip-tie-route.png)](presentation/zip-tie-route.png) | [![Power leads routed through the side slots of a channel](presentation/wired-trunking.png)](presentation/wired-trunking.png) |
| [Covers lifted](presentation/zip-tie-route-exploded.png) · [Capped](presentation/zip-tie-route-capped.png) · [Blender scene](presentation/zip-tie-route.blend) | [Exploded](presentation/wired-trunking-exploded.png) · [Capped](presentation/wired-trunking-capped.png) · [Blender scene](presentation/wired-trunking.blend) |

The zip-tie example uses three 75 mm strips and a tee. Four leads enter together and leave in pairs. Each straight strip has two tie passages. Leave the first passage free for the cover hooks, thread a tie through the second and fit a tie on each arm of the tee. Press the straight caps on first and the tee sleeve last.

## Details

Choose a [width](navigation_oobb/oobb/part/wire_trunking_upright/) first. One OOBB unit is 15 mm. The open and slotted systems have their own matching fittings.

| Width | Depth | Style |
| --- | --- | --- |
| [1 unit · 15 mm](navigation_oobb/oobb/part/wire_trunking_upright/1_width/) | 21 or 27 mm | Slotted channel for small leads |
| [1.5 units · 22.5 mm](navigation_oobb/oobb/part/wire_trunking_upright/1_5_width/) | 27 mm | Slotted channel |
| [2 units · 30 mm](navigation_oobb/oobb/part/wire_trunking_upright/2_width/) | 9 mm base | Zip-tie strips, corner, tee and plus with optional [snap caps](#zip-tie-caps) |
| [3 units · 45 mm](navigation_oobb/oobb/part/wire_trunking_upright/3_width/) | 27 mm | Slotted channel for larger bundles |

[Slotted trunking guide](SLOTTED_TRUNKING.md) includes the exploded, wired and capped installations, the vertical and base-down print options and the snap interface.

## Parts

[![Generated CAD of the 2 × 5 strip](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/studio.png)](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/)

Each size has its own [part folder](parts/) with individual meshes, editable models and printer files. For open strips and junctions, use M3 countersunk mounting screws of a length suited to the board. Each joint uses one M3 × 8 mm countersunk machine screw and one M3 hex nut. The trial tie size is 4.8 × 1.5 mm.

## 3D Print

### Zip-tie parts

[![Generated CAD of two strips securing three wires](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/render.png)](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/)

The [75 mm strip](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/) takes two ties when uncovered and two countersunk mounting screws. The puzzle tongue sits under the next strip, leaving a flat surface for the wires. Rounded side recesses keep the band within the 30 mm width. [Tie section](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/tie_section.pdf) · [Dimensioned sheet](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/contact_sheet.pdf)

[All six base sheets (PDF)](output/2_width/zip_tie_review.pdf) · [Base and cap print collection](output/2_width/)

The P1S layouts include the 12 mm projecting tongue. The 240 mm strip prints along the bed with 2 mm to spare at each end. The 315 mm strip prints at 45° across the opposite diagonal from the exclusion zone. Keep the supplied orientation and leave brims off.

| Design | One PLA copy | Alternating PLA and PETG | Dimensions |
| --- | --- | --- | --- |
| [Zip-tie strip (30 mm wide, 9 mm high, 75 mm installed)](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/) | [Single](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/working.3mf) | [Stack of 5](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/3dpr_layered.3mf) | [PDF](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/contact_sheet.pdf) |
| [Zip-tie strip (30 mm wide, 9 mm high, 240 mm installed)](parts/oobb_part_wire_trunking_zip_tie_2_width_16_height_9_mm_depth/) | [Single](parts/oobb_part_wire_trunking_zip_tie_2_width_16_height_9_mm_depth/working.3mf) | [Stack of 5](parts/oobb_part_wire_trunking_zip_tie_2_width_16_height_9_mm_depth/3dpr_layered.3mf) | [PDF](parts/oobb_part_wire_trunking_zip_tie_2_width_16_height_9_mm_depth/contact_sheet.pdf) |
| [Zip-tie strip (30 mm wide, 9 mm high, 315 mm installed)](parts/oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth/) | [Single](parts/oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth/working.3mf) | [Stack of 5](parts/oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth/3dpr_layered.3mf) | [PDF](parts/oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth/contact_sheet.pdf) |
| [Zip-tie 90° corner (30 mm wide, 9 mm high)](parts/oobb_part_wire_trunking_zip_tie_2_width_bend_9_mm_depth/) | [Single](parts/oobb_part_wire_trunking_zip_tie_2_width_bend_9_mm_depth/working.3mf) | [Stack of 5](parts/oobb_part_wire_trunking_zip_tie_2_width_bend_9_mm_depth/3dpr_layered.3mf) | [PDF](parts/oobb_part_wire_trunking_zip_tie_2_width_bend_9_mm_depth/contact_sheet.pdf) |
| [Zip-tie T junction (30 mm wide, 9 mm high)](parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/) | [Single](parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/working.3mf) | [Stack of 5](parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/3dpr_layered.3mf) | [PDF](parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/contact_sheet.pdf) |
| [Zip-tie plus junction (30 mm wide, 9 mm high)](parts/oobb_part_wire_trunking_zip_tie_2_width_cross_9_mm_depth/) | [Single](parts/oobb_part_wire_trunking_zip_tie_2_width_cross_9_mm_depth/working.3mf) | [Stack of 5](parts/oobb_part_wire_trunking_zip_tie_2_width_cross_9_mm_depth/3dpr_layered.3mf) | [PDF](parts/oobb_part_wire_trunking_zip_tie_2_width_cross_9_mm_depth/contact_sheet.pdf) |

The layered 3MFs stack five complete parts directly on each other, 45 mm high. Load teal PLA in slot 2 and black PETG in slot 4. Supports are off. Bambu Studio can flag a floating cantilever because each upper puzzle tongue starts over a 3.8 mm gap. Try two copies first and check the tongues for sag after cooling and separating the parts.

### Zip-tie caps

Both profiles clip to the same 30 mm base. The straight-wall cap stands 25 mm above the board. The four-unit cap steps out above the base to a **60 mm wide roof, 45 mm above the board**. That leaves 34.4 mm above the strip for wires and tie heads. The overlapping sleeve reaches 46.95 mm at a junction. Use the same profile on all its arms.

The straight-wall caps have a continuous rounded lip along each lower edge. Each lip curls 0.55 mm under the side of the strip. Align the hooks with the empty passages, then press along both edges until they seat against the board.

| Straight walls · 25 mm high | Four-unit roof · 45 mm high |
| --- | --- |
| [![Straight caps lifted above the wiring](presentation/zip-tie-route-exploded.png)](presentation/zip-tie-route-exploded.png) | [![Four-unit caps lifted above the same wiring](presentation/zip-tie-route-4w-45mm-exploded.png)](presentation/zip-tie-route-4w-45mm-exploded.png) |
| [![Straight caps fitted at a tee](presentation/zip-tie-route-capped.png)](presentation/zip-tie-route-capped.png) | [![Four-unit caps fitted at a tee](presentation/zip-tie-route-4w-45mm-capped.png)](presentation/zip-tie-route-4w-45mm-capped.png) |
| [Wiring](presentation/zip-tie-route.png) · [Blender scene](presentation/zip-tie-route.blend) | [Wiring](presentation/zip-tie-route-4w-45mm.png) · [Blender scene](presentation/zip-tie-route-4w-45mm.blend) |

| Matching base | Straight walls · 25 mm | Stepped · 60 × 45 mm |
| --- | --- | --- |
| [75 mm strip](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/) | [Part](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth_cap_straight_wall_25_mm_depth/) · [3MF](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth_cap_straight_wall_25_mm_depth/working.3mf) · [STL](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth_cap_straight_wall_25_mm_depth/3dpr.stl) | [Part](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth_cap_stepped_4_width_45_mm_depth/) · [3MF](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth_cap_stepped_4_width_45_mm_depth/working.3mf) · [STL](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth_cap_stepped_4_width_45_mm_depth/3dpr.stl) |
| [240 mm strip](parts/oobb_part_wire_trunking_zip_tie_2_width_16_height_9_mm_depth/) | [Part](parts/oobb_part_wire_trunking_zip_tie_2_width_16_height_9_mm_depth_cap_straight_wall_25_mm_depth/) · [3MF](parts/oobb_part_wire_trunking_zip_tie_2_width_16_height_9_mm_depth_cap_straight_wall_25_mm_depth/working.3mf) · [STL](parts/oobb_part_wire_trunking_zip_tie_2_width_16_height_9_mm_depth_cap_straight_wall_25_mm_depth/3dpr.stl) | [Part](parts/oobb_part_wire_trunking_zip_tie_2_width_16_height_9_mm_depth_cap_stepped_4_width_45_mm_depth/) · [3MF](parts/oobb_part_wire_trunking_zip_tie_2_width_16_height_9_mm_depth_cap_stepped_4_width_45_mm_depth/working.3mf) · [STL](parts/oobb_part_wire_trunking_zip_tie_2_width_16_height_9_mm_depth_cap_stepped_4_width_45_mm_depth/3dpr.stl) |
| [315 mm strip](parts/oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth/) | [Part](parts/oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth_cap_straight_wall_25_mm_depth/) · [3MF](parts/oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth_cap_straight_wall_25_mm_depth/working.3mf) · [STL](parts/oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth_cap_straight_wall_25_mm_depth/3dpr.stl) | [Part](parts/oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth_cap_stepped_4_width_45_mm_depth/) · [3MF](parts/oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth_cap_stepped_4_width_45_mm_depth/working.3mf) · [STL](parts/oobb_part_wire_trunking_zip_tie_2_width_21_height_9_mm_depth_cap_stepped_4_width_45_mm_depth/3dpr.stl) |
| [Zip-tie 90° corner](parts/oobb_part_wire_trunking_zip_tie_2_width_bend_9_mm_depth/) | [Part](parts/oobb_part_wire_trunking_zip_tie_2_width_bend_9_mm_depth_cap_straight_wall_25_mm_depth/) · [3MF](parts/oobb_part_wire_trunking_zip_tie_2_width_bend_9_mm_depth_cap_straight_wall_25_mm_depth/working.3mf) · [STL](parts/oobb_part_wire_trunking_zip_tie_2_width_bend_9_mm_depth_cap_straight_wall_25_mm_depth/3dpr.stl) | [Part](parts/oobb_part_wire_trunking_zip_tie_2_width_bend_9_mm_depth_cap_stepped_4_width_45_mm_depth/) · [3MF](parts/oobb_part_wire_trunking_zip_tie_2_width_bend_9_mm_depth_cap_stepped_4_width_45_mm_depth/working.3mf) · [STL](parts/oobb_part_wire_trunking_zip_tie_2_width_bend_9_mm_depth_cap_stepped_4_width_45_mm_depth/3dpr.stl) |
| [Zip-tie T junction](parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth/) | [Part](parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth_cap_straight_wall_25_mm_depth/) · [3MF](parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth_cap_straight_wall_25_mm_depth/working.3mf) · [STL](parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth_cap_straight_wall_25_mm_depth/3dpr.stl) | [Part](parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth_cap_stepped_4_width_45_mm_depth/) · [3MF](parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth_cap_stepped_4_width_45_mm_depth/working.3mf) · [STL](parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth_cap_stepped_4_width_45_mm_depth/3dpr.stl) |
| [Zip-tie plus junction](parts/oobb_part_wire_trunking_zip_tie_2_width_cross_9_mm_depth/) | [Part](parts/oobb_part_wire_trunking_zip_tie_2_width_cross_9_mm_depth_cap_straight_wall_25_mm_depth/) · [3MF](parts/oobb_part_wire_trunking_zip_tie_2_width_cross_9_mm_depth_cap_straight_wall_25_mm_depth/working.3mf) · [STL](parts/oobb_part_wire_trunking_zip_tie_2_width_cross_9_mm_depth_cap_straight_wall_25_mm_depth/3dpr.stl) | [Part](parts/oobb_part_wire_trunking_zip_tie_2_width_cross_9_mm_depth_cap_stepped_4_width_45_mm_depth/) · [3MF](parts/oobb_part_wire_trunking_zip_tie_2_width_cross_9_mm_depth_cap_stepped_4_width_45_mm_depth/working.3mf) · [STL](parts/oobb_part_wire_trunking_zip_tie_2_width_cross_9_mm_depth_cap_stepped_4_width_45_mm_depth/3dpr.stl) |
| [3 × 75 mm strips](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/) | [Part](parts/oobb_part_wire_trunking_zip_tie_2_width_15_height_9_mm_depth_cap_straight_wall_25_mm_depth/) · [3MF](parts/oobb_part_wire_trunking_zip_tie_2_width_15_height_9_mm_depth_cap_straight_wall_25_mm_depth/working.3mf) · [STL](parts/oobb_part_wire_trunking_zip_tie_2_width_15_height_9_mm_depth_cap_straight_wall_25_mm_depth/3dpr.stl) · [PLA/PETG](parts/oobb_part_wire_trunking_zip_tie_2_width_15_height_9_mm_depth_cap_straight_wall_25_mm_depth/working_pla_petg.3mf) | [Part](parts/oobb_part_wire_trunking_zip_tie_2_width_15_height_9_mm_depth_cap_stepped_4_width_45_mm_depth/) · [3MF](parts/oobb_part_wire_trunking_zip_tie_2_width_15_height_9_mm_depth_cap_stepped_4_width_45_mm_depth/working.3mf) · [STL](parts/oobb_part_wire_trunking_zip_tie_2_width_15_height_9_mm_depth_cap_stepped_4_width_45_mm_depth/3dpr.stl) · [PLA/PETG](parts/oobb_part_wire_trunking_zip_tie_2_width_15_height_9_mm_depth_cap_stepped_4_width_45_mm_depth/working_pla_petg.3mf) |

The **225 mm cover** spans three joined 75 mm strips. Reserve the first and last tie passages across the entire run. The PLA/PETG files print one upright cover with a material change every 15 mm. Load teal PLA in slot 2 and black PETG in slot 4. The material interfaces can separate when flexed.

| Stepped cap above its strip | Junction fitted over straight caps |
| --- | --- |
| [![Stepped cap](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth_cap_stepped_4_width_45_mm_depth/angle.png)](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth_cap_stepped_4_width_45_mm_depth/) | [![Tee sleeve](parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth_cap_stepped_4_width_45_mm_depth/angle.png)](parts/oobb_part_wire_trunking_zip_tie_2_width_tee_9_mm_depth_cap_stepped_4_width_45_mm_depth/) |

Print the runs on end. The 315 mm cover prints in two sections on one plate. Count tie passages from the socket end starting at 1. Leave passage **1** empty on the 75 mm strip, **1 and 8** on the 240 mm strip, and **1, 5, 6 and 10** on the 315 mm strip. The hooks snap into those empty passages.

Print junction sleeves roof down. Use the junction passages for ties, fit the straight covers, then press the sleeve over their ends. The two fingers on each arm click into the side windows. Check snap action and cable clearance on a short test print.

### Single-copy collections

[All printer files](output/main/) · [Plate names and settings](output/main/README.md) · [Single strip 3MF](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/working.3mf) · [Strip STL](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/3dpr.stl)

| Print collection | Designs | Editable Bambu Studio projects |
| --- | ---: | --- |
| [All widths](output/main/) | 76 | [Plates 1–9](output/main/working.3mf) · [Plates 10–18](output/main/working_2.3mf) · [Plates 19–27](output/main/working_3.3mf) · [Plates 28–36](output/main/working_4.3mf) · [Plates 37–45](output/main/working_5.3mf) · [Plates 46–54](output/main/working_6.3mf) · [Plates 55–63](output/main/working_7.3mf) · [Plates 64–72](output/main/working_8.3mf) · [Plates 73–76](output/main/working_9.3mf) |
| [1 unit wide (15 mm)](output/1_width/) | 28 | [Plates 1–9](output/1_width/working.3mf) · [Plates 10–18](output/1_width/working_2.3mf) · [Plates 19–27](output/1_width/working_3.3mf) · [Plate 28](output/1_width/working_4.3mf) |
| [1.5 units wide (22.5 mm)](output/1_5_width/) | 14 | [Plates 1–9](output/1_5_width/working.3mf) · [Plates 10–14](output/1_5_width/working_2.3mf) |
| [2 units wide (30 mm)](output/2_width/) | 20 | [Plates 1–9](output/2_width/working.3mf) · [Plates 10–18](output/2_width/working_2.3mf) · [Plates 19–20](output/2_width/working_3.3mf) |
| [3 units wide (45 mm)](output/3_width/) | 14 | [Plates 1–9](output/3_width/working.3mf) · [Plates 10–14](output/3_width/working_2.3mf) |

## Assembly

For the [open strip](parts/oobb_part_wire_trunking_zip_tie_2_width_5_height_9_mm_depth/#assembly), load the nut underneath, seat the next socket over the tongue and lock it from above. Each junction has one incoming socket and a tongue on each exit. Mount the parts before threading the ties and securing the wires. The 30 mm hole and passage spacing restarts at each seam.

For [slotted channels](SLOTTED_TRUNKING.md#assembly), connect the bases, route wires through the side slots and fit the lids. The two systems use different joints.

[Project sources, build commands and checks](README_AI.md)
<!-- oomp:readme:end -->
