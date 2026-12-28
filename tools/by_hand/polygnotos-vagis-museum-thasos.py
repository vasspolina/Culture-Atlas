"""Polygnotos Vagis Museum, Potamia, Thasos: the old village school, a plain two-storey stone house under a low roof of stone slabs, with a
small wooden porch at the upper door on the uphill side, by the church.

Plan: OpenStreetMap's outline (way 158008829), 13.4 by 10 m; the cadastre's aerial is too coarse here to check it closely.
Heights: eaves 7.6 m above the paved yard on the east, solved from three photographs of that front together, scaled by the outline (its doors
then come out 2.3 m high), good to about 0.3 m.
Estimated: the ridge (9.6), the upper ground at the porch (3.0), the porch's size and its roof (5.7 to 6.6), all judged from photographs.
Heights are from the yard; the ground rises to the north and west. Left out: gutters, railings, the sculptures in the yard.

`along` runs east, `out` south; 0, 0 is 40.71492, 24.72965.
"""


def draw(h):
    s = h.site(90, 40.71492, 24.72965)
    P = h.part
    o = [(-6.5, 2.7), (-6.7, -10.8), (-16.3, -11.0), (-16.7, 2.2)]
    eaves = [(-6.1, 3.1), (-6.3, -11.2), (-16.7, -11.4), (-17.1, 2.6)]
    p = [P(s.ring(o), 0, 7.4), P(s.ring(eaves), 7.4, 9.6, 2.0, 'hipped')]
    # the porch at the upper door
    a0, a1, b0, b1 = -11.2, -7.0, -12.8, -10.9
    p.append(P(s.box(a0, a1, b0, b1), 0, 3.0))
    for a in (a0 + .1, (a0 + a1) / 2, a1 - .1):
        p.append(P(s.box(a - .1, a + .1, b0, b0 + .2), 3.0, 5.7))
    q = P(s.box(a0 - .2, a1 + .2, b0 - .3, b1), 5.6, 6.6, .85, 'skillion')
    q[5] = 0
    p.append(q)
    return {'o': [s.ring(o), s.box(a0, a1, b0, b1)], 'p': p, 'v': 290,
            'g': ['...#####...',
                  '.#########.',
                  '###########',
                  '#..#...#..#',
                  '#..#...#..#',
                  '###########',
                  '###########',
                  '#..#...#..#',
                  '#..#...#..#']}
