"""Russborough House, near Blessington, County Wicklow (Richard Cassels, for Joseph Leeson, begun 1741).

The house, its two curved colonnades, the two seven-bay pavilions and the two arched gates with cupolas beyond them, which
together make a front of about 210 m with the yards (Irish Times; the museum gives 700 feet).
Sources: the National Inventory of Architectural Heritage, no. 16400503 (description, photographs of the front, the two
halves, the west colonnade and a gate); the drone view of the whole front on russborough.ie; OpenStreetMap's outline;
Esri's aerial view, from which the gates are placed.
Measured: the plan (OpenStreetMap: house 29.8 by 23.1 m, pavilions 25.2 by 15.2 m). No height is published. Read off
the square-on front photograph, scaled by the 29.8 m front: string cornice 9.7 m, main cornice 13.6 m, ridge about 16.8 m,
chimneys 19 m, colonnade 6.4 m; the pavilions (cornice 7.8 m) and gates (8 m, cupola 11.5 m) from the wider views.
Estimated: the roof round its middle well, the back of the colonnades and the low buildings behind. The walls between
pavilions and gates are drawn 3 m high; the stable yards behind are left out.
`along` runs east-north-east along the front (bearing 61); `out` runs south-south-east from the front into the forecourt.
"""


import math


def draw(h):
    k = 111320 * 0.59986
    s = h.site(61.0, h.pin[0] + 27.6 / 111320, h.pin[1] - 26.8 / k)      # the west corner of the house front
    part = h.part
    L, D = 29.8, 23.1
    m = L / 2
    p = []
    # the house
    p.append(part(s.box(0, L, -D, 0), 0, 9.3))
    p.append(part(s.box(-0.4, L + 0.4, -D - 0.4, 0.4), 9.3, 9.8))                 # the lower cornice
    p.append(part(s.box(0, L, -D, 0), 9.8, 13.2))
    p.append(part(s.box(-0.4, L + 0.4, -D - 0.4, 0.4), 13.2, 13.7))               # the main cornice
    p.append(part(s.box(0.8, L - 0.8, -9.6, -0.8), 13.7, 16.8, 3.1, 'hipped'))    # four ranges of slates round a well
    p.append(part(s.box(0.8, L - 0.8, -D + 0.8, -D + 9.6), 13.7, 16.8, 3.1, 'hipped'))
    p.append(part(s.box(0.8, 9.6, -D + 5.2, -5.2), 13.7, 16.8, 3.1, 'gabled'))
    p.append(part(s.box(L - 9.6, L - 0.8, -D + 5.2, -5.2), 13.7, 16.8, 3.1, 'gabled'))
    p.append(part(s.circle(m, -D / 2, 1.9, 20), 13.7, 16.2, 1.6, 'dome'))         # the roof light
    for a in (-8.0, 8.0):
        p.append(part(s.box(m + a - 1.1, m + a + 1.1, -6.2, -4.4), 15.0, 19.0))   # chimneys
    for a in (0.3, L - 0.3):                                                      # the urns at the corners
        p.append(part(s.circle(a, -0.3, 0.4, 10), 13.7, 15.1))
    # the frontispiece: four columns, a pediment, the steps
    for a in (-4.3, -1.5, 1.5, 4.3):
        p.append(part(s.circle(m + a, 0.5, 0.42, 14), 3.0, 8.6))
    p.append(part(s.box(m - 4.9, m + 4.9, 0, 1.0), 0, 3.0))
    p.append(part(s.box(m - 4.9, m + 4.9, 0, 1.0), 8.6, 9.8))
    ped = part(s.box(m - 5.2, m + 5.2, 0, 1.3), 9.8, 12.2, 2.4, 'gabled')
    ped[6] = 1                                                                    # its ridge runs front to back
    p.append(ped)
    for i in range(5):
        p.append(part(s.box(m - 4.4, m + 4.4, 1.0 + i, 2.0 + i), 0, 2.7 - i * 0.55))
    for a in (-4.8, 4.8):
        p.append(part(s.box(m + a - 0.4, m + a + 0.4, 1.0, 6.2), 0, 2.9))
    for sgn in (-1, 1):
        def bx(a0, a1, o0, o1):      # a box given for the east side, mirrored for the west
            return s.box(*sorted((m + sgn * a0, m + sgn * a1)), o0, o1)
        # the colonnade, a quarter circle, with the passage and its slates behind
        ca, co = m + sgn * 13.9, 12.0
        d0 = 270 if sgn > 0 else 180
        p.append(part(s.arc(ca, co, 10.0, 13.6, d0, d0 + 90, 14), 0, 0.5))
        p.append(part(s.arc(ca, co, 10.0, 13.6, d0, d0 + 90, 14), 5.4, 6.4))
        p.append(part(s.arc(ca, co, 13.0, 16.5, d0, d0 + 90, 14), 0, 7.2))
        for i in range(8):
            t = math.radians(d0 + 5 + 80 * i / 7)
            p.append(part(s.circle(ca + 10.5 * math.cos(t), co + 10.5 * math.sin(t), 0.38, 10), 0.5, 5.4))
        # the pavilion
        p.append(part(bx(26.3, 51.5, 11.3, 26.5), 0, 7.3))
        p.append(part(bx(35.0, 42.8, 26.5, 26.9), 0, 7.3))
        p.append(part(bx(25.9, 51.9, 10.9, 27.0), 7.3, 7.8))
        p.append(part(bx(27.1, 50.7, 12.1, 25.7), 7.8, 10.2, 2.4, 'hipped'))
        for a in (33.4, 44.4):
            p.append(part(bx(a - 1.0, a + 1.0, 18.0, 19.8), 9.0, 12.4))
        # the wall to the gate, the gate's two piers, its arch, attic and cupola
        p.append(part(bx(51.5, 69.2, 22.4, 23.0), 0, 3.0))
        g = 72.4
        p.append(part(bx(g - 3.3, g - 1.5, 21.0, 23.6), 0, 6.2))
        p.append(part(bx(g + 1.5, g + 3.3, 21.0, 23.6), 0, 6.2))
        p.append(part(bx(g - 3.5, g + 3.5, 20.8, 23.8), 5.0, 6.5))
        p.append(part(bx(g - 2.1, g + 2.1, 21.2, 23.4), 6.5, 8.3, 0.6, 'round'))
        p.append(part(s.circle(m + sgn * g, 22.3, 0.8, 12), 8.0, 11.5, 0.9, 'dome'))
    # low buildings behind the east colonnade, and the round-ended room beside the west pavilion
    p.append(part(s.ring([(37.0, -7.8), (49.5, -7.9), (49.5, 6.0), (43.6, 6.0), (41.6, 1.6), (37.0, -3.4)]), 0, 4.2))
    p.append(part(s.ring([(-37.0, 15.6), (-41.0, 15.8), (-43.6, 17.2), (-44.2, 19.2), (-43.4, 21.4), (-41.0, 22.8), (-37.0, 22.8)]), 0, 4.8, 1.8, 'pyramidal'))
    o = [[-37.9, 11.4], [-17.8, 11.1], [-16.4, 4.9], [-13.3, 1], [-8, -4.4], [-1, -5.0], [-1.0, -D], [L + 0.6, -D], [L + 0.6, -7.9], [49.5, -7.9],
         [49.5, 6.0], [57.7, 6.2], [57.6, 10.8], [66.4, 11.0], [66.4, 26.5], [41.2, 26.5], [40.2, 10.8], [38.3, 10.8], [36.6, 5.8], [33.9, 3.1], [L, 1.6],
         [L, 0], [0, 0], [0, 1.6], [-5.1, 3.7], [-8.5, 8.2], [-9.2, 11.6], [-11.4, 11.6], [-11.4, 26.5], [-36.6, 26.5], [-37.2, 22.8], [-41, 22.8], [-44.1, 19], [-41, 15.7], [-37.4, 15.6]]
    mark = ['....#.#....',
            '...#####...',
            '...#####...',
            '...#.#.#...',
            '...#####...',
            '###.#.#.###',
            '#.#######.#',
            '###.#.#.###']
    return {'o': [s.ring(o)], 'p': p, 'v': 331, 'g': mark}
