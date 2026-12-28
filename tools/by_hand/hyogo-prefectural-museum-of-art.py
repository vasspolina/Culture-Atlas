"""Hyogo Prefectural Museum of Art, Kobe, by Tadao Ando (opened 2002): three long glazed halls side by side on a stone
podium by the water, each under a flat roof that hangs far out towards the sea.

Published by the museum: architect, highest point 23.1 m. From photographs of the sea front from the east and from the
west (museum.or.jp, artagenda.jp), the round stair well seen from below (happyell.co.jp), and two aerial pictures
(Geospatial Information Authority of Japan, Esri). The two aerials lean opposite ways, which gives the plan of the roofs
(about 23.5 by 100 m each) and rough heights for the lower blocks between them (18.5 and 16 m) and the podium (9 m).
OpenStreetMap's outline is right in width but was traced from a leaning picture, so its sea front is about 5 m short.
Estimated: how far the glass stands back under the roofs, the roof slabs' thickness, the height of the lower terraces.
The great stairs are drawn as a few broad steps. The street side was seen only from above. The sculptures are left out.
`along` runs east-north-east (64.4 degrees) with the shore, `out` runs to the sea; heights are above the quay.
"""


def draw(h):
    s = h.site(64.4, 34.69906, 135.21823)
    well = s.circle(17, 20, 6)
    p = [
        # The podium: under the two western halls, under the eastern one, and the court between with its round stair well.
        h.part(s.ring([(-52.7, -77), (9, -77), (9, 43), (-46.4, 43), (-46.4, -31.6), (-52.7, -31.6)]), 0, 9),
        h.part(s.ring([(27, -77), (55, -77), (55, 5), (50.5, 5), (50.5, 36), (27, 36)]), 0, 9),
        h.part(s.box(9, 27, -77, 10), 0, 9),
        [[s.box(9, 27, 10, 36), well[::-1]], 0, 9, 0, '', None, 0],
        [[s.circle(17, 20, 7), well[::-1]], 9, 10, 0, '', None, 0],
        # The lower blocks between the second hall and the third.
        h.part(s.box(9.5, 27, -71, -43), 9, 18.5),
        h.part(s.box(11, 25, -35, 13), 9, 16),
        # The terraces before the eastern half, and the round one at the corner.
        h.part(s.box(9, 67, 36, 48), 0, 4.5),
        h.part(s.circle(55, 45, 7), 0, 5),
    ]
    for a in (-43.3, -15.2, 26.5):
        b = a + 23.5
        p.append(h.part(s.box(a + 2.8, b - 2.8, -57, 31), 9, 22))
        for c in (a + 6, b - 6):
            p.append(h.part(s.box(c - .6, c + .6, 34.4, 35.6), 9, 22))
        p.append(h.part(s.box(a, b, -60, 39.5), 22, 23.1))
    # The great stairs: down to the quay before the western halls, and up along their west side.
    for i in range(6):
        p.append(h.part(s.ring([(-60, 45 + 3.4 * i), (0, 43 + 2.6 * i), (0, 45.6 + 2.6 * i), (-60, 48.4 + 3.4 * i)]), 0, round(4.8 - .8 * i, 1)))
    p.append(h.part(s.ring([(-46.4, 43), (0, 43), (-60, 45)]), 0, 4.8))
    for i in range(5):
        p.append(h.part(s.box(-60, -46.4, 36 - 9 * i, 45 - 9 * i), 0, round(4.8 + .84 * i, 1)))
    o = s.ring([(-52.7, -77), (55, -77), (55, 5), (50.5, 5), (50.5, 36), (67, 36), (67, 48), (61.3, 48), (55, 52), (48.7, 48),
                (9, 48), (9, 43), (0, 43), (0, 58.6), (-60, 65.4), (-60, 0), (-52.7, 0)])
    mark = ['###########',
            '###########',
            '.#.#...#.#.',
            '.#.#####.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########',
            '###########',
            '###########']
    return {'o': [o], 'p': p, 'v': 0, 'g': mark}
