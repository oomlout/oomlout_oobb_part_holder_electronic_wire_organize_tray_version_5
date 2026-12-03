// Each body is in print orientation. Select joiner to print extra copies.
piece = "all"; // [all, both, base, cap, joiner, cap_one_fitting, cap_two_fittings]
if (piece == "base" || piece == "both" || piece == "all") trunking_base();
if (piece == "cap") trunking_cap();
if (piece == "both" || piece == "all") translate([37.51201474194635, 37.51201474194635, 0]) trunking_cap();
if (piece == "joiner") trunking_joiner();
if (piece == "all") translate([-27.593964620053917, -27.593964620053917, 0]) trunking_joiner();
if (piece == "cap_one_fitting") trunking_cap_one_fitting();
if (piece == "cap_two_fittings") trunking_cap_two_fittings();


module trunking_base() {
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
									polygon(points = [[22.5, 0], [22.5, 7.5], [21.4, 7.5], [22.32648735319724, 21.397310297958605], [21.4, 22.880000000000003], [21.4, 23.55333333333333], [22.546666666666667, 24.7], [22.7, 27], [21.099999999999998, 27], [20.946666666666665, 24.7], [19.799999999999997, 23.55333333333333], [19.799999999999997, 22.880000000000003], [20.72648735319724, 21.397310297958605], [19.799999999999997, 7.5], [20.5, 6.4], [20.5, 1.6], [-20.5, 1.6], [-20.5, 6.4], [-19.799999999999997, 7.5], [-20.72648735319724, 21.397310297958605], [-19.799999999999997, 22.880000000000003], [-19.799999999999997, 23.55333333333333], [-20.946666666666665, 24.7], [-21.099999999999998, 27], [-22.7, 27], [-22.546666666666667, 24.7], [-21.4, 23.55333333333333], [-21.4, 22.880000000000003], [-22.32648735319724, 21.397310297958605], [-21.4, 7.5], [-22.5, 7.5], [-22.5, 0]]);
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
						translate(v = [-3.6500000000000004, -150.0, 0]) {
							cube(size = [7.300000000000001, 8.85, 3.6]);
						}
						translate(v = [-3.6500000000000004, 141.14999999999998, 0]) {
							cube(size = [7.300000000000001, 8.85, 3.6]);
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
						translate(v = [0.0, -145.0, 0]) {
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
						translate(v = [0.0, 145.0, 0]) {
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
						translate(v = [-23.2, -120.0, 7.5]) {
							cube(size = [3.9000000000000004, 15.0, 27]);
						}
						translate(v = [19.3, -120.0, 7.5]) {
							cube(size = [3.9000000000000004, 15.0, 27]);
						}
						translate(v = [-23.2, -45.0, 7.5]) {
							cube(size = [3.9000000000000004, 15.0, 27]);
						}
						translate(v = [19.3, -45.0, 7.5]) {
							cube(size = [3.9000000000000004, 15.0, 27]);
						}
						translate(v = [-23.2, 30.0, 7.5]) {
							cube(size = [3.9000000000000004, 15.0, 27]);
						}
						translate(v = [19.3, 30.0, 7.5]) {
							cube(size = [3.9000000000000004, 15.0, 27]);
						}
						translate(v = [-23.2, 105.0, 7.5]) {
							cube(size = [3.9000000000000004, 15.0, 27]);
						}
						translate(v = [19.3, 105.0, 7.5]) {
							cube(size = [3.9000000000000004, 15.0, 27]);
						}
						translate(v = [0.0, -145.0, 0]) {
							cylinder(h = 3.6, r = 1.8);
						}
						translate(v = [0.0, 145.0, 0]) {
							cylinder(h = 3.6, r = 1.8);
						}
					}
				}
			}
		}
	}
	union();
}
}

module trunking_cap() {
$fn = 50;

difference() {
	union() {
		translate(v = [0, 0, 0]) {
			rotate(a = [0, 0, 45]) {
				difference() {
					union() {
						translate(v = [0, 149.8, 0]) {
							rotate(a = [90, 0, 0]) {
								linear_extrude(height = 299.6) {
									polygon(points = [[23.75, 0], [24.35, 0.6], [24.35, 1.6], [23.950000000000003, 7.5], [22.35, 7.5], [22.36258681389809, 7.314344495003169], [21.24135593220339, 5.52], [21.24135593220339, 5.119999999999999], [22.603719568567026, 3.7576363636363634], [22.75, 1.6], [-22.75, 1.6], [-22.603719568567026, 3.7576363636363634], [-21.24135593220339, 5.119999999999999], [-21.24135593220339, 5.52], [-22.36258681389809, 7.314344495003169], [-22.35, 7.5], [-23.950000000000003, 7.5], [-24.35, 1.6], [-24.35, 0.6], [-23.75, 0]]);
								}
							}
						}
					}
					union();
				}
			}
		}
	}
	union();
}
}

module trunking_joiner() {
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

module trunking_cap_one_fitting() {
$fn = 50;

difference() {
	union() {
		translate(v = [0, 0, 0]) {
			rotate(a = [0, 0, 45]) {
				difference() {
					union() {
						translate(v = [0, 142.3, 0]) {
							rotate(a = [90, 0, 0]) {
								linear_extrude(height = 284.6) {
									polygon(points = [[23.75, 0], [24.35, 0.6], [24.35, 1.6], [23.950000000000003, 7.5], [22.35, 7.5], [22.36258681389809, 7.314344495003169], [21.24135593220339, 5.52], [21.24135593220339, 5.119999999999999], [22.603719568567026, 3.7576363636363634], [22.75, 1.6], [-22.75, 1.6], [-22.603719568567026, 3.7576363636363634], [-21.24135593220339, 5.119999999999999], [-21.24135593220339, 5.52], [-22.36258681389809, 7.314344495003169], [-22.35, 7.5], [-23.950000000000003, 7.5], [-24.35, 1.6], [-24.35, 0.6], [-23.75, 0]]);
								}
							}
						}
					}
					union();
				}
			}
		}
	}
	union();
}
}

module trunking_cap_two_fittings() {
$fn = 50;

difference() {
	union() {
		translate(v = [0, 0, 0]) {
			rotate(a = [0, 0, 45]) {
				difference() {
					union() {
						translate(v = [0, 134.8, 0]) {
							rotate(a = [90, 0, 0]) {
								linear_extrude(height = 269.6) {
									polygon(points = [[23.75, 0], [24.35, 0.6], [24.35, 1.6], [23.950000000000003, 7.5], [22.35, 7.5], [22.36258681389809, 7.314344495003169], [21.24135593220339, 5.52], [21.24135593220339, 5.119999999999999], [22.603719568567026, 3.7576363636363634], [22.75, 1.6], [-22.75, 1.6], [-22.603719568567026, 3.7576363636363634], [-21.24135593220339, 5.119999999999999], [-21.24135593220339, 5.52], [-22.36258681389809, 7.314344495003169], [-22.35, 7.5], [-23.950000000000003, 7.5], [-24.35, 1.6], [-24.35, 0.6], [-23.75, 0]]);
								}
							}
						}
					}
					union();
				}
			}
		}
	}
	union();
}
}
