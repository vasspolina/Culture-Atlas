"""Landskrona konsthall, in the Slottsparken before the citadel (Fritz Jaenecke and Sten Samuelson, 1963): one low storey of glass between a concrete
deck raised off the grass and a wide flat concrete roof, round a planted court (the Japanese garden).

Plan: the hall's own dimensioned floor plan (seven bays by four of 6.1 m, the court three bays by one, 18.3 by 6 m), laid on OpenStreetMap's outline
(way 626016156), which is the roof's edge: 46.6 by 28.2 m, so roof and deck stand 1.95 m out from the glass all round. The aerial under the trees
shows the court where the plan puts it once its entrance front is turned to the north-west.
Heights: no open survey reaches Landskrona. They are scaled from square-on photographs by the 6.1 m bay: deck .9 m above the grass, glass and beam
3.6 m above the deck, roof edge 5.0 m. They should be right to about .3 m.
Estimated: how far the low terrace at the cafe corner reaches (its strip beyond the end wall is visible on the aerial, the rest is under trees), the
size of the plant room on the roof, and the plinth under the deck, which in fact stands on rows of short piers.

`along` runs north-east with the long fronts (bearing 40.7), `out` to the south-east, from the centre; the entrance front is at out = -14.1.
"""


def draw(h):
    s = h.site(40.7, 55.871178, 12.824407)
    P, box = h.part, s.box

    def ring(a, o, gap, base, top):               # a slab or wall with the court left open
        q = P(box(-a, a, -o, o), base, top)
        q[0].append(box(-15.25 + gap, 3.05 - gap, gap, 6.1 - gap))
        return q

    p = [
        ring(19.8, 10.6, 0, 0, .6),                    # under the deck
        ring(23.3, 14.1, 0, .6, .9),                   # the deck
        ring(21.35, 12.2, 0, .9, 4.5),                 # the glass walls
        ring(23.3, 14.1, .6, 4.5, 5.0),                # the roof
        P(box(7.2, 13.2, -2.4, 1.2), 5.0, 6.8),        # plant room
        P(box(9.6, 27.3, -18.6, -14.1), .15, .5),      # the low terrace round the cafe corner
        P(box(23.3, 27.3, -14.1, -4), .15, .5),
        P(box(3.6, 8.6, -15.0, -14.1), 0, .6),         # steps to the door
        P(box(3.6, 8.6, -15.9, -15.0), 0, .3),
    ]
    o = s.ring([(-23.3, -14.1), (3.6, -14.1), (3.6, -15.9), (8.6, -15.9), (8.6, -14.1), (9.6, -14.1), (9.6, -18.6), (27.3, -18.6), (27.3, -4),
                (23.3, -4), (23.3, 14.1), (-23.3, 14.1)])
    g = ['...........',
         '.....##....',
         '###########',
         '###########',
         '.#.#.#.#.#.',
         '.#.#.#.#.#.',
         '.#.#.#.#.#.',
         '###########',
         '..#..#..#..']
    return {'o': [o], 'p': p, 'v': 165, 'g': g}
