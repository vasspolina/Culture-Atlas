"""MACA, Museo de Arte Contemporaneo Atchugarry, Ruta 104 km 4.5, Manantiales (Uruguay), by Carlos Ott, opened 8 January
2022: one long wave of a roof on curved laminated-timber ribs, over a glass storey on a terrace; behind it a plain white
block, at its east end a white wall that curls round and rises to a blade, and beyond that a timber canopy like a shell.

OpenStreetMap does not map the building. The plan is read off satellite imagery (about 0.3 m a pixel; the mapped paths
and road lie on it to 2 or 3 m), so plan positions are measured. No height is published: they are worked out from the
museum's own drone photograph of the north side, taking the people on the terrace as 1.7 m and using the horizon to
allow for distance. The roof's crest comes to about 14 m over the lawn at the lower door, the blade to about 19 m; allow
2 m either way. The white block's height is from one distant photograph. The number of ribs is approximate, and the lean
of the ribs and wall is drawn as steps. The ground, which falls to the west, is drawn level at the lower door.

Points are pixels of a satellite crop, 0.12 m each: x runs east (along), y runs south (out).
"""
import math


def draw(h):
    s = h.site(90, -34.8659, -54.8212)

    def m(x, y):
        return (60 + x * 0.4 - 500) * 0.3, (540 + y * 0.4 - 500) * 0.3

    def q(*pts):
        return s.ring([m(x, y) for x, y in pts])

    def on(line, x):
        for (x0, y0), (x1, y1) in zip(line, line[1:]):
            if x <= x1:
                return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
        return line[-1][1]

    part = h.part
    north = [(200, 465), (300, 400), (400, 335), (500, 268), (600, 215), (680, 187), (760, 176), (840, 182), (900, 203),
             (960, 243), (1000, 285), (1030, 330), (1040, 368)]
    south = [(200, 467), (310, 452), (880, 395), (1000, 380), (1040, 370)]
    crest = [(200, 9.7), (300, 11.6), (420, 13.4), (540, 14.2), (650, 13.8), (760, 12.2), (860, 10.4), (930, 9.2), (985, 9.2), (1040, 10.5)]
    terrace = 3.0
    ground = q((40, 495), (200, 428), (400, 312), (560, 215), (680, 170), (760, 160), (850, 166), (920, 188), (990, 240),
               (1030, 295), (1040, 180), (1140, 95), (1218, 75), (1240, 275), (1155, 295), (1070, 315), (1066, 400),
               (1040, 445), (990, 470), (940, 462), (900, 430), (880, 398), (310, 455), (300, 478))
    p = [part(ground, 0, terrace)]
    # The glass storey, set back; the wall above it, further out; the roof, furthest.
    xs = [200, 260, 320, 380, 440, 500, 560, 620, 680, 740, 800, 860, 915, 965, 1005, 1040]

    def back(x, d):
        """The north edge moved in by d metres, square to the curve."""
        y0, y1 = on(north, max(200, x - 12)), on(north, min(1040, x + 12))
        dx, dy = min(1040, x + 12) - max(200, x - 12), y1 - y0
        n = math.hypot(dx, dy)
        return x - dy / n * d / 0.12, min(on(north, x) + dx / n * d / 0.12, on(south, x) - 1)

    glass = [back(x, 3.6) for x in xs[2:-2]]
    p.append(part(q(*(glass + [(990, 381), (880, 395), (310, 452)])), terrace, 5.6))
    for a, b in zip(xs, xs[1:]):
        ha, hb = on(crest, a), on(crest, b)
        lo, hi = min(ha, hb), max(ha, hb)
        down = 270 if hb > ha else 90
        if a >= 260 and b <= 1005:
            na, nb = back(a, 1.9), back(b, 1.9)
            p.append([[q(na, nb, (b, on(south, b)), (a, on(south, a)))], 5.6, round(hi - 0.6, 2), round(hi - lo, 2), 'skillion', down, 0])
        p.append([[q((a, on(north, a)), (b, on(north, b)), (b, on(south, b) + 1), (a, on(south, a) + 1))],
                  round(lo - 0.7, 2), round(hi, 2), round(hi - lo, 2), 'skillion', down, 0])
    # The ribs, one at each joint.
    for x in xs[1:-1]:
        (ax, ay), (bx, by) = back(x, 0.5), back(x, 2.6)
        p.append(part(q((ax - 3, ay), (ax + 3, ay), (bx + 3, by), (bx - 3, by)), terrace, round(on(crest, x) - 0.7, 2)))
    # The white block behind.
    p.append(part(q((310, 455), (880, 398), (895, 480), (315, 548)), 0, 8.0))
    # The wall that curls round the east end and climbs to its blade.
    curl = [(890, 392), (898, 420), (915, 443), (940, 460), (975, 468), (1010, 463), (1040, 440), (1058, 405), (1060, 365), (1046, 330)]
    for (x0, y0), (x1, y1), top in zip(curl, curl[1:], [19.0, 16.5, 13.5, 11.0, 9.5, 8.6, 8.0, 7.5, 7.0]):
        n = math.hypot(x1 - x0, y1 - y0)
        dx, dy = (y1 - y0) / n * 4, -(x1 - x0) / n * 4
        p.append(part(q((x0 + dx, y0 + dy), (x1 + dx, y1 + dy), (x1 - dx, y1 - dy), (x0 - dx, y0 - dy)), 0, top))
    # The stair that winds down outside it.
    p.append(part(q((1070, 315), (1150, 297), (1115, 420), (1060, 490), (1000, 510), (930, 485), (900, 440), (940, 466),
                    (1000, 472), (1050, 440), (1068, 395)), 0, 1.6))
    # The canopy: a shell on timber trees, low to the west and high to the east.
    shell = [((1012, 262), (1060, 153), (1075, 300), (1034, 304), 9.2, 10.2), ((1060, 153), (1120, 109), (1130, 291), (1075, 300), 10.2, 12.2),
             ((1120, 109), (1175, 90), (1185, 282), (1130, 291), 12.2, 14.0), ((1175, 90), (1216, 78), (1236, 274), (1185, 282), 14.0, 13.2)]
    for a, b, c, d, t0, t1 in shell:
        lo, hi = min(t0, t1), max(t0, t1)
        p.append([[q(a, b, c, d)], round(lo - 0.7, 2), hi, round(hi - lo, 2), 'skillion', 270 if t1 > t0 else 90, 0])
    for x, y, top in ((1050, 215, 9.0), (1065, 275, 9.0), (1110, 150, 10.8), (1125, 270, 11.2), (1190, 115, 12.6), (1205, 262, 12.4)):
        p.append(part(s.circle(*m(x, y), 0.7, 8), terrace, top))
    outline = [ground, q((310, 455), (880, 398), (895, 480), (315, 548))]
    # The wave of the roof on its ribs, the blade to its left.
    mark = ['.#.........',
            '.#...####..',
            '.#.#######.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '.#.#.#.#.#.',
            '###########',
            '###########']
    return {'o': outline, 'p': p, 'v': 165, 'g': mark}
