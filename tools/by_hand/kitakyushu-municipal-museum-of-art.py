"""Kitakyushu Municipal Museum of Art, Nishisayagatani, Tobata (Isozaki Arata, 1974; annex 1987).

The "binoculars on the hill": two square tubes lie side by side across the top of the hill and jut out to the north over an
open portico; wings step away on either side, and the long annex with its walled court stands to the east.
Published: the unit of 9.6 m square that the tubes are built on (gov-online.go.jp, February 2025) and the city's model of
the building (PLATEAU: highest point 26.9 m over the lowest ground, the annex roof 16.4 m below the tubes' roof).
Plan: OpenStreetMap, corrected with the two aerial pictures (Esri from the south, GSI from the west), whose leans were
taken out against each other, so the tubes are good to about 2 m. Heights are over the north terrace, taken as 0; the road
to the west is about 3 m lower and the annex stands about 12 m lower, so only its upper part shows here. The tubes'
underside, the portico and the wings are measured off four photographs of the north and north-west. How far the lower
building reaches to the south is a guess.
`along` runs east (bearing 87), `out` runs south.
"""


def draw(h):
    s = h.site(87, 33.869861, 130.826528)
    p = []

    def add(ring, base, top, roof=0, shape=''):
        p.append(h.part(ring, base, top, roof, shape))

    # The two tubes.
    add(s.box(-18, -8, -26, 40.5), 14.4, 24)
    add(s.box(2, 12, -26, 40.5), 14.4, 24)
    # The lower building under them, two solid sides and a recessed middle, and the roof-lit hall between the tubes.
    add(s.box(-18, -8, -13, 28), 0, 14.4)
    add(s.box(2, 12, -13, 28), 0, 14.4)
    add(s.box(-8, 2, -9, 26), 0, 14.4)
    add(s.box(-8, 2, -13, 26), 14.4, 19.4)
    # The portico: roof deck on columns and end walls, joined back to the building on either side of two stair wells.
    add(s.box(-18.5, 11.5, -41, -31), 5, 6.4)
    for a0, a1 in ((-18.5, -13.5), (-7.5, 1), (7, 11.5)):
        add(s.box(a0, a1, -31, -13), 5, 6.4)
    add(s.box(-18.5, -17.7, -41, -31), 0, 5)
    add(s.box(10.7, 11.5, -41, -31), 0, 5)
    for i in range(5):
        a = -13.4 + i * 4.95
        add(s.box(a - 0.35, a + 0.35, -40.9, -40), 0, 5)
    # West wing.
    add(s.box(-46, -38, 6, 16), 0, 10)
    add(s.box(-38, -27, 2, 21), 0, 12)
    add(s.box(-27, -18, 4, 19), 0, 10)
    # East wing, and the turned block beyond it.
    add(s.box(12, 42, 9, 13), 0, 9)
    add(s.box(12, 42, 13, 31), 0, 10.2)
    add(s.ring([(33, 3), (38, 1), (36, -7), (57, -16), (61, -9), (64, -10), (69.5, 5), (41, 18), (38, 13)]), 0, 11.5)
    # The annex: a long flat block with the walled court at its north end and a glazed roof at its south end.
    add(s.box(78.4, 90.8, -87, -21), 0, 7.6)
    add(s.box(80.5, 88, -39, -23), 7.6, 8.6)
    add(s.box(78.4, 79.2, -110, -87), 0, 7.6)
    add(s.box(90, 90.8, -110, -87), 0, 7.6)
    add(s.box(79.2, 90, -110, -109.2), 0, 7.6)
    o = [s.ring([(-18.5, -41), (11.5, -41), (12, 9), (42, 9), (38, 1), (36, -7), (57, -16), (69.5, 5), (42, 18), (42, 31), (12, 31),
                 (12, 40.5), (2, 40.5), (2, 28), (-8, 28), (-8, 40.5), (-18, 40.5), (-18, 21), (-38, 21), (-46, 16), (-46, 6), (-38, 2), (-18, 4)]),
         s.box(78.4, 90.8, -110, -21)]
    mark = ['####...####',
            '####...####',
            '###########',
            '####...####',
            '.#########.',
            '.#########.',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # From the lawn to the north, a little from the west.
    return {'o': o, 'p': p, 'v': 155, 'g': mark}
