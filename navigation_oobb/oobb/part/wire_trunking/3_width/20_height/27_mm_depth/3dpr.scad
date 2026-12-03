$fn = 50;

difference() {
	union() {
		translate(v = [0, 0, 0]) {
			rotate(a = [0, 0, 45]) {
				difference() {
					union() {
						translate(v = [0, 150.0, 0]) {
							rotate(a = [90, 0, 0]) {
								linear_extrude(height = 300.0) {
									polygon(points = [[22.5, 0], [22.5, 8.8], [21.4, 9.9], [21.4, 15.299999999999999], [22.5, 16.4], [21.4, 18.758957612560515], [21.4, 27], [19.799999999999997, 27], [19.799999999999997, 9.9], [20.5, 8.8], [20.5, 1.6], [-20.5, 1.6], [-20.5, 8.8], [-19.799999999999997, 9.9], [-19.799999999999997, 27], [-21.4, 27], [-21.4, 18.758957612560515], [-22.5, 16.4], [-21.4, 15.299999999999999], [-21.4, 9.9], [-22.5, 8.8], [-22.5, 0]]);
								}
							}
						}
						translate(v = [0, -127.5, 0]) {
							cylinder(h = 3.6, r = 5.2);
						}
						translate(v = [0, -82.5, 0]) {
							cylinder(h = 3.6, r = 5.2);
						}
						translate(v = [0, -37.5, 0]) {
							cylinder(h = 3.6, r = 5.2);
						}
						translate(v = [0, 7.5, 0]) {
							cylinder(h = 3.6, r = 5.2);
						}
						translate(v = [0, 52.5, 0]) {
							cylinder(h = 3.6, r = 5.2);
						}
						translate(v = [0, 97.5, 0]) {
							cylinder(h = 3.6, r = 5.2);
						}
						translate(v = [0, 127.5, 0]) {
							cylinder(h = 3.6, r = 5.2);
						}
						translate(v = [-5.0, -150.0, 0]) {
							cube(size = [10.0, 12.5, 5.8]);
						}
						translate(v = [-5.0, 137.5, 0]) {
							cube(size = [10.0, 12.5, 5.8]);
						}
					}
					union() {
						translate(v = [0, -127.5, 3.6]) {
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
						translate(v = [0, -82.5, 3.6]) {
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
						translate(v = [0, -37.5, 3.6]) {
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
						translate(v = [0, 7.5, 3.6]) {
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
						translate(v = [0, 97.5, 3.6]) {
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
						translate(v = [0, 127.5, 3.6]) {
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
						translate(v = [0.0, -142.5, 0]) {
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
						translate(v = [0.0, 142.5, 0]) {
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
						translate(v = [-23.0, -120.0, 7.5]) {
							cube(size = [3.7, 15.0, 27]);
						}
						translate(v = [19.299999999999997, -120.0, 7.5]) {
							cube(size = [3.7, 15.0, 27]);
						}
						translate(v = [-23.0, -45.0, 7.5]) {
							cube(size = [3.7, 15.0, 27]);
						}
						translate(v = [19.299999999999997, -45.0, 7.5]) {
							cube(size = [3.7, 15.0, 27]);
						}
						translate(v = [-23.0, 30.0, 7.5]) {
							cube(size = [3.7, 15.0, 27]);
						}
						translate(v = [19.299999999999997, 30.0, 7.5]) {
							cube(size = [3.7, 15.0, 27]);
						}
						translate(v = [-23.0, 105.0, 7.5]) {
							cube(size = [3.7, 15.0, 27]);
						}
						translate(v = [19.299999999999997, 105.0, 7.5]) {
							cube(size = [3.7, 15.0, 27]);
						}
						translate(v = [0.0, -142.5, 0]) {
							cylinder(h = 5.8, r = 1.8);
						}
						translate(v = [0.0, 142.5, 0]) {
							cylinder(h = 5.8, r = 1.8);
						}
					}
				}
			}
		}
	}
	union();
}
