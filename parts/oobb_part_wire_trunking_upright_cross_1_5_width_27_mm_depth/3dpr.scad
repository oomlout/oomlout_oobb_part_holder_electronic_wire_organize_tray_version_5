// Each body is in print orientation.
piece = "all"; // [all, both, base, cap, joiner, screw_joiner, assembled]
if (piece == "assembled") {
  let($trunking_seated=true) trunking_base();
  translate([0,0,30.5]) rotate([0,180,0]) trunking_cap();
}
if (piece == "base" || piece == "both" || piece == "all") trunking_base();
if (piece == "cap") trunking_cap();
if (piece == "both" || piece == "all") translate([85.42, 0, 0]) trunking_cap();
if (piece == "joiner") trunking_joiner();
if (piece == "all") translate([-48.47, -10.7, 0]) trunking_joiner();
if (piece == "all") translate([-48.47, 10.7, 0]) trunking_joiner();
if (piece == "screw_joiner") trunking_screw_joiner();
if (piece == "all") translate([-61.93, 0, 0]) trunking_screw_joiner();


// Assembly axes: X across the run, Y along it, Z up from the mounting surface.
module trunking_upright(piece, width, length, depth, gap, sill, wall, floor_t, roof, skirt,
                        lid_depth, barb, hook_gap, flare, preload, end_gap, end_length, radius, lap, lap_gap,
                        key_neck, key_head, key_t, key_gap, key_bump, key_x, end_notch, end_clearance,
                        stations=[], ports=[], puzzle_joint=true, run_hook_start=1.9,
                        neck_reach=1.2, lobe_length=1.4,
                        paired_sockets=false, compact_key=false, solid_span=0, slot_angle=45,
                        interlock_depth=undef, wall_inset=undef, catch_edge_inset=undef,
                        sill_extra=0, sill_overlap=5, adapter_half=[0,0], adapter_top=0,
                        integral_end=false, end_deck=3.25, screw_inset=5, driver_diameter=7.8,
                        relief_width=0, relief_inset=12, rise_corner=0, rise_arm=15, base_down=false) {
    eps = 0.02;
    side = width/2;
    run_style = piece=="run" || piece=="run_lid";
    finger_height = depth-sill;
    free_slope = flare/finger_height;
    // At the retaining crest, the compressed finger, barb, running clearance and lid skirt
    // fit exactly inside the base footprint. Both outside lid faces are flat.
    flush_lid = paired_sockets && piece!="key";
    wide_snap = flush_lid && !is_undef(interlock_depth) && !is_undef(wall_inset);
    edge_catch = wide_snap && !is_undef(catch_edge_inset);
    // Draw the solid sill gently inboard above the floor. A vertical seated finger then
    // needs exactly the free splay in travel, even with a skirt and barb inside the footprint.
    finger_root = flush_lid ? side-skirt-hook_gap-(wide_snap ? wall : barb) : side;
    seated_slope = flush_lid ? 0 : (flare-preload)/finger_height;
    fit_slope = run_style ? seated_slope : 0;
    nose_gap = flush_lid ? hook_gap/2 : (run_style ? 0 : end_clearance);
    inner_lid = flush_lid ? side-skirt : side + (finger_height-1.85)*fit_slope + barb + (run_style ? hook_gap : end_clearance);
    outer_lid = inner_lid + skirt;
    // Intersect the 45 degree lid ramp with the wall at its fitted inclination.
    deep_snap = flush_lid && !is_undef(interlock_depth);
    // The lower edge of the rib is located from the open skirt edge.
    throat = wide_snap ? side-wall_inset : undef;
    rib_height = edge_catch ? 0.6 : 0.2;
    catch_depth = edge_catch ? lid_depth-roof-catch_edge_inset-rib_height : interlock_depth;
    snap_overlap = wide_snap ? inner_lid-throat : 0;
    ramp_start = wide_snap ? catch_depth-(inner_lid-throat) :
                 deep_snap ? interlock_depth-(inner_lid-finger_root-nose_gap) : (run_style ? run_hook_start : 1.5);
    tip_drop = wide_snap ? catch_depth :
               (ramp_start + inner_lid - finger_root - nose_gap - finger_height*fit_slope)/(1-fit_slope);
    tip = wide_snap ? throat : finger_root + (finger_height-tip_drop)*fit_slope + nose_gap;
    lead_drop = wide_snap ? lid_depth-roof-tip_drop-0.2 : 0.39*(inner_lid-tip);
    pad_top = key_t + 0.15;
    neck = key_neck/2;
    head = key_head/2;
    head_start = neck_reach + head - neck;
    head_end = head_start + lobe_length;
    nose = head_end + head;
    pad_length = nose + key_gap + 1.1 + pad_top - floor_t;
    slit = compact_key ? min(0.6,key_neck/4) : 0.9;
    // Keep the centre solid and put the detents near the flexible ends.
    slit_start = neck_reach - 0.5;
    detent_start = max(head_start,head_end-1.4);
    detent_clearance = compact_key ? 0.06 : 0.14;
    cover_top = depth + 2*roof + lap_gap;
    cover_outer = side + (finger_height-1.85)*seated_slope + barb + hook_gap + 2*skirt + lap_gap;
    assert(length > gap && depth > sill && sill > floor_t);
    assert(!edge_catch || (catch_edge_inset >= 0 && ramp_start > 0));
    assert(!puzzle_joint || width > key_head + 2*wall + 4);
    assert(piece=="key" || ((flush_lid || (flare >= preload && preload > 0)) && free_slope < 1));
    assert(piece=="key" || (barb > hook_gap && lead_drop > 0 && tip_drop + 0.2 + lead_drop <= lid_depth-roof+eps));
    assert(key_bump > key_gap && key_neck > slit && (compact_key || (key_t >= 2 && key_neck > 2)));
    assert(key_head > key_neck && (compact_key || floor_t < pad_top));
    assert(end_clearance > 0 && end_clearance < barb && end_notch > 2*end_clearance);
    assert(2*pad_length < length && (integral_end || pad_length < end_length-wall) && radius < end_length);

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
                   [tip,z+tip_drop+rib_height],
                   [inner_lid+eps,z+tip_drop+rib_height+(edge_catch ? 0 : lead_drop)]],y0,y1);
    }

    module puzzle_plan(clearance=0) {
        points = [[neck,0],[neck,neck_reach],[head,head_start],[head,head_end],[0,nose],
                  [-head,head_end],[-head,head_start],[-neck,neck_reach],[-neck,0],
                  [-neck,-neck_reach],[-head,-head_start],[-head,-head_end],[0,-nose],
                  [head,-head_end],[head,-head_start],[neck,-neck_reach]];
        offset(delta=clearance) polygon(points);
    }
    module key() {
        difference() {
            union() {
                linear_extrude(key_t) puzzle_plan();
                for (sx=[-1,1], sy=[-1,1]) scale([sx,sy,1])
                    along_run([[head-eps,0.3],[head+key_bump,compact_key ? 0.7 : 0.95],
                               [head+key_bump,compact_key ? 0.9 : 1.2],[head-eps,compact_key ? 1.3 : 1.7]],
                              detent_start+0.15,head_end-0.15);
            }
            // Separate spring fingers on both lobes compress as the key enters.
            for (s=[-1,1]) scale([1,s,1]) translate([-slit/2,slit_start,-eps])
                cube([slit,nose+1,key_t+2*eps]);
        }
    }
    module pad() {
        across_run([[0,floor_t-eps],[pad_length,floor_t-eps],
                    [pad_length-(pad_top-floor_t),pad_top],[0,pad_top]],key_head+2*(key_gap+1.4));
    }
    module socket() {
        translate([0,0,-eps]) linear_extrude(pad_top+2*eps) puzzle_plan(key_gap);
        for (sx=[-1,1],sy=[-1,1]) scale([sx,sy,1])
            translate([head-eps,detent_start,0.25])
                cube([key_bump+detent_clearance,head_end-detent_start,compact_key ? 1.1 : 1.55]);
    }
    module run_ends() {
        for (end=[0,1], x=[-key_x,key_x])
            translate([x,end*length,0]) scale([1,end==0 ? 1 : -1,1]) children();
    }
    module rise_port(upper) {
        if (upper) translate([0,rise_corner,rise_corner]) rotate([90,0,0]) children();
        else children();
    }
    // The two legs share the 45-degree joint plane. A small overlap fuses the miter.
    module rise_leg(profile, upper) {
        rise_port(upper) scale([1,upper ? -1 : 1,1]) intersection() {
            along_run(profile,-rise_arm,rise_corner+2*eps);
            across_run([[-rise_arm-eps,-eps],[rise_corner,-eps],[rise_corner,eps],
                        [rise_corner-cover_top,cover_top+eps],[-rise_arm-eps,cover_top+eps]],width+2*eps);
        }
    }
    module rise_base(profile) {
        difference() {
            union() {
                for(upper=[false,true]) rise_leg(profile,upper);
                if (!compact_key) for(upper=[false,true],s=[-1,1]) rise_port(upper)
                    translate([s*key_x,upper ? rise_arm : -rise_arm,0])
                        scale([1,upper ? -1 : 1,1]) pad();
            }
            for(upper=[false,true],s=[-1,1]) rise_port(upper)
                translate([s*key_x,upper ? rise_arm : -rise_arm,0]) socket();
        }
    }
    module rise_cover() {
        skirt_edge=depth+roof-lid_depth;
        // The corner skirt clears the crest. Retaining teeth sit at the two straight ports.
        section=[[-side,skirt_edge],[-side,cover_top],[side,cover_top],[side,skirt_edge],
                 [inner_lid,skirt_edge],[inner_lid,depth],[-inner_lid,depth],[-inner_lid,skirt_edge]];
        for(upper=[false,true]) {
            rise_leg(section,upper);
            rise_port(upper) {
                for(s=[-1,1]) scale([s,1,1]) {
                    translate([0,0,depth]) mirror([0,0,1])
                        hook(upper ? 1.5 : -rise_arm, upper ? rise_arm : -1.5,-roof);
                }
                translate([0,upper ? rise_arm : -rise_arm,cover_top])
                    scale([1,upper ? -1 : 1,-1])
                        linear_extrude(roof)
                            translate([-side-lap_gap-skirt,-lap-end_gap])
                                square([width+2*(lap_gap+skirt),lap+end_gap+skirt]);
                for(s=[-1,1]) scale([s,1,1])
                    translate([side+lap_gap,-skirt+(upper ? rise_arm : -rise_arm-lap-end_gap+skirt),skirt_edge])
                        cube([skirt,lap+end_gap+skirt,cover_top-skirt_edge]);
            }
        }
    }
    module run() {
        // Extrude each U as one outline so the flat wall and barb share vertices.
        // Assembly view uses the nominal seated contour. Print geometry uses the free contour.
        // Closed corner walls carry the nominal seated profile; the lid flexes over them.
        seated = flush_lid && (!run_style || (!is_undef($trunking_seated) && $trunking_seated));
        function face(drop) = finger_root + (finger_height-drop)*(seated ? seated_slope : free_slope);
        root = flush_lid ? [[side,0],[side,floor_t],[finger_root,sill]] : [[side,0],[side,sill]];
        inside = [[finger_root-wall,sill],[side-wall,floor_t]];
        undercut = deep_snap ? catch_depth : 2.35;
        crest = deep_snap ? undercut-barb : 1.85;
        assert(!deep_snap || ((wide_snap || crest > 1.5) && ramp_start > 0 && undercut < finger_height));
        // The pressed crest just clears the lid nose. When seated it springs back by
        // snap_overlap. Both displacements are specified at the widest point of the tooth.
        // The crest meets the skirt where the ridge's locking face begins.
        crest_drop = wide_snap ? ramp_start : 0;
        // Nominal cantilever displacement from the fixed floor, normalized at the crest.
        // The upper lead-in translates with the crest as the shaft bends.
        function travel(drop, stroke) = let(t=min(1,(depth-drop-floor_t)/(depth-crest_drop-floor_t)))
            stroke*t*t*(3-t)/2;
        // The base-down tooth prints in its seated position, with a 45 degree underside.
        seated_stroke = wide_snap && !base_down ? barb-snap_overlap : 0;
        stroke = !wide_snap ? 0 : !is_undef($trunking_snap_stroke) ? $trunking_snap_stroke : seated ? seated_stroke : 0;
        function free_point(x,drop) = [x-travel(drop,stroke),depth-drop];
        function fitted_point(x,drop) = free_point(x+travel(drop,seated_stroke),drop);
        // The seated shaft ends at the ridge nose; its free position includes the preload.
        neck_height = depth-undercut-rib_height;
        neck_x = wide_snap ? throat+travel(undercut+rib_height,seated_stroke) : 0;
        // In the free part this is one straight face from the floor to the retaining neck.
        // Include the sill station in the flexed contour on both sides of every open slot.
        function shaft_x(z) = side+(neck_x-side)*(z-floor_t)/(neck_height-floor_t);
        function shaft_segment(z0,z1) = stroke==0 ? [[shaft_x(z1),z1]] :
            [for(i=[1:4]) let(z=z0+(z1-z0)*i/4) free_point(shaft_x(z),depth-z)];
        // The flat print has a plumb shaft and a short bevel only at the latch.
        shoulder = base_down ? neck_height-wall_inset : undef;
        assert(!base_down || (wide_snap && shoulder>sill && slot_angle==0));
        lower = base_down ? [[side,floor_t],[side,sill]] :
                wide_snap ? concat([[side,floor_t]],shaft_segment(floor_t,sill)) : [];
        whole_wall = !wide_snap ? [] : base_down ?
            [[side,floor_t],free_point(side,depth-shoulder),free_point(throat,depth-neck_height)] :
            stroke==0 ? [[side,floor_t],[neck_x,neck_height]] :
            concat(lower,shaft_segment(sill,neck_height));
        // Both seated endpoints come from the cap's 45-degree locking face.
        // In the free part the rim starts inside the throat so the ridge first contacts the ramp.
        tooth_outer = wide_snap ? concat(whole_wall, [fitted_point(throat,tip_drop),
                    fitted_point(inner_lid,crest_drop), free_point(throat-hook_gap,0)]) : [];
        // Offset normal to each face, meeting adjacent offsets at their miter.
        // Intersect the two end offsets with the horizontal floor and rim planes.
        function inward(a,b) = let(d=b-a) [-d[1],d[0]]/norm(d);
        function inside_point(p,i,thickness=wall) = let(last=len(p)-1,
            n1=inward(p[max(0,i-1)],p[max(1,i)]),
            n2=inward(p[min(last-1,i)],p[min(last,i+1)]))
            p[i] + (i==0 || i==last ? [thickness/n1[0],0] : thickness*(n1+n2)/(1+n1*n2));
        assert(!wide_snap || (0 < snap_overlap && snap_overlap < barb && crest_drop > 0 &&
               neck_height > sill && throat-wall-travel(undercut,barb) > 0));
        finger = wide_snap ? concat([[side,0]], tooth_outer,
                        [for(i=[len(tooth_outer)-1:-1:0]) inside_point(tooth_outer,i)])
            : concat(root, [[face(undercut),depth-undercut],
                  [face(crest)+barb,depth-crest],[face(1.5)+barb,depth-1.5],
                  [face(0)+0.25,depth],[face(0)-wall,depth]], inside);
        rail = concat(root,inside);
        function channel(p) = concat(p,[for(i=[len(p)-1:-1:0]) [-p[i][0],p[i][1]]]);
        pitch = solid_span + gap;
        // Measured at the rim. The next finger grows from the sill in upright print orientation.
        setback = finger_height*tan(slot_angle);
        function sill_outline(thickness) = concat([for(i=[0:len(lower)-1]) inside_point(lower,i,wall/2)],
                                                  [for(i=[len(lower)-1:-1:0]) inside_point(lower,i,thickness)]);
        module reinforced_span(start,stop) {
            // Taper the added lines into the neighbouring fingers in upright print orientation.
            a=max(0,start-sill_overlap);
            b=min(length,stop+sill_overlap);
            left=a+(a>0 ? sill_extra : 0);
            right=b-(b<length ? sill_extra : 0);
            for(s=[-1,1]) scale([s,1,1]) {
                along_run(sill_outline(wall+sill_extra),left,right);
                if (left>a) hull() {
                    along_run(sill_outline(wall-eps),a,a+eps);
                    along_run(sill_outline(wall+sill_extra),left,left+eps);
                }
                if (right<b) hull() {
                    along_run(sill_outline(wall+sill_extra),right-eps,right);
                    along_run(sill_outline(wall-eps),b-eps,b);
                }
            }
        }
        module sill_reinforcement() {
            difference() {
                union() {
                    // The first 5 mm completes the overlap across the preceding terminal slot.
                    reinforced_span(0,0);
                    reinforced_span(length-gap,length);
                    if (solid_span>0 && solid_span+2*gap<length)
                        for(start=[solid_span:pitch:length-2*gap-eps])
                            reinforced_span(start-setback,start+gap-setback);
                }
                for(y=[0,length]) translate([-adapter_half[0],y-adapter_half[1],0])
                    cube([2*adapter_half[0],2*adapter_half[1],adapter_top]);
            }
        }
        assert(solid_span == 0 || (solid_span > setback && (base_down || slot_angle >= 45) && slot_angle < 90));
        if (piece=="rise") rise_base(channel(finger));
        else if (!run_style && wide_snap)
            fitting_base(tooth_outer,[for(i=[0:len(tooth_outer)-1]) inside_point(tooth_outer,i)]);
        else difference() {
            union() {
                along_run(channel(finger),0,wide_snap ? length : length-gap);
                if (wide_snap && sill_extra>0) sill_reinforcement();
                if (!wide_snap) along_run(channel(rail),length-gap,length);
                if (paired_sockets) {
                    if (!compact_key) run_ends() pad();
                } else if (puzzle_joint) {
                    translate([key_x,0,0]) pad();
                    translate([key_x,length,0]) mirror([0,1,0]) pad();
                    translate([key_x,length,0]) key();
                }
            }
            if (paired_sockets) run_ends() socket();
            else if (puzzle_joint) translate([key_x,0,0]) socket();
            // Cut the final opening square through the continuous tapered walls.
            if (wide_snap) translate([-side-barb-eps,length-gap,sill])
                cube([width+2*(barb+eps),gap+eps,finger_height+eps]);
            if (solid_span > 0 && solid_span + 2*gap < length)
                for (start=[solid_span:pitch:length-2*gap-eps])
                    across_run([[start-setback,sill],[start+gap-setback,sill],
                                [start+gap+eps*tan(slot_angle),depth+eps],
                                [start+eps*tan(slot_angle),depth+eps]], width+2*(flare+barb+wall));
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
    assert(integral_end || (piece!="end" && piece!="end_lid") || (base_rear>radius && taper_start>floor_t && radius>wall && end_notch<rear-radius));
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
    closed_end = piece=="end" || piece=="end_lid";
    mouths = closed_end ? [[0,0,0,-1]] : ports;
    // Rows specify the normal offset from the mounting footprint and the section height.
    module fitting_contour(rows, reach=0) {
        if (closed_end) end_loft([for(r=rows) [r[1],end_length,r[0]]],-reach);
        else trunking_loft(stations,rows,reach);
    }
    module fitting_sockets() {
        for(p=mouths) port_frame(p,true) for(s=[-1,1]) translate([s*key_x,0,0]) children();
    }
    module fitting_base(outside,inside) {
        outer_rows=[for(p=outside) [p[0]-side,p[1]]];
        inner_rows=[for(p=inside) [p[0]-side,p[1]]];
        difference() {
            union() {
                difference() {
                    fitting_contour(concat([[0,0]],outer_rows));
                    fitting_contour(concat(inner_rows,[[inner_rows[len(inner_rows)-1][0],depth+eps]]),eps);
                }
                if (!compact_key) fitting_sockets() pad();
            }
            fitting_sockets() socket();
            if (closed_end) translate([-side,-eps,depth-end_notch])
                cube([width,end_notch+eps,end_notch+eps]);
        }
    }
    module mouth_hood(top) {
        hood_inner=side+lap_gap;
        hood_outer=hood_inner+skirt;
        for(p=mouths) port_frame(p) {
            translate([-hood_outer,-skirt,0]) cube([2*hood_outer,lap+end_gap+skirt,roof]);
            for(s=[-1,1]) scale([s,1,1]) translate([hood_inner,-skirt,0])
                cube([skirt,lap+end_gap+skirt,top]);
        }
    }
    module terminal() {
        difference() {
            union() {
                fitting_contour([[0,0],[0,cover_top]]);
                translate([0,0,cover_top]) mirror([0,0,1]) mouth_hood(cover_top-depth+lid_depth-roof);
            }
            // The adapter slides in through the mouth. The floor bridges between its two banks
            // when printed roof down; the end-side skirt bears directly on this nut seat.
            translate([-adapter_half[0],-eps,end_deck])
                cube([2*adapter_half[0],adapter_half[1]+eps,cover_top-roof-end_deck]);
            translate([0,screw_inset,cover_top-roof-eps]) cylinder(d=driver_diameter,h=roof+2*eps,$fn=48);
            fitting_sockets() socket();
        }
    }
    module fitting_cover() {
        seat=cover_top-depth;
        top=seat+lid_depth-roof;
        inner=inner_lid-side;
        nose_offset=tip-side;
        difference() {
            fitting_contour([[0,0],[0,top]]);
            fitting_contour([[inner,seat],[inner,seat+ramp_start],
                            [nose_offset,seat+tip_drop],[nose_offset,top+eps]],eps);
            // Keep the retaining ridge on the flexible straight tabs. The corner skirts
            // can pass the base crest without forcing a curved wall to open.
            if (relief_width>0) difference() {
                fitting_contour([[inner,seat],[inner,top+eps]],eps);
                for(p=mouths) port_frame(p,true)
                    translate([-side-eps,-eps,0]) cube([width+2*eps,relief_inset+eps,top+2*eps]);
            }
            // Two rounded-root slots per arm isolate its latch from the rigid corner.
            if (relief_width>0) for(p=mouths) port_frame(p,true) for(s=[-1,1]) scale([s,1,1])
                translate([tip-eps,relief_inset,seat+relief_width]) {
                    translate([0,-relief_width/2,0]) cube([side-tip+2*eps,relief_width,top]);
                    rotate([0,90,0]) cylinder(d=relief_width,h=side-tip+2*eps,$fn=24);
                }
        }
        mouth_hood(top);
        // Stops sit in open-front notches at the two sides of the end plate.
        if (closed_end) for(s=[-1,1]) scale([s,1,1])
            translate([throat-hook_gap-wall-barb+snap_overlap,end_clearance,seat-eps])
                cube([wall+end_clearance,end_notch-2*end_clearance,end_notch-end_clearance+eps]);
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
    if (piece=="junction") color("#447f88") if(wide_snap) run(); else junction();
    if (piece=="junction_lid") color("#c4d1d1") if(wide_snap) mirror([1,0,0]) fitting_cover(); else junction_lid();
    if (piece=="run") color("#447f88") run();
    if (piece=="run_lid") color("#c4d1d1") run_lid();
    if (piece=="rise") color("#447f88") run();
    if (piece=="rise_lid") color("#c4d1d1") rise_cover();
    if (piece=="end") color("#447f88") if(integral_end) terminal(); else if(wide_snap) run(); else end_base();
    if (piece=="end_lid") color("#c4d1d1") if(wide_snap) fitting_cover(); else end_lid();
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
		trunking_upright(barb = 3.0, catch_edge_inset = 0.0, compact_key = true, depth = 27, end_clearance = 0.5, end_gap = 0.2, end_length = 15.0, end_notch = 3.0, flare = 0.0, floor_t = 1.6, gap = 15.0, hook_gap = 0.2, interlock_depth = 5.0, key_bump = 0.26, key_gap = 0.18, key_head = 5.0, key_neck = 3.0, key_t = 2.4, key_x = 7.04, lap = 3.0, lap_gap = 0.3, length = 75.0, lid_depth = 10.5, lobe_length = 2.2, neck_reach = 2.0, paired_sockets = true, piece = "junction", ports = [[0.0, -33.75, 0, -1], [33.75, 0.0, 1, 0], [0.0, 33.75, 0, 1], [-33.75, 0.0, -1, 0]], preload = 1.5, puzzle_joint = true, radius = 7, roof = 1.6, run_hook_start = 1.9, sill = 7.5, skirt = 0.82, stations = [[-18.25, -11.25, 0.0, -1.0, 0, 0], [-17.563880017693076, -11.283706913294623, -0.0980171403295606, -0.9951847266721969, 0, 0], [-16.8843677458871, -11.384503037177387, -0.19509032201612825, -0.9807852804032304, 0, 0], [-16.218007259218766, -11.551417649874537, -0.29028467725446233, -0.9569403357322088, 0, 0], [-15.571215973444371, -11.782843272420994, -0.3826834323650898, -0.9238795325112867, 0, 0], [-14.950222842218016, -12.076551149561514, -0.47139673682599764, -0.881921264348355, 0, 0], [-14.361008368862784, -12.429712713882182, -0.5555702330196022, -0.8314696123025452, 0, 0], [-13.809247010854481, -12.838926826460842, -0.6343932841636455, -0.773010453362737, 0, 0], [-13.300252531694166, -13.300252531694166, -0.7071067811865476, -0.7071067811865476, 0, 0], [-12.838926826460842, -13.809247010854481, -0.7730104533627369, -0.6343932841636455, 0, 0], [-12.429712713882182, -14.361008368862784, -0.8314696123025452, -0.5555702330196023, 0, 0], [-12.076551149561515, -14.950222842218015, -0.8819212643483549, -0.4713967368259978, 0, 0], [-11.782843272420994, -15.571215973444371, -0.9238795325112867, -0.38268343236508984, 0, 0], [-11.551417649874537, -16.218007259218766, -0.9569403357322089, -0.29028467725446233, 0, 0], [-11.384503037177387, -16.8843677458871, -0.9807852804032304, -0.19509032201612833, 0, 0], [-11.283706913294623, -17.563880017693073, -0.9951847266721968, -0.09801714032956077, 0, 0], [-11.25, -18.25, -1.0, -6.123233995736766e-17, 0, 0], [-11.25, -33.75, -1.0, -0.0, 0, -1], [11.25, -33.75, 1.0, -0.0, 0, -1], [11.25, -18.25, 1.0, -0.0, 0, 0], [11.283706913294623, -17.563880017693076, 0.9951847266721969, -0.0980171403295606, 0, 0], [11.384503037177387, -16.8843677458871, 0.9807852804032304, -0.19509032201612825, 0, 0], [11.551417649874537, -16.218007259218766, 0.9569403357322088, -0.29028467725446233, 0, 0], [11.782843272420994, -15.571215973444371, 0.9238795325112867, -0.3826834323650898, 0, 0], [12.076551149561514, -14.950222842218016, 0.881921264348355, -0.47139673682599764, 0, 0], [12.429712713882182, -14.361008368862784, 0.8314696123025452, -0.5555702330196022, 0, 0], [12.838926826460842, -13.809247010854481, 0.773010453362737, -0.6343932841636455, 0, 0], [13.300252531694166, -13.300252531694166, 0.7071067811865476, -0.7071067811865476, 0, 0], [13.809247010854481, -12.838926826460842, 0.6343932841636455, -0.7730104533627369, 0, 0], [14.361008368862784, -12.429712713882182, 0.5555702330196023, -0.8314696123025452, 0, 0], [14.950222842218015, -12.076551149561515, 0.4713967368259978, -0.8819212643483549, 0, 0], [15.571215973444371, -11.782843272420994, 0.38268343236508984, -0.9238795325112867, 0, 0], [16.218007259218766, -11.551417649874537, 0.29028467725446233, -0.9569403357322089, 0, 0], [16.8843677458871, -11.384503037177387, 0.19509032201612833, -0.9807852804032304, 0, 0], [17.563880017693073, -11.283706913294623, 0.09801714032956077, -0.9951847266721968, 0, 0], [18.25, -11.25, 6.123233995736766e-17, -1.0, 0, 0], [33.75, -11.25, 0.0, -1.0, 1, 0], [33.75, 11.25, 0.0, 1.0, 1, 0], [18.25, 11.25, 0.0, 1.0, 0, 0], [17.563880017693076, 11.283706913294623, 0.0980171403295606, 0.9951847266721969, 0, 0], [16.8843677458871, 11.384503037177387, 0.19509032201612825, 0.9807852804032304, 0, 0], [16.218007259218766, 11.551417649874537, 0.29028467725446233, 0.9569403357322088, 0, 0], [15.571215973444371, 11.782843272420994, 0.3826834323650898, 0.9238795325112867, 0, 0], [14.950222842218016, 12.076551149561514, 0.47139673682599764, 0.881921264348355, 0, 0], [14.361008368862784, 12.429712713882182, 0.5555702330196022, 0.8314696123025452, 0, 0], [13.809247010854481, 12.838926826460842, 0.6343932841636455, 0.773010453362737, 0, 0], [13.300252531694166, 13.300252531694166, 0.7071067811865476, 0.7071067811865476, 0, 0], [12.838926826460842, 13.809247010854481, 0.7730104533627369, 0.6343932841636455, 0, 0], [12.429712713882182, 14.361008368862784, 0.8314696123025452, 0.5555702330196023, 0, 0], [12.076551149561515, 14.950222842218015, 0.8819212643483549, 0.4713967368259978, 0, 0], [11.782843272420994, 15.571215973444371, 0.9238795325112867, 0.38268343236508984, 0, 0], [11.551417649874537, 16.218007259218766, 0.9569403357322089, 0.29028467725446233, 0, 0], [11.384503037177387, 16.8843677458871, 0.9807852804032304, 0.19509032201612833, 0, 0], [11.283706913294623, 17.563880017693073, 0.9951847266721968, 0.09801714032956077, 0, 0], [11.25, 18.25, 1.0, 6.123233995736766e-17, 0, 0], [11.25, 33.75, 1.0, -0.0, 0, 1], [-11.25, 33.75, -1.0, -0.0, 0, 1], [-11.25, 18.25, -1.0, 0.0, 0, 0], [-11.283706913294623, 17.563880017693076, -0.9951847266721969, 0.0980171403295606, 0, 0], [-11.384503037177387, 16.8843677458871, -0.9807852804032304, 0.19509032201612825, 0, 0], [-11.551417649874537, 16.218007259218766, -0.9569403357322088, 0.29028467725446233, 0, 0], [-11.782843272420994, 15.571215973444371, -0.9238795325112867, 0.3826834323650898, 0, 0], [-12.076551149561514, 14.950222842218016, -0.881921264348355, 0.47139673682599764, 0, 0], [-12.429712713882182, 14.361008368862784, -0.8314696123025452, 0.5555702330196022, 0, 0], [-12.838926826460842, 13.809247010854481, -0.773010453362737, 0.6343932841636455, 0, 0], [-13.300252531694166, 13.300252531694166, -0.7071067811865476, 0.7071067811865476, 0, 0], [-13.809247010854481, 12.838926826460842, -0.6343932841636455, 0.7730104533627369, 0, 0], [-14.361008368862784, 12.429712713882182, -0.5555702330196023, 0.8314696123025452, 0, 0], [-14.950222842218015, 12.076551149561515, -0.4713967368259978, 0.8819212643483549, 0, 0], [-15.571215973444371, 11.782843272420994, -0.38268343236508984, 0.9238795325112867, 0, 0], [-16.218007259218766, 11.551417649874537, -0.29028467725446233, 0.9569403357322089, 0, 0], [-16.8843677458871, 11.384503037177387, -0.19509032201612833, 0.9807852804032304, 0, 0], [-17.563880017693073, 11.283706913294623, -0.09801714032956077, 0.9951847266721968, 0, 0], [-18.25, 11.25, -6.123233995736766e-17, 1.0, 0, 0], [-33.75, 11.25, 0.0, 1.0, -1, 0], [-33.75, -11.25, 0.0, -1.0, -1, 0]], wall = 0.82, wall_inset = 3.0, width = 22.5);
		translate(v = [-3.6500000000000004, -33.75, 0]) {
			cube(size = [7.300000000000001, 8.85, 5.0]);
		}
		translate(v = [24.9, -3.6500000000000004, 0]) {
			cube(size = [8.85, 7.300000000000001, 5.0]);
		}
		translate(v = [-3.6500000000000004, 24.9, 0]) {
			cube(size = [7.300000000000001, 8.85, 5.0]);
		}
		translate(v = [-33.75, -3.6500000000000004, 0]) {
			cube(size = [8.85, 7.300000000000001, 5.0]);
		}
	}
	union() {
		translate(v = [0.0, -28.75, 0]) {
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
		translate(v = [28.75, 0.0, 0]) {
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
		translate(v = [0.0, 28.75, 0]) {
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
		translate(v = [-28.75, 0.0, 0]) {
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
		translate(v = [0.0, -28.75, 0]) {
			cylinder(h = 5.0, r = 1.8);
		}
		translate(v = [28.75, 0.0, 0]) {
			cylinder(h = 5.0, r = 1.8);
		}
		translate(v = [0.0, 28.75, 0]) {
			cylinder(h = 5.0, r = 1.8);
		}
		translate(v = [-28.75, 0.0, 0]) {
			cylinder(h = 5.0, r = 1.8);
		}
		translate(v = [0, 0, -0.02]) {
			cylinder(h = 1.6400000000000001, r = 3.25);
		}
	}
}
}

module trunking_cap() {
$fn = 50;


difference() {
	union() {
		trunking_upright(barb = 3.0, catch_edge_inset = 0.0, compact_key = true, depth = 27, end_clearance = 0.5, end_gap = 0.2, end_length = 15.0, end_notch = 3.0, flare = 0.0, floor_t = 1.6, gap = 15.0, hook_gap = 0.2, interlock_depth = 5.0, key_bump = 0.26, key_gap = 0.18, key_head = 5.0, key_neck = 3.0, key_t = 2.4, key_x = 7.04, lap = 3.0, lap_gap = 0.3, length = 75.0, lid_depth = 10.5, lobe_length = 2.2, neck_reach = 2.0, paired_sockets = true, piece = "junction_lid", ports = [[0.0, -33.75, 0, -1], [33.75, 0.0, 1, 0], [0.0, 33.75, 0, 1], [-33.75, 0.0, -1, 0]], preload = 1.5, puzzle_joint = true, radius = 7, relief_inset = 12.0, relief_width = 1.2, roof = 1.6, run_hook_start = 1.9, sill = 7.5, skirt = 0.82, stations = [[-18.25, -11.25, 0.0, -1.0, 0, 0], [-17.563880017693076, -11.283706913294623, -0.0980171403295606, -0.9951847266721969, 0, 0], [-16.8843677458871, -11.384503037177387, -0.19509032201612825, -0.9807852804032304, 0, 0], [-16.218007259218766, -11.551417649874537, -0.29028467725446233, -0.9569403357322088, 0, 0], [-15.571215973444371, -11.782843272420994, -0.3826834323650898, -0.9238795325112867, 0, 0], [-14.950222842218016, -12.076551149561514, -0.47139673682599764, -0.881921264348355, 0, 0], [-14.361008368862784, -12.429712713882182, -0.5555702330196022, -0.8314696123025452, 0, 0], [-13.809247010854481, -12.838926826460842, -0.6343932841636455, -0.773010453362737, 0, 0], [-13.300252531694166, -13.300252531694166, -0.7071067811865476, -0.7071067811865476, 0, 0], [-12.838926826460842, -13.809247010854481, -0.7730104533627369, -0.6343932841636455, 0, 0], [-12.429712713882182, -14.361008368862784, -0.8314696123025452, -0.5555702330196023, 0, 0], [-12.076551149561515, -14.950222842218015, -0.8819212643483549, -0.4713967368259978, 0, 0], [-11.782843272420994, -15.571215973444371, -0.9238795325112867, -0.38268343236508984, 0, 0], [-11.551417649874537, -16.218007259218766, -0.9569403357322089, -0.29028467725446233, 0, 0], [-11.384503037177387, -16.8843677458871, -0.9807852804032304, -0.19509032201612833, 0, 0], [-11.283706913294623, -17.563880017693073, -0.9951847266721968, -0.09801714032956077, 0, 0], [-11.25, -18.25, -1.0, -6.123233995736766e-17, 0, 0], [-11.25, -33.75, -1.0, -0.0, 0, -1], [11.25, -33.75, 1.0, -0.0, 0, -1], [11.25, -18.25, 1.0, -0.0, 0, 0], [11.283706913294623, -17.563880017693076, 0.9951847266721969, -0.0980171403295606, 0, 0], [11.384503037177387, -16.8843677458871, 0.9807852804032304, -0.19509032201612825, 0, 0], [11.551417649874537, -16.218007259218766, 0.9569403357322088, -0.29028467725446233, 0, 0], [11.782843272420994, -15.571215973444371, 0.9238795325112867, -0.3826834323650898, 0, 0], [12.076551149561514, -14.950222842218016, 0.881921264348355, -0.47139673682599764, 0, 0], [12.429712713882182, -14.361008368862784, 0.8314696123025452, -0.5555702330196022, 0, 0], [12.838926826460842, -13.809247010854481, 0.773010453362737, -0.6343932841636455, 0, 0], [13.300252531694166, -13.300252531694166, 0.7071067811865476, -0.7071067811865476, 0, 0], [13.809247010854481, -12.838926826460842, 0.6343932841636455, -0.7730104533627369, 0, 0], [14.361008368862784, -12.429712713882182, 0.5555702330196023, -0.8314696123025452, 0, 0], [14.950222842218015, -12.076551149561515, 0.4713967368259978, -0.8819212643483549, 0, 0], [15.571215973444371, -11.782843272420994, 0.38268343236508984, -0.9238795325112867, 0, 0], [16.218007259218766, -11.551417649874537, 0.29028467725446233, -0.9569403357322089, 0, 0], [16.8843677458871, -11.384503037177387, 0.19509032201612833, -0.9807852804032304, 0, 0], [17.563880017693073, -11.283706913294623, 0.09801714032956077, -0.9951847266721968, 0, 0], [18.25, -11.25, 6.123233995736766e-17, -1.0, 0, 0], [33.75, -11.25, 0.0, -1.0, 1, 0], [33.75, 11.25, 0.0, 1.0, 1, 0], [18.25, 11.25, 0.0, 1.0, 0, 0], [17.563880017693076, 11.283706913294623, 0.0980171403295606, 0.9951847266721969, 0, 0], [16.8843677458871, 11.384503037177387, 0.19509032201612825, 0.9807852804032304, 0, 0], [16.218007259218766, 11.551417649874537, 0.29028467725446233, 0.9569403357322088, 0, 0], [15.571215973444371, 11.782843272420994, 0.3826834323650898, 0.9238795325112867, 0, 0], [14.950222842218016, 12.076551149561514, 0.47139673682599764, 0.881921264348355, 0, 0], [14.361008368862784, 12.429712713882182, 0.5555702330196022, 0.8314696123025452, 0, 0], [13.809247010854481, 12.838926826460842, 0.6343932841636455, 0.773010453362737, 0, 0], [13.300252531694166, 13.300252531694166, 0.7071067811865476, 0.7071067811865476, 0, 0], [12.838926826460842, 13.809247010854481, 0.7730104533627369, 0.6343932841636455, 0, 0], [12.429712713882182, 14.361008368862784, 0.8314696123025452, 0.5555702330196023, 0, 0], [12.076551149561515, 14.950222842218015, 0.8819212643483549, 0.4713967368259978, 0, 0], [11.782843272420994, 15.571215973444371, 0.9238795325112867, 0.38268343236508984, 0, 0], [11.551417649874537, 16.218007259218766, 0.9569403357322089, 0.29028467725446233, 0, 0], [11.384503037177387, 16.8843677458871, 0.9807852804032304, 0.19509032201612833, 0, 0], [11.283706913294623, 17.563880017693073, 0.9951847266721968, 0.09801714032956077, 0, 0], [11.25, 18.25, 1.0, 6.123233995736766e-17, 0, 0], [11.25, 33.75, 1.0, -0.0, 0, 1], [-11.25, 33.75, -1.0, -0.0, 0, 1], [-11.25, 18.25, -1.0, 0.0, 0, 0], [-11.283706913294623, 17.563880017693076, -0.9951847266721969, 0.0980171403295606, 0, 0], [-11.384503037177387, 16.8843677458871, -0.9807852804032304, 0.19509032201612825, 0, 0], [-11.551417649874537, 16.218007259218766, -0.9569403357322088, 0.29028467725446233, 0, 0], [-11.782843272420994, 15.571215973444371, -0.9238795325112867, 0.3826834323650898, 0, 0], [-12.076551149561514, 14.950222842218016, -0.881921264348355, 0.47139673682599764, 0, 0], [-12.429712713882182, 14.361008368862784, -0.8314696123025452, 0.5555702330196022, 0, 0], [-12.838926826460842, 13.809247010854481, -0.773010453362737, 0.6343932841636455, 0, 0], [-13.300252531694166, 13.300252531694166, -0.7071067811865476, 0.7071067811865476, 0, 0], [-13.809247010854481, 12.838926826460842, -0.6343932841636455, 0.7730104533627369, 0, 0], [-14.361008368862784, 12.429712713882182, -0.5555702330196023, 0.8314696123025452, 0, 0], [-14.950222842218015, 12.076551149561515, -0.4713967368259978, 0.8819212643483549, 0, 0], [-15.571215973444371, 11.782843272420994, -0.38268343236508984, 0.9238795325112867, 0, 0], [-16.218007259218766, 11.551417649874537, -0.29028467725446233, 0.9569403357322089, 0, 0], [-16.8843677458871, 11.384503037177387, -0.19509032201612833, 0.9807852804032304, 0, 0], [-17.563880017693073, 11.283706913294623, -0.09801714032956077, 0.9951847266721968, 0, 0], [-18.25, 11.25, -6.123233995736766e-17, 1.0, 0, 0], [-33.75, 11.25, 0.0, 1.0, -1, 0], [-33.75, -11.25, 0.0, -1.0, -1, 0]], wall = 0.82, wall_inset = 3.0, width = 22.5);
	}
	union();
}
}

module trunking_joiner() {
$fn = 50;


difference() {
	union() {
		trunking_upright(barb = 3.0, compact_key = true, depth = 27, end_clearance = 0.5, end_gap = 0.2, end_length = 15.0, end_notch = 3.0, flare = 0.0, floor_t = 1.6, gap = 15.0, hook_gap = 0.2, key_bump = 0.26, key_gap = 0.18, key_head = 5.0, key_neck = 3.0, key_t = 2.4, key_x = 7.04, lap = 3.0, lap_gap = 0.3, length = 75.0, lid_depth = 10.5, lobe_length = 2.2, neck_reach = 2.0, paired_sockets = true, piece = "key", preload = 1.5, puzzle_joint = true, radius = 7, roof = 1.6, run_hook_start = 1.9, sill = 7.5, skirt = 0.82, wall = 0.82, width = 22.5);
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
