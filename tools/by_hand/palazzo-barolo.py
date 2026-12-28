"""Palazzo Barolo (Palazzo Falletti di Barolo), Via delle Orfane 7, Turin: a town palace enlarged and refaced from 1692 by Gian Francesco
Baroncelli, reworked by Benedetto Alfieri from 1743; its south end was cut back in 1906 and 1907 to widen Via Corte d'Appello (MuseoTorino).
Seat of the Opera Barolo.

Measured, from the City of Turin's survey of building volumes (open, 1:1,000): every wall line, the small inner court, the
low link on Via Corte d'Appello (7.2 m above the palace's ground).
The same survey gives the palace's own eaves as 11.3 m, the height of the little church two doors on, which every photograph contradicts: a tall
ground floor with a mezzanine, a main floor with a mezzanine and an attic floor. The eaves were worked out from two photographs of the corner
of Via Corte d'Appello, the camera of each placed by the plan and the low link: 16.9 and 18.2 m, so 17.5 m here, good to about 1 m.
From the region's 2018 and 2024 aerials: the hipped roofs round the court, and where the court opens in them (a little west of where the survey
draws it). Estimated: the roofs' rise. How the ranges meet round the stair hall is simplified.
Left out: the let house behind it on Via Corte d'Appello 22, the nursery school and the church on the right, balconies, chimneys.

`along` runs north-north-east (bearing 27) up Via delle Orfane, `out` east-south-east to the street.
"""


def draw(h):
    s = h.site(27, 45.07464, 7.67867)
    r, b, part = s.ring, s.box, h.part
    E = 17.5
    outer = r([(-8, -1.5), (37.1, -2.3), (36.9, -28.3), (8.5, -28.4), (8.4, -32), (.2, -31.9), (.2, -13.6), (-8.2, -13.6)])
    court = b(27, 32.8, -18, -12.8)
    ps = [
        [[outer, court], 0, E, 0, '', None, 0],
        part(b(-8.1, 37, -12.8, -1.9), E, E + 2.9, 2.9, 'hipped'),          # the range on the street
        part(b(.2, 8.4, -31.9, -7), E, E + 2.4, 2.4, 'gabled'),             # the arm on the link's side
        part(b(3, 36.9, -28.3, -18), E, E + 2.9, 2.9, 'hipped'),            # the back range
        part(b(32.8, 36.9, -24, -7), E, E + 1.2, 1.2, 'gabled'),            # the strip beyond the court
        part(b(8.4, 27, -18, -12.8), E, E + 1.2, 1.2, 'gabled'),            # over the stair hall
        part(b(-8, .2, -24.7, -13.6), 0, 7.2),                              # the low link
    ]
    o = r([(-8, -1.5), (37.1, -2.3), (36.9, -28.3), (8.5, -28.4), (8.4, -32), (.2, -31.9), (.2, -24.7), (-8, -24.7)])
    mark = ['###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': [o], 'p': ps, 'v': 325, 'g': mark}
