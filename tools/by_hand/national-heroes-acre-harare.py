"""National Heroes' Acre, Harare (designed by ten Zimbabwean and seven North Korean architects and artists, built by
Mansudae Overseas Projects; begun September 1981, completed 1982).

A burial ground on a ridge west of the city, laid out on one axis that runs up the hill from north-west to south-east.
At the foot, facing a wide forecourt, a raised semicircular platform with steps round its rim holds the Tomb of the
Unknown Soldier: a bronze group of three guerrillas and a flag on a plinth, before black granite walls that fold back
in a shallow V. A straight stair runs from the slot in the middle of the walls up the hill to the tower, a black
granite obelisk with four fins at its foot, a collar where the fins end, and a finial for the eternal flame. Either
side of the hill the graves lie on curved terraces, two bands that wrap round the hill like a pair of rifle magazines.
Two mural walls of red brick, each ending in a black pier with a bronze bird, stand splayed at the front corners of
the platform; across the forecourt, on the axis, is the grandstand.

Sources: the English Wikipedia article (the tower "some forty metres" with the eternal flame on top; the bronze group;
the two mural walls; 1981 to 1982; black granite from Mutoko); the record (grandstand for 5,000); Esri World Imagery
(the whole plan: platform, tomb, stair, both terrace bands, tower with its fins, a round domed drum beside the top of
the stair, the mural walls, the grandstand full of people during a ceremony); OpenStreetMap node 4119241180 (the tower,
within 4 m of where the imagery puts its foot). Wikimedia Commons photographs: "Nationalhelden-Denkmal
(40153835081).jpg" (from the forecourt up the axis: platform steps, tomb walls, statue, terraces, tower and collar),
"Heroes Acre Monument, Harare, Zimbabwe.jpg" (the statue), "Heroes Acre, Harare, Zimbabwe (1).jpg" (a mural wall and
its pier and bird), "Heroes Acre, Harare, Zimbabwe.jpg" (from the top of the stair down to the statue and the
grandstand). Published: the tower's 40 m. Estimated: the collar at about 15 m and the shaft about 3 m wide, scaled from
the photograph up the axis; the fins' spread (about 12 m) from the imagery; the tomb walls 3.5 to 6.5 m and the statue
to 8.5 m; the terraces drawn as steps of 1.2 m, four to a band (the hill under them, and under the tower, is not drawn);
the mural walls 4 to 6.5 m with piers to 9 m; the grandstand stepped to 8 m; the drum about 5 m (its use not found).
Plan positions are from the imagery, which is slightly oblique: the tower's top leans about 20 m north-west in it.

`along` runs down the axis from the foot of the tower (along 0) north-west past the statue (along 103) to the
grandstand (along 166 to 196); `out` runs square to it, to the north-east. The pin is on the platform, about 6 m in
front of the statue; the tower stands about 105 m south-east of it.
"""
import math


def smooth(pts, n=4):
    """A Catmull-Rom curve through the points, n pieces between each pair."""
    out = []
    ext = [pts[0]] + list(pts) + [pts[-1]]
    for i in range(1, len(ext) - 2):
        p0, p1, p2, p3 = ext[i - 1], ext[i], ext[i + 1], ext[i + 2]
        for j in range(n):
            t = j / n
            out.append(tuple(0.5 * (2 * p1[k] + (-p0[k] + p2[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t * t
                                    + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t ** 3) for k in (0, 1)))
    out.append(tuple(pts[-1]))
    return out


def draw(h):
    s = h.site(318, -17.835259, 30.98797)
    part = h.part
    p = []

    def slab(a0, o0, a1, o1, width):
        """A box of the given width along the line from (a0, o0) to (a1, o1)."""
        da, do = a1 - a0, o1 - o0
        n = math.hypot(da, do)
        na, no = -do / n * width / 2, da / n * width / 2
        return s.ring([(a0 + na, o0 + no), (a1 + na, o1 + no), (a1 - na, o1 - no), (a0 - na, o0 - no)])

    def fan(a, o, r, deg0, deg1, n=24):
        pts = [(a, o)] + [(a + r * math.cos(math.radians(deg0 + (deg1 - deg0) * i / n)),
                           o + r * math.sin(math.radians(deg0 + (deg1 - deg0) * i / n))) for i in range(n + 1)]
        return s.ring(pts)

    # The platform before the tomb: a half disc about 40 m across the radius, with three steps round its rim.
    sa = 103.0
    for r, top in ((40.0, 0.5), (38.0, 1.0), (36.0, 1.5)):
        p.append(part(fan(sa, 0, r, -95, 95), top - 0.5, top))
    # The statue: plinth, the three figures, the flag behind them.
    p.append(part(s.circle(sa, 0, 2.6, 16), 1.5, 2.7))
    p.append(part(s.box(sa - 1.4, sa + 1.4, -1.8, 1.8), 2.7, 6.5))
    p.append(part(s.box(sa - 1.6, sa - 0.4, -1.6, 0.4), 6.5, 8.5, 1.0, 'pyramidal'))
    # The tomb walls: a shallow V behind the statue, open to the forecourt, stepping down outward from the slot.
    for side in (-1, 1):
        for (a0, o0), (a1, o1), top in (((88.0, 2.5), (93.5, 7.5), 6.5), ((93.5, 7.5), (99.0, 12.5), 5.0),
                                        ((99.0, 12.5), (104.5, 17.5), 3.5)):
            p.append(part(slab(a0, side * o0, a1, side * o1, 2.4), 1.5, top))
    # The stair up the axis from the slot towards the tower.
    p.append(part(s.box(36.0, 88.0, -3.0, 3.0), 0, 0.6))
    # The terraces: two bands of four curved steps, the inner step highest, wrapping round the hill to the tower.
    outer = smooth([(110.0, 44.0), (78.5, 56.8), (44.2, 60.3), (10.2, 49.0), (-15.0, 32.0)])
    inner = smooth([(92.4, 13.4), (69.3, 35.5), (46.5, 38.5), (23.1, 31.0), (1.8, 14.6)])
    for side in (-1, 1):
        for k in range(4):
            t0, t1 = k / 4, (k + 1) / 4
            ring0 = [(o[0] + (i[0] - o[0]) * t0, o[1] + (i[1] - o[1]) * t0) for o, i in zip(outer, inner)]
            ring1 = [(o[0] + (i[0] - o[0]) * t1, o[1] + (i[1] - o[1]) * t1) for o, i in zip(outer, inner)]
            pts = ring0 + list(reversed(ring1))
            p.append(part(s.ring([(a, side * o) for a, o in pts]), 0, 1.2 * (k + 1)))
    # The tower: four fins at its foot, each stepping down outward from the collar, then the obelisk and its finial.
    for da, do in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        for r0, r1, top in ((1.6, 4.5, 14.5), (4.5, 7.0, 10.0), (7.0, 9.5, 6.0), (9.5, 12.0, 2.5)):
            if da:
                ring = s.box(da * r0, da * r1, -0.9, 0.9) if da > 0 else s.box(-r1, -r0, -0.9, 0.9)
            else:
                ring = s.box(-0.9, 0.9, do * r0, do * r1) if do > 0 else s.box(-0.9, 0.9, -r1, -r0)
            p.append(part(ring, 0, top))
        # the collar: the arm at the top of each fin
        ring = s.box(-4.5, 4.5, -1.2, 1.2) if da else s.box(-1.2, 1.2, -4.5, 4.5)
        p.append(part(ring, 14.5, 16.0))
    p.append(part(s.box(-1.7, 1.7, -1.7, 1.7), 0, 16.0))
    p.append(part(s.box(-1.5, 1.5, -1.5, 1.5), 16.0, 28.0))
    p.append(part(s.box(-1.3, 1.3, -1.3, 1.3), 28.0, 38.5, 2.5, 'pyramidal'))
    p.append(part(s.circle(0, 0, 0.5, 8), 38.5, 40.0, 1.5, 'cone'))
    # The round domed drum beside the top of the stair.
    p.append(part(s.circle(24.0, 12.7, 4.75, 24), 0, 5.0, 1.5, 'dome'))
    # The mural walls, splayed at the front corners of the platform: a plinth, the brick wall falling away from the
    # pier, the pier and its bird.
    for side in (-1, 1):
        a0, o0, a1, o1 = 113.4, 45.4, 126.0, 57.9
        p.append(part(slab(a0, side * o0, a1 + 1.2, side * (o1 + 1.2), 3.0), 0, 1.0))
        L = math.hypot(a1 - a0, o1 - o0)
        for j, top in enumerate((4.0, 5.2, 6.5)):
            f0, f1 = j / 3, (j + 1) / 3
            p.append(part(slab(a0 + (a1 - a0) * f0, side * (o0 + (o1 - o0) * f0),
                               a0 + (a1 - a0) * f1, side * (o0 + (o1 - o0) * f1), 1.4), 1.0, top))
        ea, eo = a1 + (a1 - a0) / L * 1.0, o1 + (o1 - o0) / L * 1.0
        p.append(part(s.circle(ea, side * eo, 1.4, 4), 0, 7.5, 1.0, 'pyramidal'))
        p.append(part(s.circle(ea, side * eo, 0.6, 8), 7.5, 9.0))
    # The grandstand across the forecourt, rising away from it in four tiers.
    for k in range(4):
        p.append(part(s.box(166.0 + 7.5 * k, 173.5 + 7.5 * k, -22.0, 38.0), 0, 2.0 * (k + 1)))
    # The ground the monument covers, from the grandstand to the tower.
    hull = [(196, -22), (196, 38), (166, 40), (128, 60), (110, 45), (78.5, 58), (44, 62), (10, 50), (-15, 33),
            (-13, 0), (-15, -33), (10, -50), (44, -62), (78.5, -58), (110, -45), (128, -60), (166, -24)]
    o = s.ring(hull)
    mark = ['.....#.....',
            '.....#.....',
            '.....#.....',
            '.....#.....',
            '.....#.....',
            '...#####...',
            '.....#.....',
            '##...#...##',
            '###.###.###',
            '####.#.####',
            '###########']
    # Seen from the forecourt, looking up the axis to the south-east, as in the photographs.
    return {'o': [o], 'p': p, 'v': 138, 'g': mark}
