"""National Museum of Natural History, 1 Tsar Osvoboditel Boulevard, Sofia (built for the museum; in use from 1936).

A plain four-storey block with a deep cornice on the boulevard, and behind it, in the former palace garden, long lower
ranges with cross wings between small courts.

Measured: the outline and two of the courts (OpenStreetMap, relation 2109132); the cross wings, a third court and the ridges
(Esri World Imagery, whose lines agree with the map to about 2 m).
The front block's height, 18 m to the cornice, is scaled from one photograph of the front (visitbulgaria.com) with its 28 m
width as the measure, give or take 1.5 m; its roof rises about 4 m more. The ranges behind were seen from the air only:
their plan and roofs are right, their heights are guesses.

`along` runs east-south-east down the boulevard and `out` south-south-west, to the street, from the pin.
"""


def draw(h):
    s = h.site(118.2)
    part = h.part

    def b(a0, a1, d0, d1):  # d: metres back from the pin's line, away from the street
        return s.box(a0, a1, -d1, -d0)

    p = []
    # The front block: rusticated ground floor, three floors, the cornice, the hipped roof.
    p.append(part(b(-14.5, 13.7, -8.9, 8.6), 0, 4.7))
    p.append(part(b(-14.2, 13.4, -8.6, 8.4), 4.7, 14.1))
    p.append(part(b(-14.4, 13.6, -8.8, 8.5), 14.1, 14.5))
    p.append(part(b(-14.2, 13.4, -8.6, 8.4), 14.5, 17.4))
    p.append(part(b(-15.4, 14.6, -9.8, 9.4), 17.4, 18))
    p.append(part(b(-15.4, 14.6, -9.8, 9.4), 18, 22, 4, 'hipped'))
    # The long range on the church side, and the lower one on the garden side.
    p.append(part(b(5.4, 13.6, 8.6, 72), 0, 13, 2.2, 'gabled'))
    p.append(part(b(-14.5, -9, 8.6, 71), 0, 9.5, 1, 'gabled'))
    # The cross wings between the courts.
    p.append(part(b(-9, 5.4, 8.6, 11.4), 0, 9.5))
    p.append(part(b(-9, -4.2, 11.4, 23), 0, 9.5))
    p.append(part(b(-9, 5.4, 20, 35.5), 0, 14, 3.2, 'hipped'))
    p.append(part(b(-9, -4.4, 35.5, 43.5), 0, 10.8))
    p.append(part(b(-9, 5.4, 43.5, 55), 0, 14, 3.2, 'hipped'))
    p.append(part(b(-9, -4.3, 55, 71), 0, 10.8))
    p.append(part(b(.3, 5.4, 55, 72), 0, 10.8))
    # The pavilion at the far end.
    p.append(part(b(.2, 13.4, 72, 93.3), 0, 14.4, 3.6, 'hipped'))

    def r(*pts):
        return s.ring([(a, -d) for a, d in pts])

    outline = r((-14.5, -8.9), (-14.5, 71.1), (-4.3, 71.1), (-4.2, 55), (.3, 55), (.2, 93.3), (13.3, 93.3), (13.7, -8.9))
    # The front: the cornice, three rows of windows, the three-part door.
    mark = ['###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.###...###.',
            '.###...###.']
    return {'o': [outline], 'p': p, 'v': 20, 'g': mark}
