"""Maison des Lumieres Denis Diderot, Langres, 1 place Pierre-Burelle: the Hotel du Breuil de Saint-Germain, a town
house of the end of the 16th century, extended in the 18th.

A tall pavilion under a steep slate roof faces the garden court to the east; a lower wing of
one storey under its own hipped roof stands at right angles on the south side, and a flat-roofed glazed addition ends it.

Sources: the museum's photographs of the court (musees-langres.fr); OpenStreetMap's named outline from the cadastre;
IGN's aerial photograph and LiDAR HD heights. Measured, to about half a metre: the outline and every roof (pavilion
10.3 m at the eaves, 18.6 m at the ridge; wing 9 m and 13 m; addition 6 m). Estimated: the double flight of steps at
the door. The house touching it on the street side is not named as the museum's and is not drawn.

Frame: h.site(86, 47.866210, 5.331690): `along` is east, `out` is south, in metres.
"""


def draw(h):
    s = h.site(86, 47.866210, 5.331690)
    P = h.part
    lean = P(s.ring([(-14.0, 4.4), (0.7, 4.4), (0.0, 8.9), (-6.3, 7.5), (-6.3, 4.5)]), 0, 9.6, 1.6, 'skillion')
    lean[5] = 176
    stair = [P(s.box(0.8, 2.6, -5.5, -3.3), 0, 1.7)]
    for i, z in enumerate((1.3, 0.9, 0.5)):
        stair += [P(s.box(0.8, 2.4, -6.3 - i * .8, -5.5 - i * .8), 0, z), P(s.box(0.8, 2.4, -3.3 + i * .8, -2.5 + i * .8), 0, z)]
    p = [
        # the pavilion and the dormer over the door
        P(s.box(-10.7, 0.8, -12.0, 3.4), 0, 18.6, 8.3, 'hipped'),
        P(s.box(-2.6, 0.6, -5.4, -3.4), 10.3, 13.6, 1.0, 'gabled'),
        # its lower range to the south and west, and the lean-to behind
        P(s.box(-14.2, 0.7, -3.4, 4.4), 0, 14.4, 4.2, 'gabled'),
        P(s.box(-12.5, -10.7, -7.2, -3.4), 0, 8.2),
        lean,
        # the wing on the court and the addition
        P(s.box(0.8, 14.2, 3.2, 11.1), 0, 13.0, 4.0, 'hipped'),
        P(s.ring([(14.2, 3.3), (22.6, 3.3), (20.5, 12.3), (14.2, 11.6)]), 0, 6.1),
    ] + stair
    o = [(-10.7, -12.0), (0.8, -12.0), (0.8, 3.2), (22.6, 3.3), (20.5, 12.3), (14.2, 11.6), (0.0, 11.0), (0.0, 8.9), (-6.3, 7.5),
         (-6.3, 4.5), (-14.2, 4.4), (-14.2, -3.4), (-12.5, -3.4), (-12.5, -7.2), (-10.7, -7.2)]
    return {
        'o': [s.ring(o)],
        'p': p,
        'v': 238,
        'g': [
            '...........',
            '.....####..',
            '....######.',
            '...########',
            '.#.########',
            '###.#.##.#.',
            '###.#######',
            '###.#.##.#.',
            '###.#######',
            '#.#.###.###',
        ],
    }
