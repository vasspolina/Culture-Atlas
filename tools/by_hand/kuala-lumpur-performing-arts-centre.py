"""Kuala Lumpur Performing Arts Centre (klpac), Sentul (opened 2005; architect Baldip Singh, with YTL).

An old railway shed of brick, whose two end walls rise in a low curve, with a taller steel and glass building set
through its middle and out to the east. The black upper walls of the theatre stand above the curve; the glazed foyer on
the east side has a flat canopy on thin posts and a band of louvres on the roof.

Measured: the plan, from OpenStreetMap (way 627982952); the upper roofs from Esri's aerial view, moved about 4 m west to
allow for its lean, and checked against the photograph of the south front.
Estimated: heights, scaled from that front, 37.6 m wide: side walls 5.8 m, top of the curve 13 m, foyer 17.5 m, theatre 20 m.
Seen: the south front straight on, the south-east corner twice, the east side, the north end from the lake, an aerial view.
The freestanding brick wall by the east car park is left out, as its place could not be fixed. The west side is seen
only from above. Architect and dates: Archnet and Wikipedia.

`along` runs east with the old front, `out` runs south; the old front faces south.
"""


def draw(h):
    s = h.site(94.96, 3.185139, 101.6863584)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, to=None, across=0):
        p.append([[ring], base, top, rise, shape, to, across])

    W, E, N, S = -24.8, 12.6, -35.9, 27.2
    # The old shed: walls, what is left of its curved roof at both ends and along the west, the brick end walls.
    p.append(part(box(W, E, N, S), 0, 5.8))
    roof(box(W, E, N + .6, -23), 5.8, 12.2, 6.4, 'round', None, 1)
    roof(box(W, E, 17, S - .6), 5.8, 12.2, 6.4, 'round', None, 1)
    roof(box(W, -15, -23, 17), 5.8, 10.2, 4.4, 'skillion', 275)

    def curve(o0, o1):
        """An end wall: strips under a shallow arc from 7 m at the corners to 13 m in the middle."""
        m, r, n = (W + E) / 2, (E - W) / 2, 15
        for i in range(n):
            a0, a1 = W + 2 * r * i / n, W + 2 * r * (i + 1) / n
            t = ((a0 + a1) / 2 - m) / r
            p.append(part(box(a0, a1, o0, o1), 0, round(6.8 + 6.2 * (1 - t * t), 1)))
    curve(S - .6, S)
    curve(N, N + .6)
    # The theatre and the glazed foyer.
    p.append(part(box(-20, 14, 4, 17), 5.8, 20))
    p.append(part(box(-15, E, -23, 17), 5.8, 17.5))
    p.append(part(box(E, 24.8, -22.2, 19), 0, 16.6))
    p.append(part(box(E - 1, 26.5, -23, 17), 16.6, 17.5))
    p.append(part(box(E, 18, 17, 21), 6, 6.6))
    # The canopy on its posts, and the louvres along the roof's edge.
    p.append(part(box(24.8, 31, -23, 19), 15, 15.5))
    for i in range(6):
        o = -22 + 8 * i
        p.append(part(box(30.2, 30.5, o - .15, o + .15), 0, 15))
    p.append(part(box(25.2, 26.2, -21, 5), 17.5, 19))

    outline = [s.ring([(W, N), (E, N), (E, -22.2), (24.8, -22.2), (24.8, 19), (E, 19), (E, S), (W, S)])]
    # The old front: the curved brick wall with its round windows and arched doors, the theatre above.
    mark = ['..#######..',
            '..#########',
            '...#####...',
            '.#########.',
            '#.##.#.##.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': outline, 'p': p, 'v': 335, 'g': mark}
