// Each body is in print orientation.
piece = "all"; // [all, both, base, cap, joiner, screw_joiner]
if (piece == "base" || piece == "both" || piece == "all") trunking_base();
if (piece == "cap") trunking_cap();
if (piece == "both" || piece == "all") translate([112.10000000000001, 0, 0]) trunking_cap();
if (piece == "joiner") trunking_joiner();
if (piece == "all") translate([-63.900000000000006, 0, 0]) trunking_joiner();
if (piece == "screw_joiner") trunking_screw_joiner();
if (piece == "all") translate([-79.45, 0, 0]) trunking_screw_joiner();


// Assembly axes: X across the run, Y along it, Z up from the mounting surface.
module trunking_upright(piece, width, length, depth, fixings, lifter, gap, sill, wall, floor_t, roof, skirt,
                        lid_depth, barb, hook_gap, flare, preload, end_gap, end_length, radius, lap, lap_gap,
                        key_neck, key_head, key_t, key_gap, key_bump, key_x, end_notch, end_clearance,
                        stations=[], ports=[], fixing_top=5.3, puzzle_joint=true, run_hook_start=1.9) {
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
    ramp_start = run_style ? run_hook_start : 1.5;
    tip_drop = (ramp_start + inner_lid - side - nose_gap - finger_height*fit_slope)/(1-fit_slope);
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
    assert(length > gap && depth > sill && sill > floor_t);
    assert(!puzzle_joint || width > key_head + 2*wall + 4);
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
    // Parallel contours share corner centres, so the snap faces stay matched around the back.
    function end_contour(back, offset, front, mouth_extra=0, plain_front=undef) =
        let(rad=radius+offset, outer=side+offset,
            mouth=(is_undef(plain_front) ? outer : side+plain_front)+mouth_extra,
            right=concat([[mouth,front]], mouth_extra>0 && front<0 ? [[mouth,0]] : [],
                         is_undef(plain_front) ? [] :
                             [[mouth-mouth_extra*end_notch/(back-radius),end_notch]],
                         [for (i=[0:16]) [side-radius+rad*cos(i*90/16), back-radius+rad*sin(i*90/16)]]))
        concat(right,[for (i=[len(right)-1:-1:0]) [-right[i][0],right[i][1]]]);

    // Each row gives a height, the rear wall datum and the normal offset from that wall.
    module end_loft(rows, front=0, mouth_extra=0, plain_front=undef) {
        rings = [for (r=rows) end_contour(r[1],r[2],front,mouth_extra,plain_front)];
        n = len(rings[0]);
        last = len(rows)-1;
        points = [for (i=[0:last], p=rings[i]) [p[0],p[1],rows[i][0]]];
        faces = concat([[for (i=[0:n-1]) i]],
                       [for (k=[0:last-1], i=[0:n-1])
                           let(a=k*n+i, b=k*n+(i+1)%n) [a,a+n,b+n,b]],
                       [[for (i=[n-1:-1:0]) last*n+i]]);
        polyhedron(points,faces,convexity=12);
    }
    module hook(y0,y1,extra=0) {
        // Printed roof-down. The locking face grows inward at 45 degrees.
        z = roof+extra;
        along_run([[inner_lid+eps,z+ramp_start-eps], [tip,z+tip_drop],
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
        root = fixing_top+0.1+lifter-floor_t;
        across_run([[-root,floor_t-eps],[-fixing_top,lifter],[fixing_top,lifter],[root,floor_t-eps]],10.4);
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
                if (puzzle_joint) {
                    translate([key_x,0,0]) pad();
                    translate([key_x,length,0]) mirror([0,1,0]) pad();
                    translate([key_x,length,0]) key();
                }
                for (y=fixings) translate([0,y,0]) fixing_boss();
            }
            if (puzzle_joint) translate([key_x,0,0]) socket();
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
    // Set the upper rear wall inwards so the wrapped lid still ends at the one-unit datum.
    end_outer = outer_lid-side;
    rear = end_length-end_outer;
    // The lid can move towards the run until its locating tabs clear the open notches.
    base_rear = rear-(end_notch-end_clearance);
    rim_start = depth-1.85-barb;
    taper_start = rim_start-(end_length-base_rear);
    assert(run_style || (base_rear>radius && taper_start>floor_t && radius>wall && end_notch<rear-radius));
    module end_base() {
        difference() {
            union() {
                difference() {
                    end_loft([[0,end_length,0],[taper_start,end_length,0],[rim_start,base_rear,0],
                              [depth-1.85,base_rear,barb],[depth-1.5,base_rear,barb],[depth,base_rear,0.25]]);
                    end_loft([[floor_t,end_length,-wall],[taper_start,end_length,-wall],
                              [rim_start,base_rear,-wall],[depth+eps,base_rear,-wall]],-eps);
                }
                if (puzzle_joint) translate([key_x,0,0]) pad();
            }
            if (puzzle_joint) translate([key_x,0,0]) socket();
            // Open each stop towards the run. Only the shoulder at y=end_notch locates the tab.
            translate([-side-barb-eps,-eps,depth-end_notch])
                cube([width+2*barb+2*eps,end_notch+eps,end_notch+eps]);
            for (s=[-1,1]) scale([s,1,1]) translate([side,-eps,rim_start-eps])
                cube([barb+eps,end_notch+eps,depth-rim_start+2*eps]);
        }
    }
    module end_lid() {
        seat = cover_top-depth;
        front = -lap-end_gap;
        tab_length = end_notch - 2*end_clearance;
        mouth_extra = cover_outer-outer_lid;
        inner = inner_lid-side;
        tooth = tip-side;
        skirt_end = seat+lid_depth-roof;
        // One skirt follows the sides, both corner arcs and the closed back.
        difference() {
            linear_extrude(skirt_end) polygon(end_contour(rear,end_outer,front,mouth_extra));
            translate([-(cover_outer-skirt),front-eps,roof])
                cube([2*(cover_outer-skirt),-front+eps,seat-roof+eps]);
            end_loft([[seat,rear,inner],[seat+ramp_start,rear,inner],
                      [seat+tip_drop,rear,tooth],[seat+tip_drop+0.2,rear,tooth],
                      [seat+tip_drop+0.2+0.39*(inner-tooth),rear,inner],
                      [skirt_end+eps,rear,inner]],front-2*eps,mouth_extra+eps,inner);
        }
        for (s=[-1,1]) scale([s,1,1])
            translate([side-wall,end_clearance,seat-eps])
                cube([wall,tab_length,end_notch-end_clearance+eps]);
    }
    // Local +Y follows the run. The first port receives its tongue; outlets carry tongues.
    module port_frame(p, inlet=false) {
        translate([p[0],p[1],0]) rotate([0,0,atan2(-p[2],p[3])+(inlet ? 180 : 0)]) children();
    }
    module junction() {
        difference() {
            union() {
                difference() {
                    trunking_loft(stations,[[0,0],[0,rim_start],[barb,depth-1.85],
                                            [barb,depth-1.5],[0.25,depth]]);
                    trunking_loft(stations,[[-wall,floor_t],[-wall,depth+eps]],eps);
                }
                if (puzzle_joint) for(i=[0:len(ports)-1]) port_frame(ports[i],i==0) translate([key_x,0,0])
                    if(i==0) pad(); else { mirror([0,1,0]) pad(); key(); }
            }
            if (puzzle_joint) port_frame(ports[0],true) translate([key_x,0,0]) socket();
        }
    }
    module junction_lid() {
        seat=cover_top-depth;
        reach=lap+end_gap;
        extra=cover_outer-outer_lid;
        widened=[for(s=stations) let(d=(s[4]!=0 || s[5]!=0) ? extra : 0)
                 [s[0]+s[2]*d,s[1]+s[3]*d,s[2],s[3],s[4],s[5]]];
        inner=inner_lid-side;
        tooth=tip-side;
        top=seat+lid_depth-roof;
        assert(radius>outer_lid-side && radius>wall);
        mirror([1,0,0]) difference() {
            trunking_loft(widened,[[outer_lid-side,0],[outer_lid-side,top]],reach);
            trunking_loft(widened,[[inner,seat],[inner,seat+ramp_start],[tooth,seat+tip_drop],
                                   [tooth,seat+tip_drop+0.2],[inner,seat+tip_drop+0.2+0.39*(inner-tooth)],
                                   [inner,top+eps]],reach+eps);
            for(p=ports) port_frame(p) translate([-(cover_outer-skirt),0,roof])
                cube([2*(cover_outer-skirt),reach+eps,top]);
        }
    }
    if (piece=="junction") color("#447f88") junction();
    if (piece=="junction_lid") color("#c4d1d1") junction_lid();
    if (piece=="run") color("#447f88") run();
    if (piece=="run_lid") color("#c4d1d1") run_lid();
    if (piece=="end") color("#447f88") end_base();
    if (piece=="end_lid") color("#c4d1d1") end_lid();
    if (piece=="key") color("#d08b43") key();
}

// Closed horizontal contours, stacked at each change of the wall profile.
// Each station gives XY, its outward unit normal and its port extension vector.
module trunking_loft(stations, profile, reach=0) {
    n = len(stations);
    last = len(profile) - 1;
    points = [for (row = profile, s = stations)
        let(rear = len(row) > 2 && s[4] == 0 && s[5] == 0 ? row[2] : 0,
            side = len(row) > 3 ? row[3]*sign(s[0]) : 0)
        [s[0] + row[0]*s[2] + reach*s[4] + side, s[1] + row[0]*s[3] + reach*s[5] + rear, row[1]]];
    faces = concat(
        [[for (i = [0:n-1]) i]],
        [for (k = [0:last-1], i = [0:n-1])
            let(a=k*n+i, b=k*n+(i+1)%n) [a, a+n, b+n, b]],
        [[for (i = [n-1:-1:0]) last*n+i]]
    );
    polyhedron(points, faces, convexity=24);
}


module trunking_base() {
$fn = 50;


difference() {
	union() {
		trunking_upright(barb = 2.25, depth = 27, end_clearance = 0.5, end_gap = 0.2, end_length = 15.0, end_notch = 3.0, fixing_top = 5.3, fixings = [22.5, 52.5], flare = 3.0, floor_t = 1.6, gap = 15.0, hook_gap = 0.2, key_bump = 0.35, key_gap = 0.2, key_head = 9.0, key_neck = 4.0, key_t = 2.2, key_x = 11.25, lap = 3.0, lap_gap = 0.3, length = 75.0, lid_depth = 7.5, lifter = 3.6, piece = "junction", ports = [[0.0, -45.0, 0, -1], [45.0, 0.0, 1, 0], [0.0, 45.0, 0, 1], [-45.0, 0.0, -1, 0]], preload = 1.5, puzzle_joint = true, radius = 7, roof = 1.6, run_hook_start = 1.9, sill = 7.5, skirt = 1.6, stations = [[-29.5, -22.5, 0.0, -1.0, 0, 0], [-28.813880017693076, -22.533706913294623, -0.0980171403295606, -0.9951847266721969, 0, 0], [-28.1343677458871, -22.63450303717739, -0.19509032201612825, -0.9807852804032304, 0, 0], [-27.468007259218766, -22.801417649874537, -0.29028467725446233, -0.9569403357322088, 0, 0], [-26.82121597344437, -23.032843272420994, -0.3826834323650898, -0.9238795325112867, 0, 0], [-26.200222842218018, -23.326551149561514, -0.47139673682599764, -0.881921264348355, 0, 0], [-25.611008368862784, -23.679712713882182, -0.5555702330196022, -0.8314696123025452, 0, 0], [-25.05924701085448, -24.088926826460842, -0.6343932841636455, -0.773010453362737, 0, 0], [-24.550252531694166, -24.550252531694166, -0.7071067811865476, -0.7071067811865476, 0, 0], [-24.088926826460842, -25.05924701085448, -0.7730104533627369, -0.6343932841636455, 0, 0], [-23.679712713882182, -25.611008368862784, -0.8314696123025452, -0.5555702330196023, 0, 0], [-23.326551149561517, -26.200222842218015, -0.8819212643483549, -0.4713967368259978, 0, 0], [-23.032843272420994, -26.82121597344437, -0.9238795325112867, -0.38268343236508984, 0, 0], [-22.801417649874537, -27.468007259218766, -0.9569403357322089, -0.29028467725446233, 0, 0], [-22.63450303717739, -28.1343677458871, -0.9807852804032304, -0.19509032201612833, 0, 0], [-22.533706913294623, -28.813880017693073, -0.9951847266721968, -0.09801714032956077, 0, 0], [-22.5, -29.5, -1.0, -6.123233995736766e-17, 0, 0], [-22.5, -45.0, -1.0, -0.0, 0, -1], [22.5, -45.0, 1.0, -0.0, 0, -1], [22.5, -29.5, 1.0, -0.0, 0, 0], [22.533706913294623, -28.813880017693076, 0.9951847266721969, -0.0980171403295606, 0, 0], [22.63450303717739, -28.1343677458871, 0.9807852804032304, -0.19509032201612825, 0, 0], [22.801417649874537, -27.468007259218766, 0.9569403357322088, -0.29028467725446233, 0, 0], [23.032843272420994, -26.82121597344437, 0.9238795325112867, -0.3826834323650898, 0, 0], [23.326551149561514, -26.200222842218018, 0.881921264348355, -0.47139673682599764, 0, 0], [23.679712713882182, -25.611008368862784, 0.8314696123025452, -0.5555702330196022, 0, 0], [24.088926826460842, -25.05924701085448, 0.773010453362737, -0.6343932841636455, 0, 0], [24.550252531694166, -24.550252531694166, 0.7071067811865476, -0.7071067811865476, 0, 0], [25.05924701085448, -24.088926826460842, 0.6343932841636455, -0.7730104533627369, 0, 0], [25.611008368862784, -23.679712713882182, 0.5555702330196023, -0.8314696123025452, 0, 0], [26.200222842218015, -23.326551149561517, 0.4713967368259978, -0.8819212643483549, 0, 0], [26.82121597344437, -23.032843272420994, 0.38268343236508984, -0.9238795325112867, 0, 0], [27.468007259218766, -22.801417649874537, 0.29028467725446233, -0.9569403357322089, 0, 0], [28.1343677458871, -22.63450303717739, 0.19509032201612833, -0.9807852804032304, 0, 0], [28.813880017693073, -22.533706913294623, 0.09801714032956077, -0.9951847266721968, 0, 0], [29.5, -22.5, 6.123233995736766e-17, -1.0, 0, 0], [45.0, -22.5, 0.0, -1.0, 1, 0], [45.0, 22.5, 0.0, 1.0, 1, 0], [29.5, 22.5, 0.0, 1.0, 0, 0], [28.813880017693076, 22.533706913294623, 0.0980171403295606, 0.9951847266721969, 0, 0], [28.1343677458871, 22.63450303717739, 0.19509032201612825, 0.9807852804032304, 0, 0], [27.468007259218766, 22.801417649874537, 0.29028467725446233, 0.9569403357322088, 0, 0], [26.82121597344437, 23.032843272420994, 0.3826834323650898, 0.9238795325112867, 0, 0], [26.200222842218018, 23.326551149561514, 0.47139673682599764, 0.881921264348355, 0, 0], [25.611008368862784, 23.679712713882182, 0.5555702330196022, 0.8314696123025452, 0, 0], [25.05924701085448, 24.088926826460842, 0.6343932841636455, 0.773010453362737, 0, 0], [24.550252531694166, 24.550252531694166, 0.7071067811865476, 0.7071067811865476, 0, 0], [24.088926826460842, 25.05924701085448, 0.7730104533627369, 0.6343932841636455, 0, 0], [23.679712713882182, 25.611008368862784, 0.8314696123025452, 0.5555702330196023, 0, 0], [23.326551149561517, 26.200222842218015, 0.8819212643483549, 0.4713967368259978, 0, 0], [23.032843272420994, 26.82121597344437, 0.9238795325112867, 0.38268343236508984, 0, 0], [22.801417649874537, 27.468007259218766, 0.9569403357322089, 0.29028467725446233, 0, 0], [22.63450303717739, 28.1343677458871, 0.9807852804032304, 0.19509032201612833, 0, 0], [22.533706913294623, 28.813880017693073, 0.9951847266721968, 0.09801714032956077, 0, 0], [22.5, 29.5, 1.0, 6.123233995736766e-17, 0, 0], [22.5, 45.0, 1.0, -0.0, 0, 1], [-22.5, 45.0, -1.0, -0.0, 0, 1], [-22.5, 29.5, -1.0, 0.0, 0, 0], [-22.533706913294623, 28.813880017693076, -0.9951847266721969, 0.0980171403295606, 0, 0], [-22.63450303717739, 28.1343677458871, -0.9807852804032304, 0.19509032201612825, 0, 0], [-22.801417649874537, 27.468007259218766, -0.9569403357322088, 0.29028467725446233, 0, 0], [-23.032843272420994, 26.82121597344437, -0.9238795325112867, 0.3826834323650898, 0, 0], [-23.326551149561514, 26.200222842218018, -0.881921264348355, 0.47139673682599764, 0, 0], [-23.679712713882182, 25.611008368862784, -0.8314696123025452, 0.5555702330196022, 0, 0], [-24.088926826460842, 25.05924701085448, -0.773010453362737, 0.6343932841636455, 0, 0], [-24.550252531694166, 24.550252531694166, -0.7071067811865476, 0.7071067811865476, 0, 0], [-25.05924701085448, 24.088926826460842, -0.6343932841636455, 0.7730104533627369, 0, 0], [-25.611008368862784, 23.679712713882182, -0.5555702330196023, 0.8314696123025452, 0, 0], [-26.200222842218015, 23.326551149561517, -0.4713967368259978, 0.8819212643483549, 0, 0], [-26.82121597344437, 23.032843272420994, -0.38268343236508984, 0.9238795325112867, 0, 0], [-27.468007259218766, 22.801417649874537, -0.29028467725446233, 0.9569403357322089, 0, 0], [-28.1343677458871, 22.63450303717739, -0.19509032201612833, 0.9807852804032304, 0, 0], [-28.813880017693073, 22.533706913294623, -0.09801714032956077, 0.9951847266721968, 0, 0], [-29.5, 22.5, -6.123233995736766e-17, 1.0, 0, 0], [-45.0, 22.5, 0.0, 1.0, -1, 0], [-45.0, -22.5, 0.0, -1.0, -1, 0]], wall = 1.6, width = 45.0);
		translate(v = [-3.6500000000000004, -45.0, 0]) {
			cube(size = [7.300000000000001, 8.85, 3.6]);
		}
		translate(v = [36.150000000000006, -3.6500000000000004, 0]) {
			cube(size = [8.85, 7.300000000000001, 3.6]);
		}
		translate(v = [-3.6500000000000004, 36.150000000000006, 0]) {
			cube(size = [7.300000000000001, 8.85, 3.6]);
		}
		translate(v = [-45.0, -3.6500000000000004, 0]) {
			cube(size = [8.85, 7.300000000000001, 3.6]);
		}
		cylinder(h = 3.6, r = 5.2);
	}
	union() {
		translate(v = [0.0, -40.0, 0]) {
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
		translate(v = [40.0, 0.0, 0]) {
			rotate(a = [0, 0, 0]) {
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
		translate(v = [0.0, 40.0, 0]) {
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
		translate(v = [-40.0, 0.0, 0]) {
			rotate(a = [0, 0, 0]) {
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
		translate(v = [0, 0, 3.6]) {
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
		translate(v = [0.0, -40.0, 0]) {
			cylinder(h = 3.6, r = 1.8);
		}
		translate(v = [40.0, 0.0, 0]) {
			cylinder(h = 3.6, r = 1.8);
		}
		translate(v = [0.0, 40.0, 0]) {
			cylinder(h = 3.6, r = 1.8);
		}
		translate(v = [-40.0, 0.0, 0]) {
			cylinder(h = 3.6, r = 1.8);
		}
	}
}
}

module trunking_cap() {
$fn = 50;


difference() {
	union() {
		trunking_upright(barb = 2.25, depth = 27, end_clearance = 0.5, end_gap = 0.2, end_length = 15.0, end_notch = 3.0, fixing_top = 5.3, fixings = [22.5, 52.5], flare = 3.0, floor_t = 1.6, gap = 15.0, hook_gap = 0.2, key_bump = 0.35, key_gap = 0.2, key_head = 9.0, key_neck = 4.0, key_t = 2.2, key_x = 11.25, lap = 3.0, lap_gap = 0.3, length = 75.0, lid_depth = 7.5, lifter = 3.6, piece = "junction_lid", ports = [[0.0, -45.0, 0, -1], [45.0, 0.0, 1, 0], [0.0, 45.0, 0, 1], [-45.0, 0.0, -1, 0]], preload = 1.5, puzzle_joint = true, radius = 7, roof = 1.6, run_hook_start = 1.9, sill = 7.5, skirt = 1.6, stations = [[-29.5, -22.5, 0.0, -1.0, 0, 0], [-28.813880017693076, -22.533706913294623, -0.0980171403295606, -0.9951847266721969, 0, 0], [-28.1343677458871, -22.63450303717739, -0.19509032201612825, -0.9807852804032304, 0, 0], [-27.468007259218766, -22.801417649874537, -0.29028467725446233, -0.9569403357322088, 0, 0], [-26.82121597344437, -23.032843272420994, -0.3826834323650898, -0.9238795325112867, 0, 0], [-26.200222842218018, -23.326551149561514, -0.47139673682599764, -0.881921264348355, 0, 0], [-25.611008368862784, -23.679712713882182, -0.5555702330196022, -0.8314696123025452, 0, 0], [-25.05924701085448, -24.088926826460842, -0.6343932841636455, -0.773010453362737, 0, 0], [-24.550252531694166, -24.550252531694166, -0.7071067811865476, -0.7071067811865476, 0, 0], [-24.088926826460842, -25.05924701085448, -0.7730104533627369, -0.6343932841636455, 0, 0], [-23.679712713882182, -25.611008368862784, -0.8314696123025452, -0.5555702330196023, 0, 0], [-23.326551149561517, -26.200222842218015, -0.8819212643483549, -0.4713967368259978, 0, 0], [-23.032843272420994, -26.82121597344437, -0.9238795325112867, -0.38268343236508984, 0, 0], [-22.801417649874537, -27.468007259218766, -0.9569403357322089, -0.29028467725446233, 0, 0], [-22.63450303717739, -28.1343677458871, -0.9807852804032304, -0.19509032201612833, 0, 0], [-22.533706913294623, -28.813880017693073, -0.9951847266721968, -0.09801714032956077, 0, 0], [-22.5, -29.5, -1.0, -6.123233995736766e-17, 0, 0], [-22.5, -45.0, -1.0, -0.0, 0, -1], [22.5, -45.0, 1.0, -0.0, 0, -1], [22.5, -29.5, 1.0, -0.0, 0, 0], [22.533706913294623, -28.813880017693076, 0.9951847266721969, -0.0980171403295606, 0, 0], [22.63450303717739, -28.1343677458871, 0.9807852804032304, -0.19509032201612825, 0, 0], [22.801417649874537, -27.468007259218766, 0.9569403357322088, -0.29028467725446233, 0, 0], [23.032843272420994, -26.82121597344437, 0.9238795325112867, -0.3826834323650898, 0, 0], [23.326551149561514, -26.200222842218018, 0.881921264348355, -0.47139673682599764, 0, 0], [23.679712713882182, -25.611008368862784, 0.8314696123025452, -0.5555702330196022, 0, 0], [24.088926826460842, -25.05924701085448, 0.773010453362737, -0.6343932841636455, 0, 0], [24.550252531694166, -24.550252531694166, 0.7071067811865476, -0.7071067811865476, 0, 0], [25.05924701085448, -24.088926826460842, 0.6343932841636455, -0.7730104533627369, 0, 0], [25.611008368862784, -23.679712713882182, 0.5555702330196023, -0.8314696123025452, 0, 0], [26.200222842218015, -23.326551149561517, 0.4713967368259978, -0.8819212643483549, 0, 0], [26.82121597344437, -23.032843272420994, 0.38268343236508984, -0.9238795325112867, 0, 0], [27.468007259218766, -22.801417649874537, 0.29028467725446233, -0.9569403357322089, 0, 0], [28.1343677458871, -22.63450303717739, 0.19509032201612833, -0.9807852804032304, 0, 0], [28.813880017693073, -22.533706913294623, 0.09801714032956077, -0.9951847266721968, 0, 0], [29.5, -22.5, 6.123233995736766e-17, -1.0, 0, 0], [45.0, -22.5, 0.0, -1.0, 1, 0], [45.0, 22.5, 0.0, 1.0, 1, 0], [29.5, 22.5, 0.0, 1.0, 0, 0], [28.813880017693076, 22.533706913294623, 0.0980171403295606, 0.9951847266721969, 0, 0], [28.1343677458871, 22.63450303717739, 0.19509032201612825, 0.9807852804032304, 0, 0], [27.468007259218766, 22.801417649874537, 0.29028467725446233, 0.9569403357322088, 0, 0], [26.82121597344437, 23.032843272420994, 0.3826834323650898, 0.9238795325112867, 0, 0], [26.200222842218018, 23.326551149561514, 0.47139673682599764, 0.881921264348355, 0, 0], [25.611008368862784, 23.679712713882182, 0.5555702330196022, 0.8314696123025452, 0, 0], [25.05924701085448, 24.088926826460842, 0.6343932841636455, 0.773010453362737, 0, 0], [24.550252531694166, 24.550252531694166, 0.7071067811865476, 0.7071067811865476, 0, 0], [24.088926826460842, 25.05924701085448, 0.7730104533627369, 0.6343932841636455, 0, 0], [23.679712713882182, 25.611008368862784, 0.8314696123025452, 0.5555702330196023, 0, 0], [23.326551149561517, 26.200222842218015, 0.8819212643483549, 0.4713967368259978, 0, 0], [23.032843272420994, 26.82121597344437, 0.9238795325112867, 0.38268343236508984, 0, 0], [22.801417649874537, 27.468007259218766, 0.9569403357322089, 0.29028467725446233, 0, 0], [22.63450303717739, 28.1343677458871, 0.9807852804032304, 0.19509032201612833, 0, 0], [22.533706913294623, 28.813880017693073, 0.9951847266721968, 0.09801714032956077, 0, 0], [22.5, 29.5, 1.0, 6.123233995736766e-17, 0, 0], [22.5, 45.0, 1.0, -0.0, 0, 1], [-22.5, 45.0, -1.0, -0.0, 0, 1], [-22.5, 29.5, -1.0, 0.0, 0, 0], [-22.533706913294623, 28.813880017693076, -0.9951847266721969, 0.0980171403295606, 0, 0], [-22.63450303717739, 28.1343677458871, -0.9807852804032304, 0.19509032201612825, 0, 0], [-22.801417649874537, 27.468007259218766, -0.9569403357322088, 0.29028467725446233, 0, 0], [-23.032843272420994, 26.82121597344437, -0.9238795325112867, 0.3826834323650898, 0, 0], [-23.326551149561514, 26.200222842218018, -0.881921264348355, 0.47139673682599764, 0, 0], [-23.679712713882182, 25.611008368862784, -0.8314696123025452, 0.5555702330196022, 0, 0], [-24.088926826460842, 25.05924701085448, -0.773010453362737, 0.6343932841636455, 0, 0], [-24.550252531694166, 24.550252531694166, -0.7071067811865476, 0.7071067811865476, 0, 0], [-25.05924701085448, 24.088926826460842, -0.6343932841636455, 0.7730104533627369, 0, 0], [-25.611008368862784, 23.679712713882182, -0.5555702330196023, 0.8314696123025452, 0, 0], [-26.200222842218015, 23.326551149561517, -0.4713967368259978, 0.8819212643483549, 0, 0], [-26.82121597344437, 23.032843272420994, -0.38268343236508984, 0.9238795325112867, 0, 0], [-27.468007259218766, 22.801417649874537, -0.29028467725446233, 0.9569403357322089, 0, 0], [-28.1343677458871, 22.63450303717739, -0.19509032201612833, 0.9807852804032304, 0, 0], [-28.813880017693073, 22.533706913294623, -0.09801714032956077, 0.9951847266721968, 0, 0], [-29.5, 22.5, -6.123233995736766e-17, 1.0, 0, 0], [-45.0, 22.5, 0.0, 1.0, -1, 0], [-45.0, -22.5, 0.0, -1.0, -1, 0]], wall = 1.6, width = 45.0);
	}
	union();
}
}

module trunking_joiner() {
$fn = 50;


difference() {
	union() {
		trunking_upright(barb = 2.25, depth = 27, end_clearance = 0.5, end_gap = 0.2, end_length = 15.0, end_notch = 3.0, fixing_top = 5.3, fixings = [22.5, 52.5], flare = 3.0, floor_t = 1.6, gap = 15.0, hook_gap = 0.2, key_bump = 0.35, key_gap = 0.2, key_head = 9.0, key_neck = 4.0, key_t = 2.2, key_x = 11.25, lap = 3.0, lap_gap = 0.3, length = 75.0, lid_depth = 7.5, lifter = 3.6, piece = "key", preload = 1.5, puzzle_joint = true, radius = 7, roof = 1.6, run_hook_start = 1.9, sill = 7.5, skirt = 1.6, wall = 1.6, width = 45.0);
	}
	union();
}
}

module trunking_screw_joiner() {
$fn = 50;

difference() {
	union() {
		translate(v = [-4.7, -9.9, 0]) {
			cube(size = [9.4, 19.8, 3.75]);
		}
	}
	union() {
		translate(v = [0, -5.0, 0]) {
			rotate(a = [180, 0, 0]) {
				difference() {
					union() {
						translate(v = [0, 0, -2.0]) {
							cylinder(h = 2.0, r = 1.5);
						}
						translate(v = [0, 0, -1.9]) {
							cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
						}
						translate(v = [0, 0, -2.0]) {
							cylinder(h = 2.0, r = 1.8);
						}
						translate(v = [0, 0, -2.0]) {
							cylinder(h = 2.0, r = 1.5);
						}
					}
					union();
				}
			}
		}
		translate(v = [0, 5.0, 0]) {
			rotate(a = [180, 0, 0]) {
				difference() {
					union() {
						translate(v = [0, 0, -2.0]) {
							cylinder(h = 2.0, r = 1.5);
						}
						translate(v = [0, 0, -1.9]) {
							cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
						}
						translate(v = [0, 0, -2.0]) {
							cylinder(h = 2.0, r = 1.8);
						}
						translate(v = [0, 0, -2.0]) {
							cylinder(h = 2.0, r = 1.5);
						}
					}
					union();
				}
			}
		}
		translate(v = [-3.9000000000000004, -9.1, 2.0]) {
			cube(size = [7.800000000000001, 18.2, 1.85]);
		}
	}
}
}
