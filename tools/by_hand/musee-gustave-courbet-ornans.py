"""Musee Gustave Courbet, 1 place Robert Fernier, Ornans: three old houses in a row between the street and the Loue, joined into one
museum by 2/3/4 architecture in 2011.

From the bridge: the Hotel Hebert, a stone house with a hipped roof; a flat-roofed link with a glass front to the street and a dark
metal box hung in it; the tall middle house with its ridge along the river; and the lower south-east house, whose long roof comes
down almost to the water. A glass gallery fills the gap on the river between the last two.

Sources: photographs of the river front, the street entrance and the north-west side (divisare.com, Panoramax street views);
OpenStreetMap for the outlines; IGN's aerial photographs and LiDAR HD. Measured, to about half a metre: outlines, eaves and ridges, all
above the street, which lies some 3 m above the river (the walls below that level are left out). Estimated: the glass gallery (depth
and 5.5 m height), the underside of the metal box. Dormers are left out.

Frame: h.site(131, 47.10492, 6.14784): `along` runs south-east, downstream, with the row; `out` runs from the river to the street, in metres.
"""


def draw(h):
    s = h.site(131, 47.10492, 6.14784)
    b, P = s.box, h.part

    def lean(ring, base, low, high, falls):
        return [[ring], base, high, round(high - low, 1), 'skillion', falls, 0]

    river, street, down = 41, 221, 131
    p = [
        # Hotel Hebert
        P(b(-28.6, -17.8, -16.3, 1.3), 0, 15.2, 4.7, 'hipped'),
        # link: river strip, flat roof, glass front, metal box
        lean(b(-17.8, -7.3, -16.2, -13.0), 0, 10.2, 13.0, river),
        P(b(-17.8, -7.3, -13.0, -5.3), 0, 13.0),
        P(b(-17.8, -7.3, -5.3, 0.9), 0, 10.1),
        P(b(-16.0, -10.3, -5.3, 1.3), 4.5, 11.4),
        # middle house: the river front steps back at along 0.4
        lean(b(-7.3, 0.4, -14.3, -6.5), 0, 10.2, 18.0, river),
        lean(b(0.4, 7.4, -12.2, -6.5), 0, 11.0, 18.0, river),
        lean(b(-7.3, 7.4, -6.5, 1.3), 0, 11.6, 18.0, street),
        lean(b(7.4, 13.1, -12.0, -5.5), 0, 10.0, 17.4, river),
        lean(b(7.4, 13.1, -5.5, 1.0), 0, 11.2, 17.4, street),
        # glass gallery over the water
        P(b(0.4, 13.1, -15.4, -12.0), 0, 5.5),
        # south-east house, hipped at its far end, and its lean-to along the river
        lean(b(13.1, 20.0, -16.0, -6.5), 0, 6.3, 15.0, river),
        lean(b(13.1, 20.0, -6.5, -0.9), 0, 8.5, 15.0, street),
        lean(b(20.0, 22.6, -11.0, -0.9), 0, 10.5, 13.6, down),
        lean(b(20.0, 29.2, -16.0, -11.0), 0, 6.3, 8.4, river),
    ]
    return {
        'o': [s.ring([(-28.6, -16.3), (0.4, -15.6), (29.2, -16.0), (29.2, -11.0), (22.6, -11.0), (22.6, -0.9), (13.1, -0.9), (13.1, 1.0),
                      (7.4, 1.3), (-28.6, 1.3)])],
        'p': p,
        'v': 215,
        'g': [
            '....##.....',
            '...####..#.',
            '#.######.##',
            '###########',
            '###########',
            '###.###.#.#',
            '###########',
            '#.#.#######',
            '#.#.#######',
        ],
    }
