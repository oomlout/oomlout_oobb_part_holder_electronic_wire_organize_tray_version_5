$fn = 50;

use <scad_reference/trunking_upright.scad>;

difference() {
	union() {
		translate(v = [0, 0, 12.370000000000001]) {
			rotate(a = [0, -90, 0]) {
				difference() {
					union() {
						trunking_upright(barb = 3.0, catch_edge_inset = 0.0, compact_key = true, depth = 27, end_clearance = 0.5, end_gap = 0.2, end_length = 15.0, end_notch = 3.0, fixing_top = 5.3, fixings = [22.5, 52.5], flare = 0.0, floor_t = 1.6, gap = 15.0, hook_gap = 0.2, interlock_depth = 5.0, key_bump = 0.26, key_gap = 0.18, key_head = 2.1, key_neck = 1.3, key_t = 1.6, key_x = 7.04, lap = 3.0, lap_gap = 0.3, length = 75.0, lid_depth = 10.5, lifter = 3.6, paired_sockets = true, piece = "rise_lid", preload = 1.5, puzzle_joint = true, radius = 7, rise_arm = 15.0, rise_corner = 30.5, roof = 1.6, run_hook_start = 1.9, sill = 7.5, skirt = 0.82, wall = 0.82, wall_inset = 3.0, width = 22.5);
					}
					union();
				}
			}
		}
	}
	union();
}
