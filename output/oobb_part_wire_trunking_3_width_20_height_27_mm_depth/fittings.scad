width = 45.0;
run_length = 300.0;
depth = 27;
roof = 1.6;
pad_height = 5.8;
print_angle = 45;
spacing = 134.0;
fitting_ports = [[[0.0, -45.0, 0, -1], [45.0, 0.0, 1, 0]], [[0.0, -45.0, 0, -1], [45.0, 0.0, 1, 0], [-45.0, 0.0, -1, 0]], [[0.0, -45.0, 0, -1], [45.0, 0.0, 1, 0], [0.0, 45.0, 0, 1], [-45.0, 0.0, -1, 0]], [[0, 0, 0, -1]]];
fitting_folders = ["../../parts/oobb_part_wire_trunking_bend_3_width_27_mm_depth", "../../parts/oobb_part_wire_trunking_tee_3_width_27_mm_depth", "../../parts/oobb_part_wire_trunking_cross_3_width_27_mm_depth", "../../parts/oobb_part_wire_trunking_end_plate_3_width_27_mm_depth"];
straight_folder = "../../parts/oobb_part_wire_trunking_3_width_20_height_27_mm_depth";
// The catalogue shows the bases in front and the matching lids roof-down behind.
view = "catalogue"; // [catalogue, joint]
fitting = "bend"; // [bend, tee, cross, end_plate]
show_lid = false;
names = ["bend", "tee", "cross", "end_plate"];

module part(name, stem) {
    index = search([name], names)[0];
    import(str(fitting_folders[index], "/", stem, ".stl"), convexity=24);
}
module body(name) { color("#447f88") part(name, "3dpr"); }
module lid(name) { color("#c4d1d1") part(name, "3dpr_cap"); }
module splice() { color("#d08b43") import(str(straight_folder, "/3dpr_link.stl")); }

module attached_run(port) {
    translate([port[0], port[1], 0]) rotate([0, 0, atan2(-port[2], port[3])]) {
        color("#65989c") render() intersection() {
            translate([0, run_length/2, 0]) rotate([0, 0, -print_angle])
                import(str(straight_folder, "/3dpr.stl"), convexity=24);
            translate([-width, 0, -1]) cube([2*width, min(run_length, 50), depth+2]);
        }
        translate([0, 0, pad_height]) splice();
    }
}

if (view == "joint") {
    index = search([fitting], names)[0];
    body(fitting);
    for (port = fitting_ports[index]) attached_run(port);
    if (show_lid) translate([0, 0, depth+roof]) rotate([0, 180, 0]) lid(fitting);
} else {
    for (i = [0:len(names)-1]) {
        x = (i-1.5)*spacing;
        translate([x, -spacing/2, 0]) body(names[i]);
        translate([x, spacing/2, 0]) mirror([1, 0, 0]) lid(names[i]);
    }
}
