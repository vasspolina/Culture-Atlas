"""Museo de la Caricatura, Donceles 99, Mexico City: the former Real Colegio de Cristo (college founded from a will of
1602; the present house is put at about 1750 by the city's venue page).

A two-storey baroque house of dark tezontle with a carved stone portal in the middle, two pairs of columns below and
estipite pilasters above, ending in a small scrolled crest with a finial. Behind it is one patio, with stone arcades on
two storeys and a wooden gallery on brackets, now under a glass roof. Photographs seen: the front from the street,
twice, and in detail (mexicocity.cdmx.gob.mx, Flickr); the patio and its glass roof from inside (Flickr); satellite
(Esri World Imagery).

Plan: OpenStreetMap way 217316690, 22 by 28 m. The patio roof is placed from the satellite picture, which lies about
2.3 m west of the map here. Estimated from the frontal photograph, taking the portal as 7.4 m wide: cornice 12.2 m,
first floor at 7.2 m, crest 14 m, finial 14.6 m. The roof behind the front (11.6 m) and the rise of the glass are guesses.

`along` runs east-south-east (bearing 98) along Donceles from the north-west corner; `out` runs south, into the block.
"""


def draw(h):
    s = h.site(98, 19.4358019, -99.1327583)
    P = h.part
    c = 11.0                                                       # the portal's axis
    return {
        'o': [[[-99.1327583, 19.4358019], *[s.at(*q) for q in ((0.1, 28.2), (22.1, 28.1), (22.1, 0))], [-99.1327583, 19.4358019]]],
        'p': [
            P(s.box(0, 22.1, 0.6, 28.1), 0, 11.6),
            P(s.box(0, 22.1, 0, 0.6), 0, 12.2),                     # the front and its cornice
            P(s.box(0, 22.1, -0.25, 0), 6.9, 7.3),                  # the ledge at the first floor
            P(s.box(9.3, 18.3, 13.5, 26), 11.6, 12.5, 0.6, 'hipped'),   # glass over the patio
            # the portal
            P(s.box(c - 3.7, c - 1.6, -0.6, 0), 0, 7.2),
            P(s.box(c + 1.6, c + 3.7, -0.6, 0), 0, 7.2),
            P(s.box(c - 1.6, c + 1.6, -0.4, 0), 6.1, 7.2),
            P(s.box(c - 3.8, c + 3.8, -0.8, 0), 7.2, 7.6),
            P(s.box(c - 3.5, c - 1.3, -0.45, 0), 7.6, 12.2),
            P(s.box(c + 1.3, c + 3.5, -0.45, 0), 7.6, 12.2),
            P(s.box(c - 1.3, c + 1.3, -0.3, 0), 10.4, 12.2),
            P(s.box(c - 3.7, c + 3.7, -0.6, 0.6), 12.2, 12.6),
            # its crest
            P(s.box(c - 1.3, c + 1.3, -0.4, 0.4), 12.6, 13.2),
            P(s.box(c - 0.9, c + 0.9, -0.4, 0.4), 13.2, 14.0),
            P(s.box(c - 0.2, c + 0.2, -0.2, 0.2), 14.0, 14.6),
        ],
        'v': 188,
        'g': [
            '.....#.....',
            '....###....',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.###.###.#',
            '#.##...##.#',
            '####...####',
            '####...####',
        ],
    }
