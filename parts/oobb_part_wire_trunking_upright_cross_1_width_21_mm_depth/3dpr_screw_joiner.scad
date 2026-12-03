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
