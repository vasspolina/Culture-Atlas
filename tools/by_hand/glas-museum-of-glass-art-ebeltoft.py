"""Glas, Museum of Glass Art (Glasmuseet Ebeltoft), on the harbour of Ebeltoft: the former customs and county office by Hack
Kampmann and his son Christian, 1921 (lex.dk; the museum says 1922), and a long white wing by 3XN, 2006, which runs from it
towards the water and ends in a tall glazed room.

The old house is a white two-storey block along the street under a red hipped roof. The wing is a flat-roofed box standing just
clear of the ground, with a narrow tower at its seaward corner and a low slab where it passes the old house. A small
workshop with a raised light hood stands across the garden.

Seen in photographs: the seaward end, the garden side, the north side, the street corner, the whole group from the west.
Measured: the plans (OpenStreetMap), checked on Esri's aerial, which leans about 2 m to the west at roof height. Estimated: all
heights, scaled on the photographs by the mapped lengths: wing 6.8 m, tower 10.3, low slab 3.7, house eaves 7.7 and ridge 13,
workshop 3.5 and 6.3; the thickness of the tower and the depth of the glazed end.
Left out: the garden wall of white and glass panels, the glass dome in the garden, decks, stairs, dormers, chimneys, signs.

`along` runs from the water to the street (bearing 105.3), `out` runs south across the garden.
"""


def draw(h):
    s = h.site(105.3, 56.1970, 10.6734)
    b, r, part = s.box, s.ring, h.part
    W, E, N, S = -21.6, 18.6, -47.3, -40.1
    p = [part(b(27.0, 38.9, -45.6, -17.9), 0, 13.0, 5.3, 'hipped'),                 # the customs house
         # the wing: a recessed foot, the closed body, the frame of its glazed end, the glass set back in it
         part(b(W + 2.5, E - .8, N + .8, S - .8), 0, .7),
         part(b(W + 5, E, N, S), .7, 6.8),
         part(b(W, W + 5, N, S), .7, 1.2), part(b(W, W + 5, N, S), 6.0, 6.8), part(b(W, W + 5, N, N + .7), 1.2, 6.0),
         part(b(W + 1.6, W + 5, N + .7, S - .2), 1.2, 6.0),
         part(b(W, W + 2.8, S - .8, S + .4), 0, 10.3),                              # the tower
         part(b(E, 26.9, N, -44.7), 0, 3.7), part(b(26.9, 30.9, N, -45.6), 0, 3.7),  # the low slab by the old house
         # the workshop and its light hood
         part(b(-21.7, -7.7, -13.9, -4.3), 0, 3.5), part(b(-19.2, -9.0, -9.2, -7.0), 3.5, 6.3)]
    q = part(b(-19.2, -9.0, -10.0, -9.2), 3.5, 6.3, 2.8, 'skillion')
    q[5] = 15.3
    p.append(q)
    o = [r([(W, N), (30.9, N), (30.9, -45.6), (38.9, -45.6), (38.9, -17.9), (27.0, -17.9), (26.9, -44.7), (E, -44.7), (E, S), (W, S)]),
         b(-21.7, -7.7, -13.9, -4.3)]
    # Its mark: the glazed end with its tower, the hipped roof of the old house behind.
    mark = ['....#......',
            '....#......',
            '....#.####.',
            '#####.#####',
            '#...#######',
            '#...#.#.#.#',
            '#...#######',
            '#...#.#.#.#',
            '#####.#####',
            '....#......',
            '###########']
    # From the harbour, south-west of the glazed end.
    return {'o': o, 'p': p, 'v': 72, 'g': mark}
