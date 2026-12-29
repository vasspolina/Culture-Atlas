"""Neimënster, the culture centre in the former abbey of Neumünster, 28 rue Münster, Luxembourg-Grund.

The abbey's wings round two courts, the south-eastern one roofed in glass (the Agora Marcel Jullian); a corner house by the
river; and across the open forecourt the tall former prison block (Bâtiment Robert Bruch) and the long low hall with a
gable to the river (Salle Robert Krieps, or Tuutesall). The church of Saint-Jean, with its spire, joins the abbey on the
north-west: it is a parish church in its own right and is not drawn.

Plan: OpenStreetMap (relation 3383510, ways 32858720, 32858722 and 252329732). Seen in photographs: the whole site from the
north and the north-east, the Bruch and Krieps fronts and the cloister garth (Wikimedia Commons, 2023 and 2026; the brochure
of the public buildings administration), and the roofs from above (Esri World Imagery). No height is published: all are
scaled from those photographs against the 61 m front of the Bruch block and are good to about 1.5 m. The street side on the
south-west was seen from the air only. The ground is drawn level.

Three frames, all from the pin: the abbey (`along` north-west, bearing 325.7), the Bruch block (64.5), the Krieps hall (336.6).
"""


def draw(h):
    a, b, c = h.site(325.7), h.site(64.5), h.site(336.6)
    part = h.part
    p = []

    def roof(ring, top, rise, shape='hipped', base=0):
        p.append(part(ring, base, top, rise, shape))

    # The abbey: two long wings, the wing between the courts, the one to the street and the low walk along the church.
    roof(a.box(-34, 34.3, 14.6, 25), 17, 6.5)
    roof(a.box(-34, 34, -23, -12.8), 17, 6.5)
    roof(a.box(-5.2, 5, -20, 20), 17, 6.5)
    roof(a.box(-34, -23.8, -20, 20), 17, 6.5)
    p.append([[a.box(29, 34.3, -12.8, 14.6)], 0, 6.5, 2, 'skillion', 146, 0])
    # The glass roof over the south-eastern court.
    roof(a.box(-24, -5, -13, 14.8), 13.6, 2.6, 'round', 9.5)
    # The corner house by the river.
    roof(a.box(34.3, 47.6, 22.6, 42.6), 18, 7.5)
    p.append(part(a.box(34.3, 37.8, 17.5, 22.6), 0, 10.5))
    roof(a.box(39, 43.8, 42, 46.3), 13, 2.5)
    # The Bruch block, with a stair bay at the back.
    roof(b.box(36.7, 97.8, 2.3, 17.5), 22.3, 5.8)
    p.append(part(b.box(63.4, 72.2, 17.5, 21.9), 0, 16))
    # The Krieps hall.
    roof(c.box(7, 51, 89.5, 105.4), 13, 5.4, 'gabled')

    abbey = a.ring([(34.3, 25), (-34, 25), (-34, -23), (34, -23.5)])
    garth = a.box(5, 29, -11, 12.9)
    house = a.ring([(34.3, 17.5), (37.8, 17.5), (37.8, 22.6), (47.4, 22.6), (47.6, 42.6), (43.8, 42.6), (43.8, 46.2), (39, 46.2), (39, 42.6), (34.4, 42.6)])
    # The tall block with its rows of small windows and hipped roof, the low hall beside it and the forecourt.
    mark = ['...######..',
            '..########.',
            '.##########',
            '.#.#.##.#.#',
            '.##########',
            '.#.#.##.#.#',
            '###########',
            '###.#..#.##',
            '###########',
            '...........',
            '.#.#.#.#.#.']
    return {'o': [abbey, garth, house, b.ring([(36.7, 2.3), (97.8, 2.4), (97.7, 17.5), (72.2, 17.5), (72.2, 21.9), (63.4, 21.9), (63.4, 17.6), (36.6, 17.6)]), c.box(7, 51, 89.5, 105.4)],
            'p': p, 'v': 190, 'g': mark}
