$fn = 50;

use <scad_reference/trunking_upright.scad>;

difference() {
	union() {
		trunking_upright(barb = 2.25, depth = 21, end_clearance = 0.5, end_gap = 0.2, end_length = 15.0, end_notch = 3.0, fixing_top = 5.3, fixings = [22.5, 67.5, 112.5, 157.5, 202.5, 217.5], flare = 3.0, floor_t = 1.6, gap = 15.0, hook_gap = 0.2, key_bump = 0.35, key_gap = 0.2, key_head = 9.0, key_neck = 4.0, key_t = 2.2, key_x = 3.75, lap = 3.0, lap_gap = 0.3, length = 240.0, lid_depth = 7.5, lifter = 3.6, piece = "run_lid", preload = 1.5, puzzle_joint = false, radius = 7, roof = 1.6, run_hook_start = 1.8, sill = 7.5, skirt = 1.6, wall = 1.6, width = 15.0);
	}
	union();
}
