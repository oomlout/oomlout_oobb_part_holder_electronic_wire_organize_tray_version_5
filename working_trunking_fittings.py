"""Rounded plans and port normals for the upright junctions."""
import math
from working_trunking import PITCH

DIRECTIONS = ((0, -1), (1, 0), (0, 1), (-1, 0))


def fitting_plan(kind, **kwargs):
    arm = kwargs.get("fitting_arm_mm", 1.5 * PITCH)
    h = kwargs.get("width", 3) * PITCH / 2
    r = kwargs.get("corner_radius_mm", 7)
    if not 0 < r < min(arm, h):
        raise ValueError("The corner radius must fit the channel and the arms")
    enabled = {"bend": (0, 1), "tee": (0, 1, 3), "cross": (0, 1, 2, 3)}[kind]
    square = [(-h, -h), (h, -h), (h, h), (-h, h)]
    boundary = []
    ports = []
    for i, (dx, dy) in enumerate(DIRECTIONS):
        a = square[i]
        b = square[(i + 1) % 4]
        boundary.append(a)
        if i in enabled:
            boundary.append((a[0] + dx * arm, a[1] + dy * arm))
            boundary.append((b[0] + dx * arm, b[1] + dy * arm))
            ports.append((dx * (h + arm), dy * (h + arm), dx, dy))
    # Discard straight-through vertices of the central square.
    corners = []
    for i, (x, y) in enumerate(boundary):
        ax, ay = boundary[i - 1]
        bx, by = boundary[(i + 1) % len(boundary)]
        if (x - ax) * (by - y) != (y - ay) * (bx - x):
            corners.append((x, y))
    return corners, ports


def rounded_stations(corners, ports, **kwargs):
    radius = kwargs.get("corner_radius_mm", 7)
    steps = kwargs.get("quarter_arc_segments", 16)
    # The mouths stay square to the straight run. Only the two wall ends move
    # along each port when the lid projects past the fitting.
    openings = {(x, y): (dx, dy) for x, y, dx, dy in ports}
    stations = []
    for i, (x, y) in enumerate(corners):
        ax, ay = corners[i - 1]
        bx, by = corners[(i + 1) % len(corners)]
        before = math.hypot(x - ax, y - ay)
        after = math.hypot(bx - x, by - y)
        ux, uy = (x - ax) / before, (y - ay) / before
        vx, vy = (bx - x) / after, (by - y) / after
        previous_port = openings.get(((ax + x) / 2, (ay + y) / 2))
        next_port = openings.get(((bx + x) / 2, (by + y) / 2))
        if previous_port or next_port:
            normal = (vy, -vx) if previous_port else (uy, -ux)
            stations.append([x, y, *normal, *(previous_port or next_port)])
            continue
        turn = ux * vy - uy * vx
        cx = x - radius * ux - radius * turn * uy
        cy = y - radius * uy + radius * turn * ux
        for step in range(steps + 1):
            angle = turn * math.pi / 2 * step / steps
            nx = uy * math.cos(angle) + ux * math.sin(angle)
            ny = uy * math.sin(angle) - ux * math.cos(angle)
            stations.append([cx + turn * radius * nx, cy + turn * radius * ny, nx, ny, 0, 0])
    return stations
