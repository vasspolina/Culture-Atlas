"""Kunst Museum Panbo, Aabenraa: a long white timber house under one low tiled roof, with a gabled porch on the yard side.

Built by the timber-house firm Christian Panbo A/S on its own land and opened in April 2018 (christianpanbo.dk). Measured: the
plan, OpenStreetMap's outline, 26.9 x 9.7 m. Read off the firm's and the museum's photographs, taking the doors as 2.1 m: eaves
2.7 m, ridge 5.4 m, overhangs of about 0.7 m at the sides and 1 m at the gables. Estimated: where the porch stands (about 15 m from
the southern gable) and the depth of the covered corner at the northern end.
`along` runs north-north-east (bearing 29.5), `out` away from the yard, east-south-east.
"""


def draw(h):
    B = 29.5
    s = h.site(B, 55.06553, 9.36924)
    p = [h.part(s.ring([(-12.1, -5.1), (12.2, -5.1), (12.2, -.8), (14.8, -.8), (14.8, 4.6), (-12.1, 4.6)]), 0, 2.7),
         h.part(s.box(14.4, 14.7, -5, -4.7), 0, 2.7),
         h.part(s.box(-13.1, 15.8, -5.8, 5.3), 2.6, 5.5, 2.7, 'gabled')]
    c, n = 2.6, -7.9
    for a in (c - 1.2, c + 1.2):
        p.append(h.part(s.box(a - .1, a + .1, n + .4, n + .6), 0, 2.6))
    for a0, a1, down in ((c - 1.9, c, B + 180), (c, c + 1.9, B)):
        q = h.part(s.box(a0, a1, n, -3.6), 2.5, 3.6, .9, 'skillion')
        q[5] = down
        p.append(q)
    o = [(-12.1, -5.1), (14.8, -5.1), (14.8, 4.6), (-12.1, 4.6)]
    mark = ['.#########.',
            '###########',
            '###.#######',
            '##...######',
            '#.###.#####',
            '..........#',
            '#.#.#.#.#.#',
            '#.#.#.###.#',
            '#.#.#.###.#']
    mark[5] = '#.#.#.#####'
    # From the yard, over the porch to the southern end.
    return {'o': [s.ring(o)], 'p': p, 'v': 150, 'g': mark}
