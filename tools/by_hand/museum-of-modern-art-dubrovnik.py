"""The Museum of Modern Art, Dubrovnik: the palace built for the shipowner Božo Banac to the design of Lavoslav Horvat and
Harold Bilinić, finished in 1939.

A blind stone wall stands on the street. Behind it are a sunken court on the west and a wide tiled terrace on the east,
an arcade of twelve arches runs across the back of both, and the two-storey villa with its low hipped roof stands above.

Measured: the outline from OpenStreetMap; the court, terrace, arcade, side wing and roofs from the Croatian state
orthophoto of 2021-22, set against that outline. Seen in photographs: the whole front from the sea in 1939, and the
court, stairs, arcade, terraces and street wall today (Flickr).
Estimated: every height, scaled from the 1939 photograph against the mapped length of the arcade. The hill rises behind,
so the back of the real villa meets the ground much higher than it does here. The back slope is known from above only.

`along` runs with the street from west to east; `out` runs south, towards the sea. The origin is the pin.
"""


def draw(h):
    s = h.site(106, 42.6417857, 18.1178401)
    part = h.part
    F, P, L = 7.5, 8.5, 12.4     # terrace floor, its parapet, the top of the arcade

    def wall(a):
        return 10.75 - 0.172 * a    # the street line, slightly skewed to the villa

    def slab(a0, a1, o0, back=0.0):
        return s.ring([(a0, o0), (a1, o0), (a1, wall(a1) - back), (a0, wall(a0) - back)])

    p = [
        # The villa and its low roof.
        part(s.box(-17.4, 21.0, -20.6, -6.6), 0, 22.6, 2.2, 'hipped'),
        # The range at its west end, a terrace with a pergola on top.
        part(s.box(-33.0, -17.4, -13.5, -6.6), 0, L),
        # The rooms round the court and the big terrace, all at one level.
        part(slab(-29.6, -24.6, -2.6), 0, F),
        part(slab(-10.6, 14.4, -2.6), 0, F),
        part(s.ring([(-24.6, wall(-24.6) - 1.6), (-10.6, wall(-10.6) - 1.6), (-10.6, wall(-10.6)), (-24.6, wall(-24.6))]), 0, P),
        # The parapets: along the street, and round the court.
        part(s.ring([(-29.6, wall(-29.6) - 0.6), (27.2, wall(27.2) - 0.6), (27.2, wall(27.2)), (-29.6, wall(-29.6))]), 0, P),
        part(slab(-25.2, -24.6, -2.6, 0.6), F, P),
        part(slab(-10.6, -10.0, -2.6, 0.6), F, P),
        # The wing that closes the terrace on the east, and the lower garden terrace beyond it.
        part(slab(14.4, 21.0, -6.6), 0, L),
        part(slab(21.0, 27.2, -5.0, 0.6), 0, F),
        part(s.box(21.0, 25.6, -20.0, -5.0), 0, L - 1),
        # The arcade: its floor, its back wall, and what the arches carry.
        part(s.box(-33.0, 14.4, -6.6, -2.6), 0, F),
        part(s.box(-33.0, 14.4, -7.2, -6.5), F, L),
        part(s.box(-33.0, 14.4, -6.6, -2.6), 10.9, L),
        part(s.box(-33.0, -28.6, -6.6, -2.6), F, 10.9),
    ]
    # The columns between the arches.
    for i in range(12):
        a = -25.1 + i * 3.5
        p.append(part(s.box(a - 0.3, a + 0.3, -3.3, -2.7), F, 10.9))
    # The stair climbing the court's back wall to the arcade.
    for i in range(6):
        p.append(part(s.box(-22.6 + 1.9 * i, -20.7 + 1.9 * i, -2.6, -0.9), 0, 1.25 * (i + 1)))
    # The pergola's posts on the west terrace.
    for a in (-31.5, -27.0, -22.5):
        p.append(part(s.box(a - 0.25, a + 0.25, -7.6, -7.1), L, L + 1.6))
    # The chimneys at the ends of the ridge.
    for a in (-11.5, 15.0):
        p.append(part(s.box(a - 0.4, a + 0.4, -14.0, -13.2), 21.5, 23.6))
    outline = s.ring([(-33.2, -13.5), (-17.4, -13.5), (-17.4, -20.8), (27.4, -20.8), (27.2, 6.1), (-29.6, wall(-29.6)), (-29.6, 0), (-33.2, 0)])
    # Its mark: the villa over the arcade over the blind wall.
    mark = ['..#######..',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#...#.#.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '###########']
    # From the sea, looking north.
    return {'o': [outline], 'p': p, 'v': 10, 'g': mark}
