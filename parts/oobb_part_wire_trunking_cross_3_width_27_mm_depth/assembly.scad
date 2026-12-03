// Select the assembled view to inspect the seated lid.
view = "parts"; // [parts, assembled]
color("#447f88") import("3dpr.stl", convexity=24);
if (view == "assembled") {
    color("#c4d1d1") translate([0,0,28.6]) rotate([0,180,0]) import("3dpr_cap.stl", convexity=24);
} else {
    color("#c4d1d1") translate([132.0,0,0]) mirror([1,0,0]) import("3dpr_cap.stl", convexity=24);
}
for (p = [[0.0, -45.0, 0, -1], [45.0, 0.0, 1, 0], [0.0, 45.0, 0, 1], [-45.0, 0.0, -1, 0]]) {
    color("#d08b43") translate([p[0],p[1],5.8])
        rotate([0,0,atan2(-p[2],p[3])]) import("3dpr_link.stl");
}
