$fn = 50;

use <scad_reference/trunking_upright.scad>;

difference() {
	union() {
		translate(v = [0, 10.5, 0]) {
			rotate(a = [90, 0, 0]) {
				difference() {
					union() {
						trunking_upright(barb = 2.25, depth = 21, end_clearance = 0.5, end_gap = 0.2, end_length = 15.0, end_notch = 3.0, fixing_top = 5.3, fixings = [22.5, 67.5, 112.5, 157.5, 202.5, 217.5], flare = 3.0, floor_t = 1.6, gap = 15.0, hook_gap = 0.2, key_bump = 0.35, key_gap = 0.2, key_head = 9.0, key_neck = 4.0, key_t = 2.2, key_x = 3.75, lap = 3.0, lap_gap = 0.3, length = 240.0, lid_depth = 7.5, lifter = 3.6, piece = "run", preload = 1.5, puzzle_joint = false, radius = 7, roof = 1.6, run_hook_start = 1.8, sill = 7.5, skirt = 1.6, wall = 1.6, width = 15.0);
						translate(v = [-3.6500000000000004, 0.0, 0]) {
							cube(size = [7.300000000000001, 8.85, 3.6]);
						}
						translate(v = [-3.6500000000000004, 231.14999999999998, 0]) {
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
						translate(v = [0.0, 235.0, 0]) {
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
						translate(v = [0, 67.5, 3.6]) {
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
						translate(v = [0, 112.5, 3.6]) {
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
						translate(v = [0, 157.5, 3.6]) {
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
						translate(v = [0, 202.5, 3.6]) {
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
						translate(v = [0, 217.5, 3.6]) {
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
						translate(v = [0.0, 235.0, 0]) {
							cylinder(h = 3.6, r = 1.8);
						}
					}
				}
			}
		}
	}
	union();
}
