"""Musee Lambinet, 54 boulevard de la Reine, Versailles: a town house of 1750 built for Joseph-Barnabe Porchon, contractor of
the King's buildings, left to the city in 1929. It stands at the far end of a formal garden entered from the boulevard.

The stone garden front has three storeys, a shallow centre under a carved pediment and a balcony on the first floor; a plain
white bay beside it joins a long white wing that runs up the west side of the garden, tall next to the house and lower
towards the boulevard.

Sources: photographs of the garden front and wing (sortiraparis.com, versaillesinmypocket.com, bellesdemeures.com,
aa-partners.com, through image search); patrimoine-histoire.fr for the history; OpenStreetMap's outline from the cadastre;
IGN's aerial photograph and LiDAR HD heights. Measured: the outline, eaves 12 m and ridge 14.7 m of the house, the wing
(13.4 to 14.9 m) and its low part (9.3 m). Estimated: the width of the pediment and the balcony, from the photographs. The
street side was seen from the air only. The pavilion at the boulevard end of the wing is a separate building on the land
register and is not drawn; whether the museum uses it was not established.

Frame: h.site(97, 48.8087571, 2.1301031): `along` runs east with the house, `out` runs south, from the boulevard and the garden
to the rue behind, in metres.
"""


def draw(h):
    s = h.site(97, 48.8087571, 2.1301031)
    P = h.part

    def slope(q, d):
        q[5] = d     # the way the roof falls
        return q
    p = [
        # the house, ridge along the front
        slope(P(s.box(16.5, 41.0, 13.8, 26.5), 0, 14.7, 2.6, 'gabled'), 7),
        # centre of the garden front with its pediment, and the balcony
        P(s.box(30.6, 37.6, 13.4, 14.2), 0, 12.1),
        slope(P(s.box(30.6, 37.6, 13.4, 16.6), 12.1, 13.7, 1.6, 'gabled'), 97),
        P(s.box(30.8, 37.4, 12.4, 13.8), 4.1, 5.2),
        # cornice either side of the centre
        P(s.box(27.0, 41.0, 13.5, 13.9), 11.7, 12.1),
        # west wing: tall part, falling to the garden, then the low part
        slope(P(s.box(16.5, 22.4, -2.8, 13.8), 0, 14.8, 1.4, 'skillion'), 97),
        P(s.box(16.5, 22.3, -14.4, -2.8), 0, 9.3),
    ]
    return {
        'o': [s.ring([(16.5, 26.5), (16.5, -14.4), (22.3, -14.4), (22.4, 13.8), (41.0, 13.8), (41.0, 26.5)])],
        'p': p,
        'v': 190,
        'g': [
            '.....#.....',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#######.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
        ],
    }
