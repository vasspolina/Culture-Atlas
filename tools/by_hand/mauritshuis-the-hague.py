"""Mauritshuis, The Hague (Jacob van Campen with Pieter Post, built 1636 to 1641 for Johan Maurits van Nassau-Siegen;
its cupola burnt in 1704 and was not rebuilt; renovated and extended by Hans van Heeswijk, 2012 to 2014).

The house stands free on the south-east corner of the Hofvijver: a raised basement, two tall storeys under giant
pilasters, a heavy cornice, and a steep roof on four sides that ends in a flat deck, with a chimney near each corner of
the deck and two dormers in each of the side slopes. A wide pediment crowns the front on the pond, and a narrower one
the entrance front on the forecourt, on the opposite side. The forecourt is a terrace about a metre above the street;
the 2014 entrance is under it. An underground foyer leads from there to the Royal Dutch Shell Wing, the brick corner
building across the street at Plein 29, which is drawn too: a lower rounded corner with a terrace on top, and behind it
the taller part with a sloped roof toward the house. The foyer itself is underground and not drawn, nor is the rest of
the club building the wing belongs to.

Footprints: the OpenStreetMap outlines of "Mauritshuis" (way 58616683, 26.2 by 24.4 m) and "Mauritshuis, the Royal Dutch
Shell wing" (way 289066419), both used as mapped; they lie on the building in the PDOK aerial.
Heights: the national laser survey (AHN, 0.5 m surface and ground models, PDOK), read above the street at 1.5 m NAP. The
house: eaves 14.8 m, deck 20.6 m, chimneys 23.6 m, ridge of the pond pediment 18.2 m and of the forecourt one 17.1 m,
dormers 17.8 m, forecourt 1 m. The wing: rounded corner 16.2 m, curved wall behind it 19.4 m, gable walls 19.4 m, main
roof 20.4 m, front edge of the slope about 16 m. The pond lies about 2 m below the street, so the house looks taller there.
Checked against the PDOK aerial (deck, chimneys, dormers, both pediments, the wing's roof) and photographs on Wikimedia
Commons: across the pond ("Den Haag Mauritshuis Hofvijvers-Seite 20230830 (2)"), the entrance front with a piece of the
wing ("Mauritshuis exterior 2017") and the forecourt ("2025-07-19 Mauritshuis").
Estimated: the depth of the cornice, the size of the dormers and the chimneys' thickness, by eye from the aerial.

`along` runs east-north-east (bearing 61) along the front on the Hofvijver, from the house's north-west corner;
`out` runs south-south-east, away from the pond: the pond front is out = 0, the entrance front out = 24.4.
The camera looks south-south-east across the water (v = 151). The pin stands inside the house.
"""


def draw(h):
    s = h.site(61, 52.0804397, 4.3140446)    # the house's north-west corner
    P = h.part
    L, W = 26.2, 24.4
    EAVES, DECK = 14.8, 20.6

    def aimed(ring, base, top, roof, shape, bearing):
        """A part whose roof has a direction: a gable's ridge runs across it, a slope falls toward it."""
        q = P(ring, base, top, roof, shape)
        q[5] = bearing
        return q

    house = s.box(0, L, 0, W)
    p = [
        P(house, 0, EAVES),
        P(s.box(-0.7, L + 0.7, -0.7, W + 0.7), EAVES - 0.9, EAVES),             # the cornice
        P(house, EAVES, DECK, DECK - EAVES, 'mansard'),                         # four steep slopes and the flat deck
        # the pediments, their ridges running back into the roof
        aimed(s.box(5.7, 20.7, -0.5, 4.2), EAVES, 18.2, 3.4, 'gabled', 61),     # on the pond, the wide one
        aimed(s.box(8.2, 18.2, 21.2, W + 0.5), EAVES, 17.1, 2.3, 'gabled', 61),  # on the forecourt
    ]
    for a in (5.0, 21.9):                                                       # the four chimneys
        for o in (9.0, 16.5):
            p.append(P(s.box(a - 0.75, a + 0.75, o - 0.75, o + 0.75), EAVES, 23.6))
    for a0, a1 in ((0.6, 3.4), (L - 3.4, L - 0.6)):                             # two dormers in each side slope
        for o in (5.6, 18.8):
            p.append(P(s.box(a0, a1, o - 1.0, o + 1.0), EAVES, 17.8))
    p.append(P(s.box(4.5, L, W, 40.0), 0, 1.0))                                 # the forecourt terrace

    # The Shell wing across the street.
    wing = [[4.314847, 52.080485], [4.3146805, 52.0804281], [4.3146965, 52.0804116], [4.3147579, 52.0803458],
            [4.3147956, 52.0803021], [4.3148371, 52.0802784], [4.3148531, 52.0802661], [4.3148704, 52.0802592],
            [4.3148901, 52.0802555], [4.3149108, 52.0802553], [4.3149307, 52.0802587], [4.3149474, 52.0802624],
            [4.3150293, 52.0802767], [4.314847, 52.080485]]
    p.append(P(wing, 0, 16.2))
    p.append(aimed(s.box(39.6, 43.0, 23.9, 36.4), 16.2, 20.8, 4.6, 'skillion', 241))    # the slope toward the house
    p.append(P(s.ring([(43.0, 23.9), (50.5, 23.9), (50.4, 41.5), (48.6, 38.0), (46.0, 36.4), (43.0, 36.4)]), 16.2, 20.4))
    p.append(P(s.box(39.2, 48.0, 22.6, 23.9), 16.2, 19.4))                      # the gable walls at its ends
    p.append(P(s.ring([(39.6, 36.4), (46.0, 36.4), (48.6, 38.0), (50.4, 41.5), (50.3, 46.8), (48.2, 47.0),
                       (48.0, 42.0), (46.6, 39.6), (44.6, 38.5), (39.6, 38.5)]), 16.2, 19.4))   # and the curved wall
    mark = [
        '..#.....#..',
        '..#.....#..',
        '..#######..',
        '.####.####.',
        '.###...###.',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '###########',
    ]
    return {'o': [house, wing], 'p': p, 'v': 151, 'g': mark}
