# OOBB slotted wire trunking

## Upright five-unit run

The straight base has a 45 × 75 mm mounting footprint and a 27 mm rim height. Print it as supplied, standing on its recessed socket end. The 60 mm finger grows from the bed, followed by the 15 mm slot above the continuous 7.5 mm sill. The integral puzzle tongue prints last and brings the print height to 84.15 mm. Joined runs repeat the slot every 75 mm.

| Part | Primary print file | Editable model |
| --- | --- | --- |
| Five-unit straight, roof-down lid and flat puzzle key | [STL](parts/oobb_part_wire_trunking_upright_3_width_5_height_27_mm_depth/3dpr.stl) | [OpenSCAD](parts/oobb_part_wire_trunking_upright_3_width_5_height_27_mm_depth/3dpr.scad) |
| One-unit rounded end, roof-down lid and matching key | [STL](parts/oobb_part_wire_trunking_upright_end_plate_3_width_27_mm_depth/3dpr.stl) | [OpenSCAD](parts/oobb_part_wire_trunking_upright_end_plate_3_width_27_mm_depth/3dpr.scad) |

The puzzle joint sits 11.25 mm to one side of the centreline. Its socket opens all the way through the floor. Lower the projecting tongue into the next run or the rounded end until the undersides are flush, then fasten the channel to the mounting surface. To close the recessed end of a run, set `at_socket_end = true` in the end fitting’s OpenSCAD file, or mirror its base across X in the slicer. Butt the two sockets together and press the loose flat key into them. The same lid fits either hand. Select `piece = "both"` in OpenSCAD to print just the base and lid.

Each run end and the mouth of the end fitting have a centreline M3 hex nut pocket, 5 mm from the seam. Insert nuts from underneath before mounting if using the screw joiner. The paired square pads take the existing joiner and two M3 × 5 mm countersunk screws on 10 mm centres. Select `piece = "joiner"` in the floor-down run’s primary model to print the matching screw joiner. The upright run’s mounting holes use the round OOBB M3 countersunk screw profile. [Screw joiner model](parts/oobb_part_wire_trunking_3_width_5_height_27_mm_depth/3dpr.scad)

Each straight finger leans outward by 3 mm from sill to tip and carries a 2.25 mm retaining barb. Press the 7.5 mm-deep lid over the fingers. Its full-length skirts draw each tip inward by a nominal 1.5 mm when seated. On the end fitting, align both locating tabs and press both edges down over the retaining rails. Each lip notch is 3 mm long and 3 mm deep. The 2 mm tabs have 0.5 mm clearance on each side and underneath. The end lid covers 3 mm of the neighbouring straight lid.

The upright sizes are declared in `ddict_upright_sizes` in `working_oomp_populate.py`. The editable snap and puzzle dimensions are at the top of `upright_part()` in `working_trunking_upright.py`.

## Floor-down runs and screw-joined fittings

The two straight bases have 45 mm-wide mounting footprints, lengths of 300 and 75 mm, and a height of 27 mm. Both measure 45.4 mm across the relaxed finger tips. One OOBB unit is 15 mm. The fitted straight cap brings the overall width to 48.7 mm and the height to 28.6 mm.

![Cutaway showing the exterior cap, cable exits, floor fixings and end link](parts/oobb_part_wire_trunking_3_width_20_height_27_mm_depth/preview.png)

Both straight caps are 7.5 mm deep overall. Below the 1.6 mm roof, each solid skirt extends 5.9 mm and its free edge turns inward by 0.4 mm. On the 27 mm channel, this leaves a 15 mm wide, 13.6 mm high cable exit above the continuous 7.5 mm riser. Fitting lids have 15 mm skirts.

Each straight finger leans outward from the top of the 7.5 mm riser to the 27 mm rim, about 3.8° from vertical. Its tip sits 0.2 mm beyond the mounting footprint on each side. Both wall faces follow the incline and the local snap groove. The groove has a 58° entry face, a 45° retaining face and about 0.16 mm of interference per side with the relaxed straight lid. Set `straight_finger_flare_mm` in the size dictionary to change the tip projection or use zero for upright fingers. The base fingers and exterior cap take their form from the [RS PRO open-slot trunking](https://uk.rs-online.com/web/p/cable-trunking/8793713).

![End section showing the cap rails engaging the outside of both fingers](parts/oobb_part_wire_trunking_3_width_20_height_27_mm_depth/section.png)

### Print and assemble

Each primary `3dpr.scad` and `3dpr.stl` contains the base, the channel lid and one joiner cap as three separate bodies. Split the STL into objects in the slicer, or use the OpenSCAD `piece` selector to export individual pieces. For the 300 mm run, print the base and channel lid on separate P1S plates. The [75 mm straight](parts/oobb_part_wire_trunking_3_width_5_height_27_mm_depth/3dpr.stl) includes the same joiner.

| Print file | Quantity | Orientation |
| --- | --- | --- |
| [Base and cap](parts/oobb_part_wire_trunking_3_width_20_height_27_mm_depth/3dpr.stl) | One pair per section | Base floor down and cap roof down, pre-rotated 45° |
| [Cap](parts/oobb_part_wire_trunking_3_width_20_height_27_mm_depth/3dpr.scad) | One per section, select `piece = "cap"` | Outside face down, skirts up, pre-rotated 45° |
| [Joiner cap](parts/oobb_part_wire_trunking_3_width_20_height_27_mm_depth/3dpr.scad) | One per joint, select `piece = "joiner"` | Flat outside face down, skirt up |

Centre the 300 mm base and cap individually on separate P1S plates at their supplied orientation. The base occupies 244.24 × 244.24 mm and the cap occupies 246.29 × 246.29 mm. Their long axes run from front right to rear left, clear of the printer's front-left exclusion zone. Snap force depends on the filament and print tolerances and still needs a physical fit check.

1. Insert a standard M3 hex nut into the underside pocket at each end that will join another section. The hex holds the nut against turning and the mounting surface keeps it in place.
2. Butt the sections together and fasten the raised centreline pads to the mounting surface with M3 countersunk screws. Choose these screw lengths for the substrate. The top of each mounting pad is 3.6 mm above the underside.
3. Lower the square-ended joiner cap over the two rectangular pads. Each pad has a 3 mm-deep M3 nut pocket and 0.6 mm of material above it. The 2 mm cap roof seats the countersunk heads. The installed joint rises 4 mm above the inside floor. Use two M3 × 5 mm countersunk screws on 10 mm centres. The 7.2 mm countersink opening accommodates 90° heads of 6.4–7.2 mm diameter with the screw tips inside the base. Use the base and joiner from the same primary model.
4. Route the wires through the open slots. Place the cap over the fingers and press along the two outside edges from one end. To open, ease one skirt out at an end and peel it up along the channel.

Open the assembly in OpenSCAD. Select `joint` to see two joined sections, `section` to inspect the retaining faces or `parts` to see the three printed pieces. [Assembly file](parts/oobb_part_wire_trunking_3_width_20_height_27_mm_depth/assembly.scad)

### Bends, branches and ends

![Front row of fitting bases, with their matching lids roof-down behind them. From left to right are the 90° bend, tee, cross and end plate.](output/oobb_part_wire_trunking_3_width_20_height_27_mm_depth/fittings.png)

| Fitting | Print files | Links for all ports |
| --- | --- | ---: |
| Horizontal 90° bend | [Base and cap](parts/oobb_part_wire_trunking_bend_3_width_27_mm_depth/3dpr.stl) | 2 |
| Tee | [Base and cap](parts/oobb_part_wire_trunking_tee_3_width_27_mm_depth/3dpr.stl) | 3 |
| Four-way cross | [Base and cap](parts/oobb_part_wire_trunking_cross_3_width_27_mm_depth/3dpr.stl) | 4 |
| End plate | [Base and cap](parts/oobb_part_wire_trunking_end_plate_3_width_27_mm_depth/3dpr.stl) | 1 |

All ten fitting ports take the same joiner cap as the straight sections. At each seam use one joiner, two M3 nuts and two M3 × 5 mm countersunk screws. The end base is 15 mm long. Its lid is 18.2 mm long and sits flush at the closed end. Both have 7 mm outside corner radii at the populated 3-unit width. The nut pad leaves a 4.15 mm gap to the lower end wall. The joiner clears the upper end wall by 0.55 mm as it drops into place. For custom narrow widths, the recipe reduces the closed-end radius as needed to clear the square joiner. The horizontal bend has a default radius of 7 mm on both convex and concave junction corners.

The end lid has two 1.8 mm-deep keys under its roof. Align them with the open notches in the side rims and press down. Each notch allows 0.2 mm of travel in either direction before a key bears on its end face. Release the skirt and lift the lid to remove it.

The end and tee lids are 52.5 mm wide at their mouths and sit 30.5 mm above the mounting surface. Each mouth covers **3 mm of the adjacent straight lid**, with 0.3 mm of clearance above and on each side. The end lid covers the standard straight lid. Each tee arm first snaps over 15 mm of straight base, then covers the shortened straight lid. The bend and cross lids snap over 15 mm of straight base. Print all fitting bases floor-down and lids roof-down as supplied.

Choose the straight cap by counting the bends, tees or crosses at its ends. An end plate takes a full-length straight lid at its seam, so it adds zero to the count. Select the matching `piece` in the primary OpenSCAD file for the [300 mm run](parts/oobb_part_wire_trunking_3_width_20_height_27_mm_depth/3dpr.scad) or [75 mm run](parts/oobb_part_wire_trunking_3_width_5_height_27_mm_depth/3dpr.scad). Each cap has full-length skirts and a nominal 0.2 mm end clearance.

| Overlapping junctions | Piece | 300 mm run | 75 mm run |
| --- | --- | --- | --- |
| None | `cap` | 299.6 mm | 74.6 mm |
| One | `cap_one_fitting` | 284.6 mm | 59.6 mm |
| Both | `cap_two_fittings` | 269.6 mm | 44.6 mm |

Position the straight lid with 15 mm of bare base at each tee, bend or cross, allowing the nominal 0.2 mm end gap. Press the end and tee lids down over the straight lid edges. Use `cover_lap_mm` and `cover_clearance_mm` to tune this joint. The fittings viewer includes each junction with a straight run and the common link at every port. [Fittings viewer](output/oobb_part_wire_trunking_3_width_20_height_27_mm_depth/fittings.scad)

### Change the dimensions and rebuild

Run this from the project directory with the OOBB v5 and OOMP v5 Python environment and OpenSCAD on PATH.

```powershell
python action_make_all.py
```

The size list in `working_oomp_populate.py` drives population. It declares a separate OOMP record for each straight length and each compatible bend, tee, cross and end plate. `working_oomp.py` materializes those records. `working_scad.py` dispatches to `working_trunking.py` and `working_trunking_fittings.py`. Each part's folder contains its own base, cap, link, OpenSCAD sources and assembly preview. The repository's optional native CAD route uses the helper configured in `solidcraft/config.json`. For the OpenSCAD/STL build alone, run `python action_make_scad.py`.

Append a size to the existing list to generate another set.

```python
sizes.append({"width": 2, "height": 10, "depth": 30})
```

`width` is the outside base width in OOBB units. `height` is the run length in OOBB units. `depth` is the distance in millimetres from the underside to the open rim. The default floor, upper fingers, cap roof and cap skirts are each 1.6 mm thick. Straight exit height is `depth - slot_sill_mm - (straight_cap_depth_mm - cap_mm)`. Set `straight_cap_depth_mm` and `straight_skirt_inset_mm` in the size dictionary to tune the straight cap. An explicit `skirt_height_mm` overrides skirt height on every piece in that family. Shared mating dimensions are at the top of `working_trunking.dimensions()`.

Use lengths divisible by five units for a continuous 15 mm gap and 60 mm finger pattern through every joint. The 300 mm section ends in two 30 mm half fingers. Other lengths centre the slots and share the remainder between the end fingers.

The first and last mounting pads are 22.5 mm from their respective ends, giving 45 mm between fixings across each splice. Pads repeat every 45 mm from the first fixing, with the final pad placed at the end station. On the 300 mm base the last interval before that pad is 30 mm.
