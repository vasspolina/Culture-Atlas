"""Museum Villa Stuck, Prinzregentenstrasse 60, Munich: the house and studio Franz von Stuck designed for himself, built in
two stages between 1897 and 1915.

A white cubic villa with a Doric portico, an attic stepped back over the cornice, raised at its corners, and statues
standing on the parapet; to the east a lower link and the larger studio building with a shallow gable to the street,
whose wing runs back along the garden. An arcaded terrace stands against the villa's garden side.

Measured: the plan, eaves and ridges of every wing, from the state's building model (LoD2, basemap.de), checked against
OpenStreetMap (way 85213217), which lies about a metre to the west of it.
Estimated from the straight-on photographs of the street front, scaled on those heights: the main cornice (12.3 m), the
attic, the statues (2 m), the gable, the portico's columns and balustrade.
Seen: the street front, the villa from the street at an angle, the garden court with the studio's back. The south side
of the garden terrace is from the building model only.
The dates are from The Art Newspaper (16 October 2025).

`along` runs east-south-east with the street (bearing 106.2), `out` runs to the garden; the street front is at out = -12.
"""


def draw(h):
    s = h.site(106.2, 48.140561, 11.599344)
    part, box = h.part, s.box
    p = []

    def roof(a0, a1, o0, o1, eave, ridge, shape, across=0):
        p.append(part(box(a0, a1, o0, o1), eave, ridge, round(ridge - eave, 2), shape))
        p[-1][6] = across

    # The villa: the body to its cornice, the cornice, the attic behind it, its raised corners.
    body = [(-9.5, -12.3), (-3.8, -12.3), (-3.8, -11.7), (3.4, -11.7), (3.4, -12.3), (8.6, -12.3), (8.6, 9.4), (-9.5, 9.4), (-9.5, 3.9), (-8.4, 3.9), (-8.4, -5.5), (-9.5, -5.5)]
    p.append(part(s.ring(body), 0, 11.8))
    p.append(part(box(-9.9, 9, -12.8, 9.8), 11.8, 12.4))
    p.append(part(box(-8.4, 8, -11, 8.8), 12.4, 15))
    for a0, a1 in ((-9.2, -3.8), (3, 8.4)):
        p.append(part(box(a0, a1, -12, -5.5), 12.4, 15.4))
    p.append(part(box(-9.2, -3.8, 3.9, 9.3), 12.4, 15.4))
    p.append(part(box(3, 8.4, 3.9, 9.3), 12.4, 15.4))
    roof(-8, 7.6, -10.4, 8.4, 15, 17.5, 'hipped')
    # The four statues on their blocks.
    for a in (-8.6, -4.4, 3.6, 7.8):
        p.append(part(box(a - .45, a + .45, -11.9, -11), 15.4, 15.9))
        p.append(part(s.circle(a, -11.45, .32, 8), 15.9, 17.9))

    # The portico: four Doric columns, the wall behind them open, a slab and its balustrade.
    for a in (-4, -1.5, 1.4, 3.9):
        p.append(part(s.circle(a, -17.2, .55, 12), 0, 5.4))
    for a in (-4, 3.9):
        p.append(part(s.circle(a, -14.2, .5, 12), 0, 5.4))
    p.append(part(box(-4.6, 4.5, -17.9, -11.7), 5.4, 6.3))
    p.append(part(box(-4.6, 4.5, -17.9, -17.6), 6.3, 7.2))
    for a in (-4.6, 4.2):
        p.append(part(box(a, a + .3, -17.6, -12.3), 6.3, 7.2))

    # The garden side: a bay, and the terrace on its arcade.
    p.append(part(box(-5, 4.1, 9.4, 11.8), 0, 12.2))
    p.append(part(box(.7, 9.4, 14, 16.2), 5.6, 6.5))
    p.append(part(box(.7, 9.4, 9.4, 14), 5.6, 6.5))
    for a in (1.1, 3.7, 6.3, 9):
        p.append(part(s.circle(a, 15.8, .3, 8), 0, 5.6))
    p.append(part(box(.7, 9.4, 9.4, 12.4), 0, 5.6))

    # The link.
    p.append(part(box(8.6, 16.7, -11.6, -4), 0, 11.1))
    roof(8.6, 16.7, -11.8, -3.8, 11.1, 12.6, 'gabled')
    p[-1][5] = 196.2

    # The studio building with its gable to the street, and the wing behind.
    p.append(part(box(16.9, 34.7, -11.8, 4.8), 0, 14))
    p.append(part(box(16.5, 35.1, -12.2, 5.2), 14, 14.5))
    roof(16.5, 35.1, -12.2, 5.2, 14.5, 17.3, 'hipped')
    p.append(part(box(21.7, 30.5, -12.4, -11.4), 0, 14.5))
    roof(21.4, 30.8, -12.6, -7, 14.5, 16.2, 'gabled', 1)
    p.append(part(box(17.8, 27.9, 5, 10), 0, 6.8))
    p.append(part(box(27.8, 34.1, 4.8, 24.2), 0, 10.7))
    p.append(part(box(26, 28, 15.4, 23.7), 0, 10.3))
    roof(27.4, 34.4, 4.8, 24.4, 10.7, 12.1, 'hipped')

    outline = s.ring([(-9.5, -12.3), (-4.5, -12.3), (-4.5, -17.9), (4.4, -17.9), (4.4, -12.3), (8.6, -12.3), (8.6, -11.6), (16.9, -11.6),
                      (16.9, -12.2), (34.7, -12.2), (34.1, 24.2), (28, 24.2), (28, 23.7), (26, 23.7), (26, 15.4), (27.8, 15.4), (27.8, 10),
                      (17.8, 10), (17.8, 4.8), (16.9, 4.8), (16.9, -4), (8.6, -4), (8.6, 9.4), (9.4, 9.4), (9.4, 16.2), (.7, 16.2),
                      (.7, 11.8), (-5, 11.8), (-5, 9.4), (-9.5, 9.4)])
    # The villa: four statues on the parapet, the frieze, the portico.
    mark = ['.#..#.#..#.',
            '.#..#.#..#.',
            '.#########.',
            '.#..#.#..#.',
            '###########',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#####.#.',
            '.###.#.###.',
            '.#.#.#.#.#.',
            '.###.#.###.']
    return {'o': [outline], 'p': p, 'v': 196.2, 'g': mark}
