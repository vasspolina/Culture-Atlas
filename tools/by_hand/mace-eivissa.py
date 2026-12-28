"""Museu d'Art Contemporani d'Eivissa (MACE), Dalt Vila, Ibiza: the Sala de Armas of 1727 (after plans by the
engineer Simon Poulet) and the new building of the architect Victor Beltran Roca, reopened in 2012 (dates and names
from the museum and Periodico de Ibiza).

The old building is a stone block under one low tiled gable, its pediment to the north. The new one is white and
mostly underground: a terrace over the galleries, walled towards the street, with a wide flight of steps up from the
square, a low slab over the strip windows and a tall glass-ended box against the old wall.
Measured: the old building's walls (Spanish cadastre and OpenStreetMap agree); the new building's edges, read off the
state aerial photograph (PNOA) with an error of about 1 m, since neither map has them. Estimated from photographs
(illesbalears.travel, eivissa.es, ib3.org), scaled by people and doors: every height. The ground falls to the west;
the model stands on the level of the square at the entrance.

`along` runs east and `out` south, in metres from the pin.
"""


def draw(h):
    s = h.site(90, 38.90831111, 1.43629722)
    part = h.part

    def poly(pts, top, base=0, roof=0, shape=''):
        return part(s.ring(pts), base, top, roof, shape)

    TERR = 4.3
    old = [(-5.2, -14.9), (10.7, -11.2), (6.3, 12.6), (-11.2, 6.3)]
    terrace = [(-33.8, -18.2), (-24.0, -30.2), (-6.7, -21.2), (-3.0, -18.0), (-4.6, -14.8), (-8.4, -5.6),
               (-14.2, -7.2), (-13.6, -10.4), (-28.0, -14.0), (-27.0, -20.8)]
    p = [
        poly(old, 11.0, 0, 3.0, 'gabled'),
        poly(terrace, TERR),
        # The parapets on the street, north and west.
        poly([(-24.0, -30.2), (-6.7, -21.2), (-6.9, -20.7), (-23.9, -29.5)], 5.1, TERR),
        poly([(-33.8, -18.2), (-24.0, -30.2), (-23.9, -29.5), (-33.4, -17.9)], 5.1, TERR),
        # The front block with the museum's name, over the steps.
        poly([(-27.0, -20.8), (-26.4, -20.7), (-27.3, -14.4), (-13.7, -11.0), (-13.6, -10.4), (-28.0, -14.0)], 5.3, TERR),
        # The slab over the strip windows.
        poly([(-20.4, -20.6), (-7.0, -17.0), (-8.6, -10.2), (-21.6, -13.4)], 6.0, TERR),
        # The tall box against the old wall, its glazed end higher.
        poly([(-12.6, -11.1), (-6.8, -9.6), (-7.8, -5.6), (-13.6, -7.1)], 8.3),
        poly([(-14.8, -11.7), (-12.6, -11.1), (-13.6, -7.1), (-15.8, -7.7)], 9.2),
        # The entrance hall between it and the houses.
        poly([(-14.6, -7.4), (-8.1, -5.6), (-9.2, -0.4), (-15.0, -2.2)], 3.9),
    ]
    # The steps from the square, and the sloping wall that closes them on the street side.
    n = 8
    top, foot = ((-33.4, -18.6), (-27.0, -20.8)), ((-39.4, -13.2), (-28.0, -14.0))
    mix = lambda a, b, t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    for i in range(n):
        a, b = i / n, (i + 1) / n
        z = round(TERR * (n - i) / (n + 1), 2)
        L0, L1, R0, R1 = mix(top[0], foot[0], a), mix(top[0], foot[0], b), mix(top[1], foot[1], a), mix(top[1], foot[1], b)
        p.append(poly([L0, R0, R1, L1], z))
        p.append(poly([L0, L1, (L1[0] - .4, L1[1] - .4), (L0[0] - .4, L0[1] - .4)], z + 0.9))
    outline = [s.ring([(-39.8, -13.6), (-33.8, -18.6), (-24.0, -30.2), (-6.7, -21.2), (-3.0, -18.0), (-4.6, -14.8),
                       (10.7, -11.2), (6.3, 12.6), (-11.2, 6.3), (-9.0, -0.3), (-15.0, -2.2), (-15.8, -7.7),
                       (-14.8, -10.8), (-28.0, -14.0), (-39.4, -13.2)])]
    # From the street corner below: the tiled gable, the glass box and the long white wall.
    mark = ['...#.......',
            '..###......',
            '.#######...',
            '#########..',
            '#.#.####.#.',
            '#.#.####.#.',
            '###########',
            '........#..',
            '#########..',
            '##########.',
            '###########']
    # From the north-west, over the terrace.
    return {'o': outline, 'p': p, 'v': 135, 'g': mark}
