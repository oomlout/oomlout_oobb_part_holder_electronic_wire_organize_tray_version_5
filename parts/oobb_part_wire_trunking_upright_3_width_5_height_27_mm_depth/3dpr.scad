// Each body is in print orientation. Select joiner to print extra copies.
piece = "all"; // [all, both, base, cap, joiner]
if (piece == "base" || piece == "both" || piece == "all") trunking_base();
if (piece == "cap") trunking_cap();
if (piece == "both" || piece == "all") translate([61.8, 0, 0]) trunking_cap();
if (piece == "joiner") trunking_joiner();
if (piece == "all") translate([-38.6, 0, 0]) trunking_joiner();


// Assembly axes: X across the run, Y along it, Z up from the mounting surface.
module trunking_upright(piece, width, length, depth, fixings, lifter, gap, sill, wall, floor_t, roof, skirt,
                        lid_depth, barb, hook_gap, flare, preload, end_gap, end_length, radius, lap, lap_gap,
                        key_neck, key_head, key_t, key_gap, key_bump, key_x, end_notch, end_clearance) {
    eps = 0.02;
    side = width/2;
    run_style = piece=="run" || piece=="run_lid";
    finger_height = depth-sill;
    free_slope = flare/finger_height;
    seated_slope = (flare-preload)/finger_height;
    fit_slope = run_style ? seated_slope : 0;
    nose_gap = run_style ? 0 : end_clearance;
    inner_lid = side + (finger_height-1.85)*fit_slope + barb + (run_style ? hook_gap : end_clearance);
    outer_lid = inner_lid + skirt;
    // Intersect the 45 degree lid ramp with the wall at its fitted inclination.
    tip_drop = (1.9 + inner_lid - side - nose_gap - finger_height*fit_slope)/(1-fit_slope);
    tip = side + (finger_height-tip_drop)*fit_slope + nose_gap;
    pad_top = key_t + 0.15;
    neck = key_neck/2;
    head = key_head/2;
    head_start = 1.2 + head - neck;
    head_end = head_start + 1.4;
    nose = head_end + head;
    pad_length = nose + key_gap + 1.1 + pad_top - floor_t;
    cover_top = depth + 2*roof + lap_gap;
    cover_outer = side + (finger_height-1.85)*seated_slope + barb + hook_gap + 2*skirt + lap_gap;
    assert(length > gap && depth > sill && sill > floor_t && width > key_head + 2*wall + 4);
    assert(flare >= preload && preload > 0 && free_slope < 1);
    assert(barb > hook_gap && tip_drop + 0.2 + 0.39*(inner_lid-tip) <= lid_depth-roof);
    assert(key_bump > key_gap && key_t >= 2 && key_neck > 2 && key_head > key_neck);
    assert(floor_t < pad_top && lifter > floor_t);
    assert(end_clearance > 0 && end_clearance < barb && end_notch > 2*end_clearance);
    assert(2*pad_length < length && pad_length < end_length-wall && radius < end_length);

    // An X/Z profile extruded from y0 to y1.
    module along_run(points, y0, y1) {
        translate([0,y1,0]) rotate([90,0,0]) linear_extrude(y1-y0) polygon(points);
    }
    // A Y/Z section extruded across X. Its sloping ends support the upright print.
    module across_run(points, span) {
        translate([-span/2,0,0]) rotate([90,0,90]) linear_extrude(span) polygon(points);
    }
    module end_outline(half_width, front, back, r) {
        hull() {
            translate([-half_width,front]) square([2*half_width,eps]);
            for (s=[-1,1]) translate([s*(half_width-r),back-r]) circle(r=r,$fn=64);
        }
    }
    module end_rim(y0, y1) {
        // Each flat-printed end rail grows on a 45 degree face.
        along_run([[side-eps,depth-1.85-barb],[side+barb,depth-1.85],
                   [side+barb,depth-1.5],[side+0.25,depth],[side-eps,depth]], y0, y1);
    }
    module hook(y0,y1,extra=0) {
        // Printed roof-down. The locking face grows inward at 45 degrees.
        z = roof+extra;
        along_run([[inner_lid+eps,z+1.9-eps], [tip,z+tip_drop],
                   [tip,z+tip_drop+0.2],[inner_lid+eps,z+tip_drop+0.2+0.39*(inner_lid-tip)]],y0,y1);
    }

    module puzzle_plan(clearance=0) {
        points = [[neck,0],[neck,1.2],[head,head_start],[head,head_end],[0,nose],
                  [-head,head_end],[-head,head_start],[-neck,1.2],[-neck,0],
                  [-neck,-1.2],[-head,-head_start],[-head,-head_end],[0,-nose],
                  [head,-head_end],[head,-head_start],[neck,-1.2]];
        offset(delta=clearance) polygon(points);
    }
    module key() {
        difference() {
            union() {
                linear_extrude(key_t) puzzle_plan();
                for (sx=[-1,1], sy=[-1,1]) scale([sx,sy,1])
                    along_run([[head-eps,0.3],[head+key_bump,0.95],
                               [head+key_bump,1.2],[head-eps,1.7]], head_start+0.15,head_end-0.15);
            }
            // Separate spring fingers on both lobes compress as the key enters.
            for (s=[-1,1]) scale([1,s,1]) translate([-0.45,0.7,-eps])
                cube([0.9,nose+1,key_t+2*eps]);
        }
    }
    module pad() {
        across_run([[0,floor_t-eps],[pad_length,floor_t-eps],
                    [pad_length-(pad_top-floor_t),pad_top],[0,pad_top]],key_head+2*(key_gap+1.4));
    }
    module socket() {
        translate([0,0,-eps]) linear_extrude(pad_top+2*eps) puzzle_plan(key_gap);
        for (sx=[-1,1],sy=[-1,1]) scale([sx,sy,1])
            translate([head-eps,head_start,0.25])
                cube([key_bump+0.14,head_end-head_start,1.55]);
    }
    module fixing_boss() {
        root = 5.4+lifter-floor_t;
        across_run([[-root,floor_t-eps],[-5.3,lifter],[5.3,lifter],[root,floor_t-eps]],10.4);
    }
    module run() {
        // Extrude each U as one outline so the flat wall and barb share vertices.
        function face(drop) = side + (finger_height-drop)*free_slope;
        finger = [[side,0],[side,sill],[face(2.35),depth-2.35],
                  [face(1.85)+barb,depth-1.85],[face(1.5)+barb,depth-1.5],
                  [face(0)+0.25,depth],[face(0)-wall,depth],
                  [side-wall,sill],[side-wall,floor_t]];
        rail = [[side,0],[side,sill],[side-wall,sill],[side-wall,floor_t]];
        function channel(p) = concat(p,[for(i=[len(p)-1:-1:0]) [-p[i][0],p[i][1]]]);
        difference() {
            union() {
                along_run(channel(finger),0,length-gap);
                along_run(channel(rail),length-gap,length);
                translate([key_x,0,0]) pad();
                translate([key_x,length,0]) mirror([0,1,0]) pad();
                translate([key_x,length,0]) key();
                for (y=fixings) translate([0,y,0]) fixing_boss();
            }
            translate([key_x,0,0]) socket();
        }
    }
    module run_lid() {
        a = -length/2+end_gap;
        b = length/2-end_gap;
        translate([-outer_lid,a,0]) cube([2*outer_lid,b-a,roof]);
        for (s=[-1,1]) scale([s,1,1]) {
            translate([inner_lid,a,0]) cube([skirt,b-a,lid_depth]);
            hook(a,b);
        }
    }
    hook_end = end_length-radius-0.5;
    stop_y = hook_end/2;
    assert(end_notch < hook_end && end_notch > end_clearance);
    module end_base() {
        difference() {
            union() {
                difference() {
                    linear_extrude(depth) end_outline(side,0,end_length,radius);
                    translate([0,0,floor_t]) linear_extrude(depth)
                        end_outline(side-wall,-eps,end_length-wall,radius-wall);
                }
                for (s=[-1,1]) scale([s,1,1]) end_rim(0,hook_end);
                translate([key_x,0,0]) pad();
            }
            translate([key_x,0,0]) socket();
            for (s=[-1,1]) scale([s,1,1])
                translate([side-wall-eps,stop_y-end_notch/2,depth-end_notch])
                    cube([wall+barb+2*eps,end_notch,end_notch+eps]);
        }
    }
    module end_lid() {
        seat = cover_top-depth;
        front = -lap-end_gap;
        tab_length = end_notch - 2*end_clearance;
        // A wide, open lip covers the adjoining run lid without capturing it.
        difference() {
            linear_extrude(lid_depth+roof+lap_gap) end_outline(cover_outer,front,end_length,radius);
            translate([-(cover_outer-skirt),front-eps,roof])
                cube([2*(cover_outer-skirt),-front+eps,lid_depth+lap_gap+eps]);
            translate([-cover_outer-1,0,seat]) cube([2*cover_outer+2,end_length+1,lid_depth+1]);
        }
        for (s=[-1,1]) scale([s,1,1]) {
            translate([inner_lid,0,seat]) cube([skirt,hook_end,lid_depth-roof]);
            hook(0,hook_end,seat-roof);
            translate([side-wall,stop_y-tab_length/2,seat-eps])
                cube([wall,tab_length,end_notch-end_clearance+eps]);
        }
    }
    if (piece=="run") color("#447f88") run();
    if (piece=="run_lid") color("#c4d1d1") run_lid();
    if (piece=="end") color("#447f88") end_base();
    if (piece=="end_lid") color("#c4d1d1") end_lid();
    if (piece=="key") color("#d08b43") key();
}


module trunking_base() {
$fn = 50;


difference() {
	union() {
		translate(v = [0, 13.5, 0]) {
			rotate(a = [90, 0, 0]) {
				difference() {
					union() {
						trunking_upright(barb = 2.25, depth = 27, end_clearance = 0.5, end_gap = 0.2, end_length = 15.0, end_notch = 3.0, fixings = [22.5, 52.5], flare = 3.0, floor_t = 1.6, gap = 15.0, hook_gap = 0.2, key_bump = 0.35, key_gap = 0.2, key_head = 9.0, key_neck = 4.0, key_t = 2.2, key_x = 11.25, lap = 3.0, lap_gap = 0.3, length = 75.0, lid_depth = 7.5, lifter = 3.6, piece = "run", preload = 1.5, radius = 7, roof = 1.6, sill = 7.5, skirt = 1.6, wall = 1.6, width = 45.0);
						translate(v = [-3.6500000000000004, 0.0, 0]) {
							cube(size = [7.300000000000001, 8.85, 3.6]);
						}
						translate(v = [-3.6500000000000004, 66.15, 0]) {
							cube(size = [7.300000000000001, 8.85, 3.6]);
						}
					}
					union() {
						translate(v = [0.0, 5.0, 0]) {
							rotate(a = [0, 0, 90]) {
								difference() {
									union() {
										linear_extrude(height = 3.0) {
											polygon(points = [[3.4619999999999997, 0.0], [1.7310000000000003, 2.9981799479017264], [-1.7309999999999992, 2.9981799479017264], [-3.4619999999999997, 4.2397272186481365e-16], [-1.7310000000000014, -2.998179947901726], [1.7309999999999977, -2.9981799479017277]]);
										}
									}
									union();
								}
							}
						}
						translate(v = [0.0, 70.0, 0]) {
							rotate(a = [0, 0, 90]) {
								difference() {
									union() {
										linear_extrude(height = 3.0) {
											polygon(points = [[3.4619999999999997, 0.0], [1.7310000000000003, 2.9981799479017264], [-1.7309999999999992, 2.9981799479017264], [-3.4619999999999997, 4.2397272186481365e-16], [-1.7310000000000014, -2.998179947901726], [1.7309999999999977, -2.9981799479017277]]);
										}
									}
									union();
								}
							}
						}
						translate(v = [0, 22.5, 3.6]) {
							rotate(a = [0, 0, 0]) {
								difference() {
									union() {
										translate(v = [0, 0, -3.6]) {
											cylinder(h = 3.6, r = 1.5);
										}
										translate(v = [0, 0, -1.9]) {
											cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
										}
										translate(v = [0, 0, -3.6]) {
											cylinder(h = 3.6, r = 1.8);
										}
										translate(v = [0, 0, -3.6]) {
											cylinder(h = 3.6, r = 1.5);
										}
									}
									union();
								}
							}
						}
						translate(v = [0, 52.5, 3.6]) {
							rotate(a = [0, 0, 0]) {
								difference() {
									union() {
										translate(v = [0, 0, -3.6]) {
											cylinder(h = 3.6, r = 1.5);
										}
										translate(v = [0, 0, -1.9]) {
											cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
										}
										translate(v = [0, 0, -3.6]) {
											cylinder(h = 3.6, r = 1.8);
										}
										translate(v = [0, 0, -3.6]) {
											cylinder(h = 3.6, r = 1.5);
										}
									}
									union();
								}
							}
						}
						translate(v = [0.0, 5.0, 0]) {
							cylinder(h = 3.6, r = 1.8);
						}
						translate(v = [0.0, 70.0, 0]) {
							cylinder(h = 3.6, r = 1.8);
						}
					}
				}
			}
		}
	}
	union();
}
}

module trunking_cap() {
$fn = 50;


difference() {
	union() {
		trunking_upright(barb = 2.25, depth = 27, end_clearance = 0.5, end_gap = 0.2, end_length = 15.0, end_notch = 3.0, fixings = [22.5, 52.5], flare = 3.0, floor_t = 1.6, gap = 15.0, hook_gap = 0.2, key_bump = 0.35, key_gap = 0.2, key_head = 9.0, key_neck = 4.0, key_t = 2.2, key_x = 11.25, lap = 3.0, lap_gap = 0.3, length = 75.0, lid_depth = 7.5, lifter = 3.6, piece = "run_lid", preload = 1.5, radius = 7, roof = 1.6, sill = 7.5, skirt = 1.6, wall = 1.6, width = 45.0);
	}
	union();
}
}

module trunking_joiner() {
$fn = 50;


difference() {
	union() {
		trunking_upright(barb = 2.25, depth = 27, end_clearance = 0.5, end_gap = 0.2, end_length = 15.0, end_notch = 3.0, fixings = [22.5, 52.5], flare = 3.0, floor_t = 1.6, gap = 15.0, hook_gap = 0.2, key_bump = 0.35, key_gap = 0.2, key_head = 9.0, key_neck = 4.0, key_t = 2.2, key_x = 11.25, lap = 3.0, lap_gap = 0.3, length = 75.0, lid_depth = 7.5, lifter = 3.6, piece = "key", preload = 1.5, radius = 7, roof = 1.6, sill = 7.5, skirt = 1.6, wall = 1.6, width = 45.0);
	}
	union();
}
}
