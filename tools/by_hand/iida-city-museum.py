"""Iida City Museum: a long pleated metal roof like a mountain ridge, with roof terraces, a dome and a tower behind it.

By Hiroshi Hara (the museum's page on the building); completed in 1988, opened in 1989. The plan is measured from the
museum's own floor plans, scaled to OpenStreetMap's outline and the aerial picture of Japan's mapping agency. The planetarium
is 12 m across on that plan. The shapes come from the museum's photographs (two from the air, others of front and back) and
the cutaway sketch and photographs of studio-sakyo.jp. No height is published; all are estimated from the photographs: gallery
terrace 5.5 m, upper terraces 8.5 m, ridge 11 m with its peaks at 13 m, dome 14 m, scalloped tower 19 m.
`along` runs east-south-east (111.1 degrees) with the long front, `out` runs to the back, south-south-west.
"""

def draw(h):
    s = h.site(111.1, 35.512023, 137.830599)
    NORTH = 21.1                                   # the way the front slope and the stairs fall

    def slope(pts, base, low, high):
        q = h.part(s.ring(pts), base, high, round(high - low, 2), 'skillion')
        q[5] = NORTH
        return q

    def z(o):                                      # the plane of the big front roof
        return round(11 + (o + 1.5) * 0.42, 2)

    def rect(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]

    p = []
    # The big front roof over the lobby, with its zigzag eave and the three prows over the low offices.
    front = [(-42.5, -1.5), (-42.5, -5.5), (-35, -8.8), (-31, -5.6), (-24, -9.8), (-24, -10.4), (12.5, -10.4), (13.5, -11.2), (17.5, -8.6),
             (21, -11.2), (28.4, -14.9), (35.4, -7.2), (35.4, -1.5)]
    p.append(slope(front, 0, z(-14.9), 11))
    for a in (-15.9, -3.9, 12.9):
        p.append(slope([(a, -14.9), (a, -10.4), (a - 7.8, -10.4)], 4.9, z(-14.9), z(-10.4)))
    # The peaks along its ridge.
    for a, w, t in ((-38, 8, 12.4), (-30, 7, 12.8), (-23, 6, 12.8), (-16.5, 6, 13), (-10.5, 5.5, 12.8), (-4.5, 6, 13), (2, 6, 13), (8.5, 6, 12.8),
                    (15, 6.5, 13), (22, 7, 13), (30, 9, 13.4)):
        p.append(h.part(s.box(a - w / 2, a + w / 2, -5.5, 0.8), 9, t, round(t - 9.4, 2), 'pyramidal'))
    # The low offices under small vaults, and the porch between them.
    for a0, a1, n in ((-23.7, -16.4, 3), (-16.4, -4.6, 4), (-4.6, 12.5, 6)):
        w = (a1 - a0) / n
        if n != 4:
            p.append(h.part(s.box(a0, a1, -15, -10.4), 0, 3.4))
        for i in range(n):
            q = h.part(s.box(a0 + i * w, a0 + (i + 1) * w, -15, -10.4), 3.2, 4.8, 1.4, 'round')
            q[5] = 111.1
            p.append(q)
    for a in (-13.5, -10.5, -7.5):
        p.append(h.part(s.box(a - 0.3, a + 0.3, -14.6, -14), 0, 3.2))
    # The galleries behind, with roof terraces on them; two small courts lie between.
    p += [
        h.part(s.box(-42.8, 21.8, -1.5, 14.3), 0, 8.5),
        h.part(s.box(-2, 12.3, 1.5, 14.3), 8.5, 10.5),
        h.part(s.box(-34, -19, 1, 14.5), 8.5, 9.8),
        h.part(s.circle(-26.5, 7.7, 6.4, 32), 9.8, 14, 4.2, 'dome'),
    ]
    for a in (-38, -11, 16.8):
        q = h.part(s.box(a - 3.4, a + 3.4, 1.5, 13), 8.5, 11, 1.5, 'gabled')
        q[6] = 0
        p.append(q)
    p += [
        h.part(s.box(21.8, 36.5, -1.5, 5), 0, 8.5),
        h.part(s.box(21.8, 31.5, 5, 14.3), 0, 5.5),
        slope(rect(31.5, 36.5, 5, 14.3), 0, 8.5, 12.4),
    ]
    # The back range: its upper floor stands on a line of columns over an open walk.
    p += [h.part(s.box(-57.5, 36.5, 18.8, 24), 4, 8.5), h.part(s.box(-57.5, 36.5, 14.3, 18.8), 0, 8.5)]
    for i in range(16):
        a = -57 + i * 6.2
        p.append(h.part(s.box(a - 0.35, a + 0.35, 23.2, 23.9), 0, 4))
    # The lookout block at the east end, the scalloped tower and the stair tower beside it.
    p += [
        h.part(s.box(21.8, 36.5, 14.3, 24), 8.5, 12.4),
        h.part(s.box(21.8, 36.5, 18.6, 24), 13.8, 17),
        h.part(s.box(22.5, 35.8, 19.4, 23.2), 12.4, 13.8),
        h.part(s.box(-2.5, 8.5, 18.4, 24), 8.5, 17.4),
        h.part(s.box(-7.3, -4.7, 18.6, 24), 8.5, 18),
    ]
    for i in range(3):
        q = h.part(s.box(-2.5 + i * 11 / 3, -2.5 + (i + 1) * 11 / 3, 18.4, 24), 17.2, 19, 1.6, 'round')
        q[5] = 111.1
        p.append(q)
    # The open concrete frames round the back terraces.
    for a0, a1 in ((-57.5, -43), (-34, -19.5)):
        p.append(h.part(s.box(a0, a1, 23.4, 24), 11.2, 12))
        n = 4
        for i in range(n + 1):
            a = a0 + 0.3 + i * (a1 - a0 - 0.6) / n
            p.append(h.part(s.box(a - 0.3, a + 0.3, 23.4, 24), 8.5, 11.2))
    # The west end: broad stairs from the street to a landing, then narrower ones to the upper terrace.
    p += [
        slope(rect(-57.5, -43, -14.8, -4), 0, 0.3, 5.5),
        h.part(s.box(-57.5, -43, -4, 5), 0, 5.5),
        slope(rect(-57.5, -51.5, 0, 9), 5.4, 5.5, 8.5),
        h.part(s.box(-51.5, -43, 5, 9.4), 0, 8.5),
        h.part(s.box(-57.5, -51.5, 5, 14.3), 0, 5.5),
        h.part(s.box(-57.5, -51.5, 9, 14.3), 5.5, 8.5),
        h.part(s.box(-51.5, -43, 9.4, 14.3), 0, 5.5),
    ]
    # The east wing: the citizens' gallery with a terrace on it, reached by stairs at its far end.
    wing = [(36.5, -14.8), (55.5, -14.8), (55.5, 4.6), (53, 4.4), (48.2, -3.4), (43.5, -1.9), (39.5, 4), (41.3, 7.4), (36.5, 7.4)]
    p += [
        h.part(s.ring(wing), 0, 5.5),
        slope(rect(55.5, 62, -13.4, 0), 0, 0.3, 5.5),
        h.part(s.box(55.5, 62, 0, 4.6), 0, 5.5),
        h.part(s.box(37, 43.5, -8, -1.5), 7.7, 10.4, 2.4, 'pyramidal'),
    ]
    for a in (37.8, 42.7):
        for o in (-7.2, -2.3):
            p.append(h.part(s.box(a - 0.35, a + 0.35, o - 0.35, o + 0.35), 5.5, 7.7))
    o = [(-57.5, -14.8), (-43, -14.8), (-42.5, -5.5), (-35, -8.8), (-31, -5.6), (-24, -9.8), (-24, -15), (12.9, -15), (13.5, -11.2), (17.5, -8.6), (21, -11.2),
         (28.4, -14.9), (35.4, -7.2), (36.5, -14.8), (55.5, -14.8), (62, -13.4), (62, 4.6), (53, 4.4), (48.2, -3.4), (43.5, -1.9), (39.5, 4),
         (41.3, 7.4), (36.5, 7.4), (36.5, 24), (-57.5, 24)]
    mark = ['....###....',
            '....#.#....',
            '....###....',
            '.#..#.#.#..',
            '####.#.###.',
            '###########',
            '###########',
            '#.#.#.#.#.#']
    return {'o': [s.ring(o)], 'p': p, 'v': 192, 'g': mark}
