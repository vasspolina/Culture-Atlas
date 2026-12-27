"""Staten Island Museum: Building A of Sailors' Snug Harbor, 1000 Richmond Terrace, Staten Island (1879).

One of the row of Greek Revival fronts at Snug Harbor, now the museum (renovated by Gluckman Tang). Sources:
OpenStreetMap's outline and height (15.2 m, from the city's building footprints), photographs of the front and the west
side (AIA New York; National Trust, Bruce Damonte; LiRo) and Esri's aerial view, which shows the roof's four ridges.
Measured: the plan, 38.5 by 16.3 m, and the 15.2 m. Read off the photographs, scaled by that height: the steps (1.8 m),
the six columns, the entablature, the pediment. Estimated: the depth of the portico (3.7 m) and of the steps.
The low links to Building B and the other halls of the row are separate buildings and are left out; so is the small light
well beside the crossing of the roof.
`along` runs along the front from west to east; `out` runs from the front back to the south.
"""


def draw(h):
    s = h.site(106.4, 40.644531, -74.10271)
    part = h.part
    n = [s.of(q) for q in OUT]
    a0 = (n[0][0] + n[3][0]) / 2; a1 = (n[1][0] + n[2][0]) / 2
    o0 = (n[0][1] + n[1][1]) / 2; o1 = (n[2][1] + n[3][1]) / 2
    m = (a0 + a1) / 2
    wall = o0 + 3.7
    p = []
    p.append(part(s.box(a0, a1, o0, o1), 0, 1.8))                                             # the base
    p.append(part(s.box(a0 + 0.3, a1 - 0.3, wall, o1), 1.8, 11.4))                            # the hall
    for i in range(6):                                                                        # the portico's six columns
        p.append(part(s.circle(a0 + 1.0 + (a1 - a0 - 2.0) * i / 5, o0 + 0.9, 0.55, 14), 1.8, 11.4))
    for a in (a0 + 0.3, a1 - 1.3):                                                            # the wall's end piers
        p.append(part(s.box(a, a + 1.0, wall - 0.3, wall), 1.8, 11.4))
    p.append(part(s.box(a0, a1, o0, o1), 11.4, 12.5))                                         # the entablature, all round
    p.append(part(s.box(a0 - 0.5, a1 + 0.5, o0 - 0.5, o1 + 0.5), 12.5, 15.2, 2.3, 'gabled'))  # the roof: a pediment at each end
    c = (o0 + o1) / 2 + 0.3
    p.append(part(s.box(a0 - 0.5, a1 + 0.5, c - 4.6, c + 4.6), 12.5, 15.2, 2.3, 'gabled'))    # and one on each long side
    for i in range(6):                                                                        # the steps, between two blocks
        p.append(part(s.box(a0 + 1.6, a1 - 1.6, o0 - 2.4 + 0.4 * i, o0), 0.3 * i, 0.3 * (i + 1)))
    for a in (a0, a1 - 1.6):
        p.append(part(s.box(a, a + 1.6, o0 - 1.6, o0), 0, 1.7))
    for o in (c - 9.5, c + 9.2):                                                              # small vents on the slopes
        for a in (m - 1.6, m + 1.6):
            p.append(part(s.box(a - 0.5, a + 0.5, o - 0.5, o + 0.5), 14.0, 15.1))
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '...........',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [s.box(a0, a1, o0, o1)], 'p': p, 'v': 178, 'g': mark}


# the hall's four corners as OpenStreetMap has them, from the north-west one round by the north-east
K = 40.644531
E = 111320 * 0.758777
OUT = [[-74.10271 + e / E, K + n / 111320] for e, n in ((-5.3, 20.0), (10.3, 15.4), (-0.3, -21.5), (-16.0, -17.0))]
