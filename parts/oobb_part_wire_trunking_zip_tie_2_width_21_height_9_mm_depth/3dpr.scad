$fn = 50;

// X across the strip, Y along the installation, Z up from the board.
module trunking_zip_tie(w, l, d, r, passages, slot, clearance, flare, recess, bend,
                       reach, thickness, neck, head, straight, taper, tip, gap, lift,
                       hub=0, corner=7, outlets=[0], tie_inset=17.5) {
    eps = 0.02;
    module key() {
        a = neck/2;
        b = head/2;
        polygon([[-a,-eps], [a,-eps], [a,straight], [b,straight+taper],
                 [b,reach-tip], [b-tip,reach], [tip-b,reach],
                 [-b,reach-tip], [-b,straight+taper], [-a,straight]]);
    }

    module tie_path() {
        // Cut from below and up both sides. The remaining rounded bridge
        // supports the strap all the way from the board to the cable bundle.
        a = slot/2;
        b = w/2;
        difference() {
            translate([0,0,-eps]) linear_extrude(d+2*eps)
                polygon([[-b-eps,-a-flare], [flare-b,-a], [b-flare,-a], [b+eps,-a-flare],
                         [b+eps,a+flare], [b-flare,a], [flare-b,a], [-b-eps,a+flare]]);
            rotate([90,0,0]) linear_extrude(slot+2*flare+2*eps,center=true)
                translate([recess+bend-b,clearance+bend]) offset(r=bend,$fn=64)
                    square([w-2*(recess+bend),d-clearance-2*bend]);
        }
    }

    module rail(length) {
        translate([0,length,0]) rotate([90,0,0]) linear_extrude(length)
            translate([r-w/2,r]) offset(r=r,$fn=48) square([w-2*r,d-2*r]);
    }
    // The inlet stays at Y=0. Each outlet rotates the same +Y port about the hub.
    module outlet(a) {
        translate([0,hub,0]) rotate([0,0,a]) children();
    }
    // One continuous perimeter per height. Only the long edges roll over.
    // The arms terminate in flat seam faces matching the straight section.
    function rim(inset) =
        let(b=w/2-inset, c=w/2-corner)
        concat([[-b,-hub],[b,-hub],[b,-b],[hub,-b],[hub,b]],
            len(outlets)==3 ? [[b,b],[b,hub],[-b,hub],[-b,b]] : [],
            len(outlets)>1 ? [[-hub,b],[-hub,-b],[-b,-b]] :
                [for (a=[90:7.5:180]) [-c+(corner-inset)*cos(a),c+(corner-inset)*sin(a)]]);
    module branch_body() {
        levels=concat([for (a=[90:-7.5:0]) [r-r*cos(a),r-r*sin(a)]],
                      [for (a=[0:7.5:90]) [r-r*cos(a),d-r+r*sin(a)]]);
        n=len(rim(0));
        k=len(levels);
        vertices=[for (level=levels) for (q=rim(level[0])) [q.x,q.y+hub,level[1]]];
        faces=concat([[for (i=[0:n-1]) i]],
            [for (j=[0:k-2], i=[0:n-1]) let(v=j*n+i, u=j*n+(i+1)%n)
              each [[v,v+n,u+n],[v,u+n,u]]],
            [[for (i=[n-1:-1:0]) (k-1)*n+i]]);
        polyhedron(vertices,faces,convexity=8);
    }
    difference() {
        union() {
            if (hub>0) branch_body();
            else rail(l);
            for (a=outlets) outlet(a) {
                translate([0,l,0]) linear_extrude(thickness) key();
            }
        }
        translate([0,0,-eps]) linear_extrude(thickness+lift+eps)
            offset(delta=gap) key();
        for (y=passages) translate([0,y,0]) tie_path();
        if (hub>0) for (a=outlets)
            outlet(a) translate([0,l-tie_inset,0]) tie_path();
    }
}


difference() {
	union() {
		trunking_zip_tie(bend = 2.5, clearance = 3, corner = 7, d = 9, flare = 1, gap = 0.25, head = 15, hub = 0, l = 315, lift = 0.25, neck = 10, outlets = [0], passages = [17.5, 47.5, 77.5, 107.5, 137.5, 167.5, 197.5, 227.5, 257.5, 287.5], r = 1.5, reach = 12, recess = 1.6, slot = 6.4, straight = 2, taper = 2.5, thickness = 5.2, tie_inset = 17.5, tip = 1.5, w = 30);
	}
	union() {
		translate(v = [0, 32.5, 9.02]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.5);
						}
						translate(v = [0, 0, -1.9]) {
							cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
						}
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.8);
						}
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.5);
						}
					}
					union();
				}
			}
		}
		translate(v = [0, 62.5, 9.02]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.5);
						}
						translate(v = [0, 0, -1.9]) {
							cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
						}
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.8);
						}
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.5);
						}
					}
					union();
				}
			}
		}
		translate(v = [0, 92.5, 9.02]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.5);
						}
						translate(v = [0, 0, -1.9]) {
							cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
						}
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.8);
						}
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.5);
						}
					}
					union();
				}
			}
		}
		translate(v = [0, 122.5, 9.02]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.5);
						}
						translate(v = [0, 0, -1.9]) {
							cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
						}
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.8);
						}
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.5);
						}
					}
					union();
				}
			}
		}
		translate(v = [0, 152.5, 9.02]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.5);
						}
						translate(v = [0, 0, -1.9]) {
							cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
						}
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.8);
						}
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.5);
						}
					}
					union();
				}
			}
		}
		translate(v = [0, 182.5, 9.02]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.5);
						}
						translate(v = [0, 0, -1.9]) {
							cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
						}
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.8);
						}
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.5);
						}
					}
					union();
				}
			}
		}
		translate(v = [0, 212.5, 9.02]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.5);
						}
						translate(v = [0, 0, -1.9]) {
							cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
						}
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.8);
						}
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.5);
						}
					}
					union();
				}
			}
		}
		translate(v = [0, 242.5, 9.02]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.5);
						}
						translate(v = [0, 0, -1.9]) {
							cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
						}
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.8);
						}
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.5);
						}
					}
					union();
				}
			}
		}
		translate(v = [0, 272.5, 9.02]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.5);
						}
						translate(v = [0, 0, -1.9]) {
							cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
						}
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.8);
						}
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.5);
						}
					}
					union();
				}
			}
		}
		translate(v = [0, 302.5, 9.02]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.5);
						}
						translate(v = [0, 0, -1.9]) {
							cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
						}
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.8);
						}
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.5);
						}
					}
					union();
				}
			}
		}
		translate(v = [0, 6, 9.02]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.5);
						}
						translate(v = [0, 0, -1.9]) {
							cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
						}
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.8);
						}
						translate(v = [0, 0, -9.04]) {
							cylinder(h = 9.04, r = 1.5);
						}
					}
					union();
				}
			}
		}
		translate(v = [0, 321, -0.02]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						translate(v = [-1.75, -3.25, -0.3]) {
							cube(size = [3.5, 6.5, 0.3]);
						}
						translate(v = [-1.75, -1.75, -0.6]) {
							cube(size = [3.5, 3.5, 0.3]);
						}
						translate(v = [-1.75, -3.25, 3.82]) {
							cube(size = [3.5, 6.5, 0.3]);
						}
						translate(v = [-1.75, -1.75, 4.12]) {
							cube(size = [3.5, 3.5, 0.3]);
						}
						linear_extrude(height = 3.82) {
							polygon(points = [[3.4619999999999997, 0.0], [1.7310000000000003, 2.9981799479017264], [-1.7309999999999992, 2.9981799479017264], [-3.4619999999999997, 4.2397272186481365e-16], [-1.7310000000000014, -2.998179947901726], [1.7309999999999977, -2.9981799479017277]]);
						}
						translate(v = [-1.75, -3.25, -0.3]) {
							cube(size = [3.5, 6.5, 0.3]);
						}
						translate(v = [-1.75, -1.75, -0.6]) {
							cube(size = [3.5, 3.5, 0.3]);
						}
						translate(v = [-1.75, -3.25, 3.82]) {
							cube(size = [3.5, 6.5, 0.3]);
						}
						translate(v = [-1.75, -1.75, 4.12]) {
							cube(size = [3.5, 3.5, 0.3]);
						}
						translate(v = [-1.75, -3.25, -0.3]) {
							cube(size = [3.5, 6.5, 0.3]);
						}
						translate(v = [-1.75, -1.75, -0.6]) {
							cube(size = [3.5, 3.5, 0.3]);
						}
						translate(v = [-1.75, -3.25, 3.82]) {
							cube(size = [3.5, 6.5, 0.3]);
						}
						translate(v = [-1.75, -1.75, 4.12]) {
							cube(size = [3.5, 3.5, 0.3]);
						}
					}
					union();
				}
			}
		}
		translate(v = [0, 321, -0.02]) {
			cylinder(h = 5.24, r = 1.8);
		}
	}
}
