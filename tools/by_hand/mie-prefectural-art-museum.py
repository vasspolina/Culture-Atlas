"""Mie Prefectural Art Museum, Tsu: long yellow-brick blocks strung along a hill, with the memorial wing at the foot.

Opened in 1982; the Yanagihara Yoshitatsu wing is part of the enlargement finished in 2003 (the prefecture's own pages).
The outline is OpenStreetMap's, which agrees with the national base map; the inner divisions are read from the national
aerial, moved about 2 m along and 3.5 m back to sit on that outline. No surveyed heights were found: all heights are
estimated from photographs of the north-east side (the memorial wing and its glazed strip, the entrance block and
its colonnade) and, for the galleries behind, from the shadows on the aerial. The memorial wing stands about one storey
lower down the hill than the rest; the hill is not drawn, so each block is measured from its own ground. The roof plant,
the restaurant's glass front, the outside stair and the steps from the road are left out.
`along` runs south-east (132.8 degrees) along the hill; `out` runs south-west, away from the entrance side.
"""


def draw(h):
    s = h.site(132.8, 34.734833, 136.501889)
    p = [
        # Entrance side: the open colonnade under its sloping roof, then the taller brick block.
        h.part(s.box(-65.5, -35, -40.5, -34.6), 0, 5),
        h.part(s.box(-65.5, -35, -46.2, -34.6), 3.7, 4.5),
        h.part(s.box(-65.5, -35, -45, -34.6), 4.5, 5.3),
        h.part(s.box(-65.5, -35, -43, -34.6), 5.3, 6.1),
        h.part(s.box(-65.5, -35, -41, -34.6), 6.1, 6.9),
        h.part(s.ring([(-35, -46.2), (6.2, -46.2), (6.1, -33.8), (-35, -33.8)]), 0, 7.6),
    ]
    p += [h.part(s.box(a, a + 1, -46, -45), 0, 3.7) for a in (-64.8, -58.6, -52.4, -46.2, -40)]
    court = s.box(-18.5, -6.5, -33.8, -25)
    p += [
        # Behind it: the west galleries, the hall round the small court, the main galleries and the east room.
        h.part(s.ring([(-58.1, -34.6), (-26.1, -34.6), (-26.1, -10.1), (-66.2, -10.2), (-66.2, -15.3), (-57.4, -15.3), (-57.4, -22.4),
                       (-61.4, -22.4), (-61.4, -29.9), (-58.1, -29.9)]), 0, 8.5),
        h.part(s.box(-26.1, -18.5, -33.8, -23.2), 0, 8.5),
        h.part(s.ring([(-18.5, -25), (-6.5, -25), (-6.5, -33.8), (2.9, -33.8), (2.9, -29.8), (52.6, -29.8), (52.6, -23.2), (-18.5, -23.2)]), 0, 4.5),
        h.part(s.ring([(-26.1, -23.2), (20.5, -23.2), (20.5, -3.8), (9.3, -3.8), (9.3, 18.7), (-13.4, 18.6), (-13.4, 15.5), (-26.1, 15.5)]), 0, 9.5),
        h.part(s.box(9.3, 35.7, -3.8, 7.1), 0, 8),
        # The memorial wing: a brick box with a glazed strip pushed out along the top of its long side.
        h.part(s.box(52.6, 75, -37.5, -17.8), 0, 12.5),
        h.part(s.ring([(75, -37.5), (114.6, -37.5), (114.6, -26.4), (96.2, -26.4), (96.2, -17.8), (75, -17.8)]), 0, 13.6),
        h.part(s.box(80, 108.5, -38.5, -34), 11.6, 14.4),
    ]
    o = s.ring([(114.6, -37.5), (114.6, -26.4), (96.2, -26.4), (96.2, -17.8), (52.6, -17.8), (52.6, -23.2), (20.5, -23.2), (20.5, -3.8),
                (35.7, -3.8), (35.7, 7.2), (9.3, 7.1), (9.3, 18.7), (-13.4, 18.6), (-13.4, 15.5), (-26.1, 15.5), (-26.1, -10.1),
                (-66.2, -10.2), (-66.2, -15.3), (-57.4, -15.3), (-57.4, -22.4), (-61.4, -22.4), (-61.4, -29.9), (-58.1, -29.9),
                (-58.1, -34.5), (-65.5, -34.6), (-65.5, -46.2), (6.2, -46.1), (6.1, -33.8), (2.9, -33.8), (2.9, -29.8), (52.6, -29.8), (52.6, -37.5)])
    mark = ['.#####.....',
            '.#.#.#.....',
            '###########',
            '#######.###',
            '###########',
            '#..####.#.#',
            '#######.#.#']
    return {'o': [o, court], 'p': p, 'v': 245, 'g': mark}
