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
