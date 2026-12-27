"""Centre culturel et artistique pour les pays d'Afrique centrale (the Grand Tambour), Kinshasa: a long colonnaded front bar
with a round drum of a theatre standing half inside it.

Built by a Chinese contractor from 2019, inaugurated in December 2024 (actualite.cd, acp.cd); a 2,000-seat and an 800-seat hall.
Measured: the bar, 151.6 by 31.3 m, from OpenStreetMap's outline (way 1185154453), which the Esri satellite view confirms; the
drum, 96 m across, and the roofs inside its rim, from the satellite view, moved 4 m east for the picture's lean (OpenStreetMap
draws the south side of the drum about 10 m short). Estimated: every height. The bar's 20 m is scaled from people at the head of
the steps in a press photograph of the opening, and agrees with its shadow beside those of the three-storey blocks next door;
the drum's 26 m from a person at its foot in a construction photograph. The size of the steps is a guess from the same views.
The courtyard blocks to the west, joined by a footbridge, are the Institut National des Arts, a school of its own, and are left out.
`along` runs up the front from its west corner, east-north-east; `out` runs back from the boulevard.
"""


def draw(h):
    s = h.site(73.3, -4.3354, 15.303507)
    p = []

    def add(ring, base, top):
        p.append(h.part(ring, base, top))

    L, D = 151.6, 31.3
    # The bar: a plinth, a recessed glazed floor behind the pillars, the overhanging canopy, two tall floors above.
    add(s.box(0, L, 0, D), 0, 4.0)
    add(s.box(0, 112, 3.5, D), 4.0, 19.2)
    add(s.box(0, 112, 0.8, 3.5), 9.6, 20.0)
    add(s.box(22, L - 22, -3.0, 0.8), 9.2, 10.0)
    # Its east end is a frame of open beams round a planted court.
    add(s.box(112, L, 0.8, 6.5), 4.0, 20.0)
    add(s.box(112, L, 23.5, D), 4.0, 20.0)
    add(s.box(L - 6.5, L, 6.5, 23.5), 4.0, 20.0)
    # The pillars, two by two along the front.
    n = 22
    for i in range(n):
        a = 1.2 + (L - 2.4) * i / (n - 1)
        add(s.box(a - 0.9, a + 0.9, 0, 0.8), 4.0, 20.0)
    # The steps up from the plaza, across the middle.
    for i in range(4):
        add(s.box(30, L - 30, -3.0 * (i + 1), -3.0 * i), 0, 4.0 - i)
    # Plant on the roof of the west end.
    add(s.box(6, 30, 9, 24), 19.2, 21.0)
    # The drum: its rim, the roof set down inside it, and the two blocks over the stage and the hall.
    ca, co, r = 76.0, 64.1, 48.0
    for a0 in (0, 120, 240):
        add(s.arc(ca, co, r - 2.0, r, a0, a0 + 120, 16), 0, 26.0)
    add(s.circle(ca, co, r - 2.0, 48), 0, 21.0)
    add(s.box(60, 95, 38, 71), 21.0, 24.0)
    add(s.box(60, 95, 74, 102), 21.0, 24.0)
    # The ground it covers.
    o = [(0, 0), (L, 0), (L, D)]
    import math
    t0 = math.asin((D - co) / r)
    o += [(ca + r * math.cos(t0 + (math.pi - 2 * t0) * i / 36), co + r * math.sin(t0 + (math.pi - 2 * t0) * i / 36)) for i in range(37)]
    o += [(0, D)]
    # Its mark: the drum above the pillared front and its steps.
    mark = ['...#####...',
            '..#######..',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '..#######..',
            '.#########.']
    # From the Boulevard Triomphal.
    return {'o': [s.ring(o)], 'p': p, 'v': 163, 'g': mark}
