// Edit copies here and run make_layered.bat. The 3MF carries material assignments.
copies = 5;
part_height = 9;
piece = "stack"; // [stack,part]
assert(copies >= 1 && floor(copies) == copies && copies * part_height <= 250);
module item() {
    include <3dpr.scad>
}
rotate([0,0,45])
    for (i=[0:(piece=="part" ? 0 : copies-1)])
        translate([0,0,i*part_height])
            color(i%2==0 ? "#00B1B7" : "#000000") item();
