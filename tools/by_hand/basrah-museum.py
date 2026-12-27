"""Basrah Museum, Basra: the Lakeside Palace built for Saddam Hussein in 1990, a museum since 2016 (dates from The Art
Newspaper and the museum's record).

An eight-sided stone palace round a domed hall, with two long flat-roofed wings going off behind it at right angles, so
that from the lake it reads as one wide low front with a second tier set back on it. In the middle of the lake front a
deep hipped canopy leans out over a carved wooden balcony; behind it stands the shallow dome. The columned entrance, seen only
close to, could not be placed on the plan and is not drawn.

Measured: the outline from OpenStreetMap (way 1070482350), which satellite imagery (Esri) confirms; the dome (12.5 m
across), canopy and upper tier from that imagery. Estimated: all heights, scaled from a photograph across the water by the
width of the upper tier: wings and lower tier 9 m, upper tier 13 m, canopy 13.4 m, dome 16.5 m.
Seen: the lake front, the entrance close to, from above.

`along` runs south-east with the lake front (bearing 139.5), `out` runs south-west to the lake; 0, 0 is the dome.
"""


def draw(h):
    s = h.site(139.5, 30.497407, 47.860995)
    part, box = h.part, s.box
    p = []
    outline = [(19, -6.7), (33.8, -21.7), (20.5, -33.8), (6.1, -19.4), (-1.6, -26.2), (-7.2, -21.6), (-20.3, -34.8),
               (-33.9, -22.4), (-18.9, -7.9), (-19.9, .8), (-22.3, 2.8), (-22.8, 8.8), (-20.4, 10.9), (-20.6, 17.5),
               (-16, 23), (-11.4, 22.7), (-5.5, 29.5), (4.3, 30), (11.1, 23.5), (16.1, 24.1), (20.2, 19.6), (20.2, 11.5),
               (22.4, 9.9), (22, 4.3), (19.1, 2.3)]
    # The lower tier, with the wings, and the parapets of the wings standing a little over their roofs.
    p.append(part(s.ring([(19, -6.7), (6.1, -19.4), (-1.6, -26.2), (-7.2, -21.6)] + outline[8:15] + [(-11.4, 22.7), (11.1, 23.5)] + outline[19:]), 0, 9))
    for ring in ([(19, -6.7), (33.8, -21.7), (20.5, -33.8), (6.1, -19.4)], [(-7.2, -21.6), (-20.3, -34.8), (-33.9, -22.4), (-18.9, -7.9)]):
        p.append(part(s.ring(ring), 0, 8.4))
        n = len(ring)
        cx, cy = sum(q[0] for q in ring) / n, sum(q[1] for q in ring) / n
        for i in range(3):
            a, b = ring[i], ring[i + 1]
            inner = [(q[0] + (cx - q[0]) * .06, q[1] + (cy - q[1]) * .06) for q in (b, a)]
            p.append(part(s.ring([a, b] + inner), 8.4, 9.2))
    # The upper tier, set back.
    p.append(part(s.ring([(-17.5, 8), (-17.5, 17), (-13.5, 20.6), (13.5, 20.6), (17.5, 17), (17.5, 1), (12, -4.5), (7, -9.5), (-7, -9.5), (-12, -4.5), (-17.5, 1)]), 9, 12.4))
    p.append(part(box(-14, 14, 18.4, 21), 12.4, 13.2))
    # The high roofs either side of the dome, and the roof-lights that fan out from it.
    for d in (-1, 1):
        p.append(part(box(*sorted((d * 5, d * 17)), -3, 2.3), 9, 13.2))
    for a0, o0, a1, o1 in ((-3.6, 5.6, -8, 16), (0, 6.5, -1.5, 16), (3.4, 5.6, 5.5, 17), (-7, 3, -14, 11), (7, 3, 14, 11)):
        L = ((a1 - a0) ** 2 + (o1 - o0) ** 2) ** .5
        x, y = (o1 - o0) / L * .9, -(a1 - a0) / L * .9
        p.append(part(s.ring([(a0 + x, o0 + y), (a1 + x, o1 + y), (a1 - x, o1 - y), (a0 - x, o0 - y)]), 12.4, 13.1))
    # The dome on its low drum.
    p.append(part(s.circle(0, 0, 6.6, 32), 9, 13.4))
    q = part(s.circle(0, 0, 6.25, 40), 13.4, 16.5)
    q[3], q[4] = 3.1, 'dome'
    p.append(q)
    # The lake front's middle: the bay, its balcony, and the hipped canopy over it, in steps.
    p.append(part(s.ring([(-9, 22), (9, 22), (5, 26.5), (-5, 26.5)]), 0, 9.6))
    p.append(part(box(-5, 5, 25.5, 29), 4.6, 6))
    for a in (-4.5, 4.5):
        p.append(part(s.circle(a, 28.4, .45, 10), 0, 4.6))
        p.append(part(s.circle(a, 28.4, .25, 8), 6, 10.2))
    for i in range(6):
        c = i / 6
        p.append(part(s.ring([(-10.5 + c, 20.5), (10.5 - c, 20.5), (10.5 - c, 22.5), (6.6 - c, 31 - 8 * c), (-6.6 + c, 31 - 8 * c), (-10.5 + c, 22.5)]), 10.2 + 3.2 * c, 10.2 + 3.2 * (c + 1 / 6)))
    # From the lake: the dome, the upper tier with the canopy, the long low front.
    mark = ['....###....',
            '...#####...',
            '.#########.',
            '.##.###.##.',
            '.##.....##.',
            '###########',
            '####.#.####',
            '#.#.###.#.#',
            '#.#.#.#.#.#']
    return {'o': [s.ring(outline)], 'p': p, 'v': 49.5, 'g': mark}
