"""Locomotion, Shildon: the Main Hall (2004), one long low arch over the engines, and the New Hall (2024, AOC Architecture), a
shed whose roof falls to one side from a thin tall sign wall at the entrance corner.

Measured: the arch of the Main Hall, from the Environment Agency's open 1 m lidar (first return): 5.0 m at the eaves and 8.75 m
at the crown above the paving in front (115.2 m above sea). Its outline is OpenStreetMap's (way 31426337), which the aerial
confirms; the lidar sat about 1 m to one side and 2 m back, and was moved onto it.
The New Hall is newer than the lidar. Its plan comes from the architect's floor plan with its scale bar (75.4 by 27.7 m, eaves
that zigzag between 1 and 2.5 m out), laid on OpenStreetMap's outline (way 1323558383) and a recent aerial, which agree. Its
heights are read from the architect's square-on photograph of the front against the 27.7 m width: 8.0 m and 5.75 m at the two
sides, 11.9 m the sign wall, 3.9 m the entrance, each within about 0.3 m.
Estimated: how far the arch reaches past the glass at both ends (3.5 m) and at the sides (1 m), the stone-basket walls beside the
doors, and the store behind the New Hall (2.8 m high).
Each hall is counted from its own ground; the New Hall really stands about 3.7 m higher than the Main Hall.
Not drawn: the older railway buildings further along the line, beyond the station, and the solar panels.
In each frame `out` runs towards the doors: at 295.1 degrees for the Main Hall, 140.3 degrees for the New Hall.
"""
import math


def draw(h):
    P = h.part
    p = []

    # Main Hall
    s = h.site(205.1, 54.62405, -1.62998)
    W, L, crown, eave = 22.6, 80.4, 8.75, 5.0
    R = (W * W + (crown - eave) ** 2) / (2 * (crown - eave))
    top = lambda a: crown - R + math.sqrt(R * R - a * a)
    n = 12
    for i in range(n):
        a0, a1 = -W + 2 * W * i / n, -W + 2 * W * (i + 1) / n
        z0, z1 = top(a0), top(a1)
        hi, lo = round(max(z0, z1), 2), min(z0, z1)
        r = round(hi - lo, 2)
        # the roof, from end to end, and under it the hall, set back behind the glass
        q = P(s.box(a0, a1, -L, L), round(lo - 0.5, 2), hi, r, 'skillion')
        q[5] = 205.1 if a0 + a1 > 0 else 25.1
        p.append(q)
        p.append(P(s.box(max(a0, -21.6), min(a1, 21.6), -L + 3.5, L - 3.5), 0, round(lo - 0.5, 2)))
    for a0, a1 in ((-22, -16.4), (16.4, 22)):
        p.append(P(s.box(a0, a1, L - 3.5, L - 2), 0, 2.7))

    # New Hall
    t = h.site(50.3, 54.62465, -1.6336)
    p.append(P(t.box(-14, 13.7, -39.1, 36.3), 0, 5.2))
    eaves = [(-15.1, -39.1), (-16.55, -26.5), (-15.1, -13.9), (-16.55, -1.35), (-15.1, 11.1), (-16.55, 23.7), (-15.1, 36.3)]
    q = P(t.ring([(13.7, 36.3), (13.7, -39.1)] + eaves), 5.2, 8.0, 2.45, 'skillion')
    q[5] = 230.3
    p.append(q)
    p.append(P(t.box(12.8, 13.7, 32.3, 36.3), 0, 11.9))       # sign wall
    p.append(P(t.box(13.7, 17.7, 32.3, 36.3), 0, 3.9))        # entrance
    p.append(P(t.box(-14, -7.4, -41.3, -39.1), 0, 2.8))       # store
    new = [(13.7, 32.3), (13.7, -39.1), (-7.4, -39.1), (-7.4, -41.3), (-14, -41.3), (-14, -39.1)] + eaves + [(17.7, 36.3), (17.7, 32.3)]
    return {'o': [s.box(-W, W, -L, L), t.ring(new)], 'p': p, 'v': 125,
            'g': ['...#####...',
                  '.#########.',
                  '###.....###',
                  '#.........#',
                  '#.#######.#',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#']}
