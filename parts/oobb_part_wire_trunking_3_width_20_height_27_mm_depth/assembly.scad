// Select a view in the OpenSCAD Customizer.
view = "cutaway"; // [cutaway, section, parts, joint]
length = 300.0;
width = 45.0;
module base() {
    color("#447f88") rotate([0, 0, -45]) import("3dpr.stl", convexity=24);
}
module cap() {
    color("#c4d1d1") rotate([0, 0, -45]) import("3dpr_cap.stl", convexity=24);
}
module link() {
    color("#d08b43") import("3dpr_link.stl");
}
module seated_cap() {
    translate([0, 0, 28.6]) rotate([0, 180, 0]) cap();
}
module section_slab() {
    translate([-width, -0.5, -1]) cube([2*width, 1, 30.6]);
}
if (view == "section") {
    // Sample a solid finger close to the end, clear of the joint hardware.
    offset = 135.0;
    color("#447f88") render() intersection() { section_slab(); translate([0, offset, 0]) base(); }
    color("#c4d1d1") render() intersection() { section_slab(); translate([0, offset, 0]) seated_cap(); }
} else if (view == "joint") {
    base();
    translate([0, length, 0]) base();
    translate([0, length, 0]) seated_cap();
    translate([0, length/2, 5.8]) link();
} else if (view == "parts") {
    base();
    translate([-width-24, 6, 0]) cap();
    translate([0, -length/2, 11.8]) link();
} else {
    base();
    // Cut away the near half of the seated lid to expose the channel and riser.
    color("#c4d1d1") render() intersection() {
        seated_cap();
        translate([-width, 0, -1]) cube([2*width, length, 30.6]);
    }
    translate([0, -length/2, 5.8]) link();
}
