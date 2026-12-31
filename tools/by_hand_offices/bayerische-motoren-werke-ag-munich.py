"""Petuelring 130, Munich: BMW's four cylinders (Karl Schwanzer, 1968-73).

Plan and heights: OpenStreetMap's outline, to which four circles of 10.9 m radius fit within a few centimetres, and its parts:
the floors from 11 to 56 m and from 60 to 89 m, the four drums on the roof to 101 m, the four hangers to 98 m, the arms at 94 m.
From photographs (Commons, "4 Cilindros, Munich" and "BMW tower seen from Olympic tower"): eleven floors under the waist and
seven above it, the ribs between the windows, the funnel shape of the waist, the round signs between the drums.
Estimated: the size of the signs (3 m radius) and the curve of the waist. Every second rib is drawn. The museum's bowl next door is
not the office and is left to the map.
`along` is metres east of the pin, `out` metres south of it.
"""
import math

LOBES = [(12.84, -11.86), (12.18, 13.49), (-12.1, 11.56), (-12.0, -12.46)]        # north-east, south-east, south-west, north-west
CENTRE = (0.2, 0.2)


def draw(h):
    s = h.site(90, 48.176912, 11.560127)
    part = h.part
    def clover(r):
        """The four circles joined: each from one neck to the next, the necks 2.4 m to either side of the axes."""
        pts = []
        for x, o in LOBES:
            to = math.atan2(o - CENTRE[1], x - CENTRE[0])
            for i in range(19):
                t = to + math.radians(-137 + 274 * i / 18)
                pts.append((x + r * math.cos(t), o + r * math.sin(t)))
        return pts
    p = []
    def tier(low, floors, top):
        step = (top - low) / floors
        p.append(part(s.ring(clover(10.5)), low, top))
        for n in range(floors + 1):
            z = low + step * n
            a, b = max(low, z - 0.95), min(top, z + 1.0)
            p.append(part(s.ring(clover(10.9)), round(a, 2), round(b, 2)))
        for x, o in LOBES:
            to = math.atan2(o - CENTRE[1], x - CENTRE[0])
            for i in range(19):
                t = math.degrees(to) - 126 + 252 * i / 18
                p.append(part(s.arc(x, o, 10.4, 11.05, t - 0.6, t + 0.6, 1), low + 0.3, top - 0.3))
    p.append(part(s.ring(clover(7.2)), 0, 11))
    tier(11, 11, 56)
    for low, high, r in ((56, 56.7, 10.3), (56.7, 57.4, 9.3), (57.4, 58.6, 8.6), (58.6, 59.3, 9.3), (59.3, 60, 10.3)):
        p.append(part(s.ring(clover(r)), low, high))
    tier(60, 7, 89)
    # On the roof: the core, four drums, four hangers held by arms, a sign on each side.
    p.append(part(s.box(-8.5, 9, -8.1, 9.4), 89, 100))
    for x, o in ((5.8, 6.3), (5.8, -5.0), (-5.2, -5.3), (-5.4, 6.3)):
        p.append(part(s.circle(x, o, 4.5, 28), 89, 101))
    for x, o in ((12.4, -11.0), (11.9, 12.7), (-11.8, 12.3), (-11.6, -11.5)):
        p.append(part(s.circle(x, o, 1.3, 14), 89, 91.5))
        p.append(part(s.circle(x, o, 2.0, 18), 91.5, 98))
        size = math.hypot(x, o)
        u = (x / size, o / size)
        for e in (-1.3, 0.9):
            a, b = (u[0] * 9 - u[1] * e, u[1] * 9 + u[0] * e), (u[0] * (size - 1.6) - u[1] * e, u[1] * (size - 1.6) + u[0] * e)
            c = (-u[1] * 0.4, u[0] * 0.4)
            p.append(part(s.ring([a, b, (b[0] + c[0], b[1] + c[1]), (a[0] + c[0], a[1] + c[1])]), 94.6, 96))
    walls = [((-8.5, -8.1), (9, -8.1)), ((9, -8.1), (9, 9.4)), ((9, 9.4), (-8.5, 9.4)), ((-8.5, 9.4), (-8.5, -8.1))]
    for a, b in walls:
        front = s.front(a, b, CENTRE)
        x = front.long / 2
        for r, deep in ((3.0, 2.3), (1.7, 2.5)):
            rows = 8 if r == 3.0 else 4
            for i in range(rows):
                half = r * (1 - ((2 * i + 1 - rows) / rows) ** 2) ** 0.5
                z = 95.4 - r + 2 * r * i / rows
                p.append(part(front(x - half, x + half, 0, deep), round(z, 2), round(z + 2 * r / rows, 2)))
    # The low building it stands over.
    plinth = [(-22.5, 22.0), (21.9, 22.3), (22.0, 18.2), (23.0, -17.4), (-21.5, -17.9)]
    p.append(part(s.ring(plinth), 0, 8))
    p.append(part(s.ring([(-22.6, 22.0), (-57.6, 20.9), (-56.3, -19.0), (-21.6, -17.9)]), 0, 8))
    mark = ['...#...#...',
            '..#######..',
            '.#########.',
            '...........',
            '.#########.',
            '..#######..',
            '.#########.',
            '...........',
            '.#########.',
            '...........',
            '###########']
    return {'o': [s.ring(clover(10.9))], 'p': p, 'v': 70, 'g': mark}
