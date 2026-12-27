$fn = 50;

// In service X spans the base, Y follows the inlet and Z starts at the board.
module trunking_zip_tie_cap(h,t,roof,inner,top,step,arm,tip,seat,tab,relief,
                            spans,stations,ports,hub,length,window,overlap,fit,
                            clip,bite,end_gap,print_gap,piece=0,toe=[]) {
    eps = .02;
    foot = inner+t;
    wide = top>foot+eps;
    centre = window[0];
    zc = window[2]+window[3]/2;
    module along(start,len_y) {
        translate([0,start+len_y,0]) rotate([90,0,0]) linear_extrude(len_y) children();
    }
    module sides() {
        for (s=[-1,1]) scale([s,1,1]) children();
    }
    module upright_hook(y) {
        // The 45-degree print ramp grows from the sidewall at the start
        // of the skipped tie seat. Its foot cams the wall out on insertion.
        start = y-tab/2;
        intersection() {
            along(start,tab)
                polygon([[arm,.35],[tip,seat-.42],[tip,seat],[arm,seat+arm-tip],
                         [arm,7],[inner+.2,7],[inner+.2,.35]]);
            linear_extrude(h) polygon([[inner+.08,start],[foot,start],[foot,start+tab],
                                        [inner+.08-tab,start+tab]]);
        }
    }
    module run(a,b) {
        difference() {
            along(a,b-a) union() {
                translate([-top,h-roof]) square([2*top,roof]);
                for (s=[-1,1]) scale([s,1]) {
                    if (wide)
                        polygon([[inner,0],[foot,0],[foot,step],[top,step],[top,h],
                                 [top-t,h],[top-t,step+t],[inner,step+t]]);
                    else if (len(toe)>0)
                        polygon(concat(toe,[[inner,h],[foot,h],[foot,0]]));
                    else translate([inner,0]) square([t,h]);
                }
            }
            // Only the two external seams receive junction clips.
            for (y=[centre,length-centre]) sides()
                translate([top-t-eps,y-window[1]/2,window[2]])
                    cube([t+2*eps,window[1],window[3]]);
        }
        sides() for (y=stations) if (y>a && y<b) upright_hook(y);
    }
    // The junction roof is the print surface. Hollow the union of all arms
    // in one operation, leaving an uninterrupted cable route through the hub.
    inside = top+fit;
    outside = inside+t;
    ceiling = h+fit;
    ledge = step+t;
    module port(a) {
        rotate([0,0,a]) children();
    }
    module path(w,reach) {
        for (a=ports) port(a) translate([-w,-w]) square([2*w,w+reach]);
    }
    module sleeve() {
        difference() {
            linear_extrude(ceiling+roof) path(outside,hub+overlap);
            translate([0,0,-eps]) linear_extrude(ceiling+eps) path(inside,hub+overlap+eps);
            for (a=ports) port(a) sides() {
                // Leave the skirt at the seam, clear of the straight step.
                translate([inside-eps,hub-end_gap,-eps])
                    cube([t+2*eps,overlap+end_gap+eps,ledge+eps]);
                // Two open-ended cuts isolate each spring, on every arm.
                for (s=[-1,1])
                    translate([inside-eps,hub+centre+s*(clip+relief)/2-relief/2,ledge-eps])
                        cube([t+2*eps,relief,ceiling-ledge-.8]);
            }
        }
    }
    module junction() {
        sleeve();
        for (a=ports) port(a) sides() {
            // Return the wide skirt to the base without a floating ledge.
            if (wide) along(hub-end_gap-t,t)
                polygon([[foot+fit,0],[inside+.2,0],[inside+.2,ceiling+.2],
                         [inside,ceiling+.2],[foot+fit,ledge]]);
            // A two-sided cam snaps into the window in the straight cap.
            x = top-bite;
            r = fit+bite;
            along(hub+centre-clip/2,clip)
                polygon([[inside+.2,zc-r-.15],[x,zc-.15],[x,zc+.15],[inside+.2,zc+r+.15]]);
        }
    }
    if (hub>0) translate([0,0,ceiling+roof]) rotate([180,0,0]) translate([0,hub,0]) junction();
    else for (i=[0:len(spans)-1]) if (piece==0 || piece==i+1)
        translate([piece==0 ? i*(2*top+print_gap) : 0,0,0])
            rotate([90,0,0]) translate([0,-spans[i][0],0]) run(spans[i][0],spans[i][1]);
}


difference() {
	union() {
		trunking_zip_tie_cap(arm = 13.75, bite = 0.9, clip = 4.8, end_gap = 0.2, fit = 0.35, h = 25, hub = 0, inner = 15.35, length = 315, overlap = 11, piece = 2, ports = [], print_gap = 8, relief = 1.15, roof = 1.6, seat = 2.75, spans = [[0.2, 149.8], [150.2, 314.8]], stations = [17.5, 137.5, 167.5, 287.5], step = 9.6, t = 1.23, tab = 5.6, tip = 11.9, toe = [[14.7, 0], [14.45, 0.15092624367679597], [14.554483317370702, 0.2309196505394624], [14.652259885060733, 0.31898469219072956], [14.742707822236772, 0.4145612552743754], [14.825251859794243, 0.5170414514782935], [14.899366999197456, 0.6257734838400824], [14.964581851587681, 0.7400657923214669], [15.020481635921692, 0.8591914522847756], [15.066710817071948, 0.9823927978961754], [15.1029753671095, 1.1088862410497897], [15.129044635387366, 1.2378672551632608], [15.144752815530218, 1.3685154921467062], [15.15, 1.5], [15.35, 2.1]], top = 16.58, window = [6, 5.8, 11.6, 3.4]);
	}
	union();
}
