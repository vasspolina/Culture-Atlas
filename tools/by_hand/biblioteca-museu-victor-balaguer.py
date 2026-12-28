"""Biblioteca Museu Victor Balaguer, Vilanova i la Geltru: built 1882 to 1884 to the design of the master builder
Jeroni Granell and enlarged soon after (arquitecturacatalana.cat).

A long low range under tiled barrel vaults, a porch of two columns between piers under a curved pediment in the middle
of it, and behind the porch a drum with columns and a small dome on a sloping eight-sided base. Towards the back street
stand two more vaulted galleries with raised skylights, a hipped entrance block between them and a lower vaulted room.
Measured: the plan (Spanish cadastre) and the roof levels (state lidar: eaves near 9.8 m, vaults 11.4 m, dome at least
22.4 m), checked against Granell's own long section, which has a scale. Estimated from photographs: the porch, the
skylights and the steps of the dome's base.

`along` runs south-south-east with the main front and `out` towards the back street, in metres from the pin.
"""


def draw(h):
    s = h.site(159, 41.22139, 1.729359)
    part = h.part
    EAVE, VAULT = 9.8, 11.7

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', across=0):
        q = part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[6] = across
        return q

    p = [
        # The front range: museum room to the north, library to the south.
        box(-21.2, -0.4, -4.1, 7.0, 0, VAULT, VAULT - EAVE, 'round'),
        box(9.8, 30.3, -4.1, 7.0, 0, VAULT, VAULT - EAVE, 'round'),
        box(-17.0, -2.8, 0.2, 4.4, VAULT - 0.6, 12.5, 0.5, 'round'),
        # The galleries at the back, with their skylights.
        box(-10.0, -1.5, 7.0, 22.0, 0, 11.2, 1.8, 'round'),
        box(-7.9, -3.7, 8.4, 20.6, 10.4, 12.0, 0.5, 'round'),
        box(11.1, 20.0, 7.0, 21.0, 0, 11.2, 1.8, 'round'),
        box(13.2, 17.7, 8.0, 20.0, 10.4, 12.0, 0.5, 'round'),
        # The hipped block with the door to the back street, and the low link behind the dome.
        box(-1.5, 11.1, 9.9, 19.6, 0, 11.2, 2.0, 'hipped'),
        box(-1.5, 11.1, 6.8, 9.9, 0, 9.4),
        # The lower room at the northern corner, its vault turned the other way.
        box(-21.2, -10.0, 10.3, 21.8, 0, 10.3, 2.0, 'round', 1),
    ]
    # The dome's square, then the eight-sided base sloping in to the drum.
    p.append(box(-0.4, 9.8, -4.1, 6.8, 0, 11.6))
    ca, co = 4.65, 1.55
    oct0 = [(-0.4, -1.0), (2.1, -3.4), (7.2, -3.4), (9.7, -1.0), (9.8, 4.1), (7.2, 6.6), (2.1, 6.6), (-0.4, 4.1)]
    p.append(part(s.ring(oct0), 11.6, 13.3))
    for i in range(5):
        f = 1 - 0.28 * (i + 1) / 5
        p.append(part(s.ring([(ca + (a - ca) * f, co + (o - co) * f) for a, o in oct0]), 13.3 + .44 * i, round(13.3 + .44 * (i + 1), 2)))
    p += [
        part(s.circle(ca, co, 3.3), 15.5, 16.3),
        part(s.circle(ca, co, 2.6), 16.3, 19.3),
        part(s.circle(ca, co, 3.4), 19.3, 20.4),
        part(s.circle(ca, co, 2.7), 20.4, 23.1, 2.4, 'dome'),
    ]
    from math import cos, pi, sin
    for i in range(8):
        t = pi / 8 + i * pi / 4
        p.append(part(s.circle(ca + 2.85 * cos(t), co + 2.85 * sin(t), 0.3, 8), 16.3, 19.3))
    # The porch: floor and steps, two piers, two columns, and the curved pediment across the front.
    P0, P1, F = -0.8, 10.2, -10.0
    p.append(box(P0, P1, F, -4.1, 0, 1.2))
    for i in range(4):
        p.append(box(1.4, 8.0, F - .35 * (i + 1), F - .35 * i, 0, round(1.2 - .24 * (i + 1), 2)))
    for a in (P0, P1 - 1.4):
        p.append(box(a, a + 1.4, F, F + 1.4, 1.2, 7.8))
    for a in (3.1, 6.3):
        p.append(part(s.circle(a, F + .75, 0.55, 14), 1.2, 7.8))
    p.append(box(P0, P1, F, -4.1, 7.8, 12.2, 12.2 - EAVE, 'round', 1))
    outline = [s.ring([(-21.2, -4.1), (P0, -4.1), (P0, F), (P1, F), (P1, -4.1), (30.3, -4.1), (30.3, 7.0), (20.0, 7.0),
                       (20.0, 21.0), (11.1, 21.0), (11.1, 19.6), (-1.5, 19.6), (-1.5, 22.0), (-10.0, 22.0),
                       (-10.0, 21.8), (-21.2, 21.8), (-21.2, 10.3), (-10.0, 10.3), (-10.0, 7.0), (-21.2, 7.0)])]
    # The front: the dome over the curved pediment, and the long wings.
    mark = ['....###....',
            '...#####...',
            '...#.#.#...',
            '...#.#.#...',
            '..#######..',
            '....###....',
            '##.#####.##',
            '###########',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '###########']
    # From the avenue, a little from the north.
    return {'o': outline, 'p': p, 'v': 225, 'g': mark}
