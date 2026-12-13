$fn = 50;

use <scad_reference/trunking_upright.scad>;

difference() {
	union() {
		translate(v = [0, -120.0, 0]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						trunking_upright(adapter_half = [4.95, 10.15], adapter_top = 7.25, barb = 3.0, base_down = true, catch_edge_inset = 0.0, compact_key = false, depth = 27, end_clearance = 0.5, end_gap = 0.2, end_length = 15.0, end_notch = 3.0, fixing_top = 5.3, fixings = [22.5, 67.5, 112.5, 157.5, 202.5, 217.5], flare = 0.0, floor_t = 1.6, gap = 15.0, hook_gap = 0.2, interlock_depth = 5.0, key_bump = 0.35, key_gap = 0.2, key_head = 9.0, key_neck = 4.0, key_t = 2.2, key_x = 11.25, lap = 3.0, lap_gap = 0.3, length = 240.0, lid_depth = 10.5, lifter = 3.6, paired_sockets = true, piece = "run", preload = 1.5, puzzle_joint = true, radius = 7, roof = 1.6, run_hook_start = 1.9, sill = 7.5, sill_extra = 0.82, sill_overlap = 5.0, skirt = 0.82, slot_angle = 0, solid_span = 15.0, wall = 1.23, wall_inset = 3.0, width = 45.0);
						translate(v = [-3.6500000000000004, 0.0, 0]) {
							cube(size = [7.300000000000001, 8.85, 5.0]);
						}
						translate(v = [-3.6500000000000004, 231.14999999999998, 0]) {
							cube(size = [7.300000000000001, 8.85, 5.0]);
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
						translate(v = [0, 22.5, 3.601]) {
							rotate(a = [0, 0, 0]) {
								difference() {
									union() {
										translate(v = [0, 0, -3.602]) {
											cylinder(h = 3.602, r = 1.5);
										}
										translate(v = [0, 0, -1.9]) {
											cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
										}
										translate(v = [0, 0, -3.602]) {
											cylinder(h = 3.602, r = 1.8);
										}
										translate(v = [0, 0, -3.602]) {
											cylinder(h = 3.602, r = 1.5);
										}
									}
									union();
								}
							}
						}
						translate(v = [0, 67.5, 3.601]) {
							rotate(a = [0, 0, 0]) {
								difference() {
									union() {
										translate(v = [0, 0, -3.602]) {
											cylinder(h = 3.602, r = 1.5);
										}
										translate(v = [0, 0, -1.9]) {
											cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
										}
										translate(v = [0, 0, -3.602]) {
											cylinder(h = 3.602, r = 1.8);
										}
										translate(v = [0, 0, -3.602]) {
											cylinder(h = 3.602, r = 1.5);
										}
									}
									union();
								}
							}
						}
						translate(v = [0, 112.5, 3.601]) {
							rotate(a = [0, 0, 0]) {
								difference() {
									union() {
										translate(v = [0, 0, -3.602]) {
											cylinder(h = 3.602, r = 1.5);
										}
										translate(v = [0, 0, -1.9]) {
											cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
										}
										translate(v = [0, 0, -3.602]) {
											cylinder(h = 3.602, r = 1.8);
										}
										translate(v = [0, 0, -3.602]) {
											cylinder(h = 3.602, r = 1.5);
										}
									}
									union();
								}
							}
						}
						translate(v = [0, 157.5, 3.601]) {
							rotate(a = [0, 0, 0]) {
								difference() {
									union() {
										translate(v = [0, 0, -3.602]) {
											cylinder(h = 3.602, r = 1.5);
										}
										translate(v = [0, 0, -1.9]) {
											cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
										}
										translate(v = [0, 0, -3.602]) {
											cylinder(h = 3.602, r = 1.8);
										}
										translate(v = [0, 0, -3.602]) {
											cylinder(h = 3.602, r = 1.5);
										}
									}
									union();
								}
							}
						}
						translate(v = [0, 202.5, 3.601]) {
							rotate(a = [0, 0, 0]) {
								difference() {
									union() {
										translate(v = [0, 0, -3.602]) {
											cylinder(h = 3.602, r = 1.5);
										}
										translate(v = [0, 0, -1.9]) {
											cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
										}
										translate(v = [0, 0, -3.602]) {
											cylinder(h = 3.602, r = 1.8);
										}
										translate(v = [0, 0, -3.602]) {
											cylinder(h = 3.602, r = 1.5);
										}
									}
									union();
								}
							}
						}
						translate(v = [0, 217.5, 3.601]) {
							rotate(a = [0, 0, 0]) {
								difference() {
									union() {
										translate(v = [0, 0, -3.602]) {
											cylinder(h = 3.602, r = 1.5);
										}
										translate(v = [0, 0, -1.9]) {
											cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
										}
										translate(v = [0, 0, -3.602]) {
											cylinder(h = 3.602, r = 1.8);
										}
										translate(v = [0, 0, -3.602]) {
											cylinder(h = 3.602, r = 1.5);
										}
									}
									union();
								}
							}
						}
						translate(v = [0.0, 5.0, 0]) {
							cylinder(h = 5.0, r = 1.8);
						}
						translate(v = [0.0, 235.0, 0]) {
							cylinder(h = 5.0, r = 1.8);
						}
					}
				}
			}
		}
	}
	union();
}
