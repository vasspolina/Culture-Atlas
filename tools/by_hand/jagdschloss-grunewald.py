"""Jagdschloss Grunewald, Huettenweg 100, Berlin: the hunting lodge of Elector Joachim II of Brandenburg (from 1542), on the
Grunewaldsee, with the court and outbuildings that belong to it.

A white three-storey house with two short wings towards the lake, each carrying an oriel, red tiled hipped roofs with
eyebrow windows, and on the court side a gabled porch and a stair tower under a copper hood. Low ranges, a tall gabled
house and a gate tower close the court.

Measured: the plan from OpenStreetMap (ways 277961471, 49055962, 49055963) and the state's building model (LoD2,
basemap.de), which agree; eaves and ridges from the building model.
Estimated, scaled on those heights from photographs: the stair tower (eave 17 m, hood to 19.4 m), which the building
model leaves out and the aerial photograph places; the oriels' undersides, the chimneys, the link beside the gate.
The long range on the south-east (the Jagdzeugmagazin) is under a scaffold roof in the aerial photograph; its ridge is
the building model's and its eave (7 m) a guess. The date is from the owner's page (spsg.de).
Seen: the lake front, the north and south corners on the court, the gate from both sides, the timbered range.

`along` runs north-east with the house (bearing 51), `out` runs into the court, south-east; the lake front is at out = -21.
"""


def draw(h):
    s = h.site(51, 52.4672, 13.2614)
    part, box = h.part, s.box
    p = []

    def block(a0, a1, o0, o1, eave, ridge, shape='hipped', across=0, over=.35):
        """Walls and a roof; the ridge runs the long way unless `across`."""
        p.append(part(box(a0, a1, o0, o1), 0, eave))
        p.append(part(box(a0 - over, a1 + over, o0 - over, o1 + over), eave, ridge, round(ridge - eave, 2), shape))
        p[-1][6] = across

    # The house: the body along the court and the two wings to the lake.
    block(-1.3, 21.4, -14.4, -6.6, 14.6, 17.9)
    block(-4.1, 3.6, -21.3, -7.5, 14.4, 17.7)
    block(16, 23.7, -21.3, -7.5, 14.4, 17.7)
    # The oriels on the lake front, and the narrow one on the north-east side.
    for a0, a1 in ((-1.8, 1.3), (18.4, 21.6)):
        p.append(part(box(a0 + .5, a1 - .5, -22, -21.2), 4.4, 5.4))
        p.append(part(box(a0, a1, -22.5, -21.2), 5.4, 10))
        p.append([[box(a0 - .2, a1 + .2, -22.8, -21.2)], 10, 11.6, 1.6, 'skillion', 321, 0])
    p.append(part(box(23.7, 24.6, -19.1, -16.8), 0, 12.9))
    for a in (3.6, 15.6):
        p.append(part(box(a - .5, a + .5, -14.6, -13.5), 14.5, 19.2))
    # The court side: the porch with its gable, the stair tower with its hood.
    block(7.1, 11.8, -7, -2.1, 7.7, 10.2, 'gabled', 0, .2)
    p[-1][5] = 51
    p.append(part(s.circle(12.6, -6.9, 2.3, 8), 0, 17))
    p.append(part(s.circle(12.6, -6.9, 2.6, 8), 16.7, 17.1))
    p.append(part(s.circle(12.6, -6.9, 2.5, 16), 17.1, 19.4, 2.3, 'onion'))
    p.append(part(s.circle(12.6, -6.9, .15, 8), 19.2, 21.4))

    # Round the court, from the north: the timbered range, the gabled house, the gate between two links.
    block(32.1, 41.6, -19.6, 1.3, 4.6, 9.1, 'gabled')
    block(39.2, 52.9, 1.4, 7.9, 7.8, 12, 'gabled', 0, .15)
    block(39.2, 43.8, 7.9, 15.2, 5.9, 9.8, 'gabled', 0, .15)
    block(39.2, 43.6, 15.2, 20.3, 9.2, 13.2, 'gabled', 0, .1)
    p[-1][5] = 51
    block(39.2, 43.4, 20.3, 26, 5.9, 9.8, 'gabled', 0, .15)
    # The long range on the south-east, and the three pieces of the south-west side.
    block(-18.6, 43.3, 25.6, 35.8, 7, 10.7, 'gabled')
    block(-18.5, -13.9, 13.9, 25.6, 6.8, 9.8, 'gabled', 0, .15)
    block(-21.9, -13.9, 3.4, 13.9, 7, 10.9, 'hipped')
    block(-21.3, -13.7, -14.1, 3.4, 4.1, 8, 'gabled')

    house = s.ring([(-4.1, -21.3), (-1.8, -21.3), (-1.8, -22.5), (1.3, -22.5), (1.3, -21.3), (3.6, -21.3), (3.6, -14.7), (16, -14.7), (16, -21.3),
                    (18.4, -21.3), (18.4, -22.5), (21.6, -22.5), (21.6, -21.3), (23.7, -21.3), (23.7, -19.1), (24.6, -19.1), (24.6, -16.8),
                    (23.7, -16.8), (23.7, -7.5), (21.4, -7.5), (21.4, -6.6), (14.9, -6.6), (14.2, -5), (11.8, -4.8), (11.8, -2.1), (7.1, -2.1),
                    (7.1, -6.6), (-1.3, -6.6), (-1.3, -7.5), (-4.1, -7.5)])
    court = s.ring([(32.1, -19.6), (41.6, -19.6), (41.6, 1.4), (52.9, 1.4), (52.9, 7.9), (43.8, 7.9), (43.6, 20.3), (43.3, 35.8), (-18.6, 35.8),
                    (-18.5, 13.9), (-21.9, 13.9), (-21.3, -14.1), (-13.7, -14.1), (-13.9, 25.6), (39.2, 25.6), (39.2, 1.3), (32.1, 1.3)])
    # From the lake: two wings with their oriels, the roofs, the hood of the stair tower behind.
    mark = ['....#......',
            '.##.#..##..',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###.....###',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [house, court], 'p': p, 'v': 141, 'g': mark}
