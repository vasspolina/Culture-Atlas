"""Museum of Asian Art of Corfu: the Palace of St Michael and St George (George Whitmore, 1819 to 1824), Corfu town.

A three-storey stone block with two wings running back towards the sea, a low hipped metal roof, a raised parapet over
the middle of the front, a long Doric colonnade before it, a triumphal arch at each end of the colonnade, and two curved
colonnades bending forward from the arches. The long ranges the curves run into are left out: the eastern one holds the
city's own gallery and a cafe, and nothing found says the museum uses the western one.

Plan: OpenStreetMap (way 345780778 and its parts), checked on the Hellenic Cadastre's and Esri's aerials; the main block
is moved 1.4 m west, because two photographs from the air and the Esri picture all put it there, centred on its colonnade.
Heights: no survey is open here. They were solved with the plan from two photographs from the air (visit.corfu.gr), which
agree within 0.4 m: colonnade 5.5 m, arches 9.1 m and cornice 15.1 m above the colonnade's floor, roof ridge 1.7 m over
the cornice, parapet 1.1 m. Estimated: the floor 0.9 m above the forecourt (five steps); the curve of the arches; the sunk
skylight; the back of the block, seen only from above. The columns are counted on a photograph (20) and spaced as mapped.

`along` runs east-south-east with the front (bearing 104), `out` runs south-south-west into the Spianada garden.
"""
import math


def draw(h):
    s = h.site(104, 39.62580556, 19.92475)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, to=None):
        p.append([[ring], base, top, rise, shape, to, 0])

    F, K, G, E, R = .9, 6.4, 10, 16, 17.7
    A0, A1 = -20.8, 24.7            # the block's ends
    B0, B1 = -7.2, 12               # the court between the wings
    # The block, its parapet, and the two wings.
    p.append(part(box(A0, A1, -16.5, 9.9), 0, E))
    p.append(part(box(A0, B0, -36, -16.5), 0, E))
    p.append(part(box(B1, A1, -36, -16.5), 0, E))
    p.append(part(box(-10, 13.8, 9, 10), E, E + 1.1))
    # Low roofs: one ridge along the front, one down each wing, and the lower roof at the back with its sunk skylight.
    rf = R - E
    ra, rb, ro = -14, 18.4, 4.6     # where the ridges meet
    slope = [([(A0, 9.7), (A1, 9.7), (rb, ro), (ra, ro)], 194),
             ([(ra, ro), (rb, ro), (B1, -.9), (B0, -.9)], 14)]
    for q, to in slope:
        roof(s.ring(q), E, R, rf, 'skillion', to)
    for q, to in (([(A0, 9.7), (ra, ro), (ra, -29.5), (A0, -36)], 284), ([(ra, ro), (B0, -.9), (B0, -36), (ra, -29.5)], 104),
                  ([(A1, 9.7), (rb, ro), (rb, -29.5), (A1, -36)], 104), ([(rb, ro), (B1, -.9), (B1, -36), (rb, -29.5)], 284),
                  ([(A0, -36), (ra, -29.5), (B0, -36)], 14), ([(B1, -36), (rb, -29.5), (A1, -36)], 14)):
        roof(s.ring(q), E, R, rf, 'skillion', to)
    p.append(part(box(B0, B1, -3.4, -.9), E, E + .5))
    p.append(part(box(B0, -3.4, -12, -3.4), E, E + .5))
    p.append(part(box(8.4, B1, -12, -3.4), E, E + .5))
    p.append(part(box(B0, B1, -16.5, -12), E, E + .5))
    # The colonnade: floor, twenty columns, entablature with the roof behind it, and the steps in the middle.
    p.append(part(box(-22.4, 26.3, 9.9, 16), 0, F))
    p.append(part(box(-22.4, 26.3, 9.9, 15.7), K - 1.1, K))
    for i in range(20):
        p.append(part(s.circle(1.95 + (i - 9.5) * 2.3, 15.1, .45, 12), F, K - 1.1))
    p.append(part(box(-2.4, 6.4, 16, 17), 0, .6))
    p.append(part(box(-2.4, 6.4, 17, 18), 0, .3))
    # An arch at each end: four piers, the arch in steps, the block over it.
    for a0, a1 in ((-30.4, -22.4), (26.3, 33.3)):
        m, w = (a0 + a1) / 2, (a1 - a0) / 2
        for x0, x1 in ((a0, a0 + 1.7), (a1 - 1.7, a1)):
            p.append(part(box(x0, x1, 10.2, 11.7), 0, 6.2))
            p.append(part(box(x0, x1, 14.3, 15.9), 0, 6.2))
            p.append(part(box(x0, x1, 10.2, 15.9), 5.3, 6.2))
        r = w - 1.7
        for z0, z1 in ((6.2, 7), (7, 7.7), (7.7, 8.3)):
            c = r * math.sqrt(max(0, 1 - ((z0 + z1) / 2 - 6.2) ** 2 / 2.3 ** 2))
            p.append(part(box(a0, m - c, 10.2, 15.9), z0, z1))
            p.append(part(box(m + c, a1, 10.2, 15.9), z0, z1))
        p.append(part(box(a0, a1, 10.2, 15.9), 8.3, G))
    # The curved colonnades: a wall behind, columns along the curve, one roof over both.
    east = [(33.3, 15.9), (35.8, 16.9), (37.5, 17.8), (39.2, 19.1), (40.3, 20.2), (41.3, 21.9), (42.1, 23.5), (42.4, 25.1), (42.6, 27.3)]
    west = [(-30.4, 15.7), (-31.4, 16), (-33.2, 17), (-35.3, 18.4), (-37.3, 20.3), (-38.4, 22.3), (-38.8, 23.8), (-39.1, 26.5)]
    for c, x, y in ((east, 43.9, 11), (west, -40.2, 9.8)):
        d = 1 if x > 0 else -1
        p.append(part(s.ring(c + [(x, c[-1][1]), (x, y), (c[0][0], y)]), K - 1.1, K))
        p.append(part(box(*sorted((c[0][0], x)), y, y + .6), 0, K - 1.1))
        p.append(part(box(*sorted((x, x - d * .6)), y + .6, c[-1][1]), 0, K - 1.1))
        run = [0]
        for (a, b), (e, f) in zip(c, c[1:]):
            run.append(run[-1] + math.hypot(e - a, f - b))
        for i in range(1, 8):
            t = run[-1] * i / 7.4
            j = max(k for k in range(len(c) - 1) if run[k] <= t)
            u = (t - run[j]) / (run[j + 1] - run[j])
            a, o = c[j][0] + (c[j + 1][0] - c[j][0]) * u, c[j][1] + (c[j + 1][1] - c[j][1]) * u
            p.append(part(s.circle(a + d * .3, o - .5, .4, 10), 0, K - 1.1))

    outline = s.ring([(-40.2, 9.8), (A0, 9.8), (A0, -36), (B0, -36), (B0, -16.5), (B1, -16.5), (B1, -36), (A1, -36), (A1, 10.2), (43.9, 11),
                      (43.9, 27.3)] + east[::-1] + [(26.3, 16), (-22.4, 16)] + west + [(-40.2, 26.5)])
    # The front: the block with its raised middle, the colonnade, an arch at either end.
    mark = ['...#####...',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [outline], 'p': p, 'v': 14, 'g': mark}
