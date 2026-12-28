"""Tanabe Art Museum, Matsue, by Kiyonori Kikutake (opened November 1979).

One great steel roof, hipped below and gabled at the top, comes down over low white walls and a veranda on the garden; a
covered walk leads to it from an old gatehouse on the street. From photographs of the garden front, the covered walk and the
gatehouse (walkerplus.com, artagenda.jp and the museum's site) and the aerial picture of the Geospatial Information
Authority of Japan. The plan is OpenStreetMap's; the ridge follows the aerial picture. The height of the ridge, 10.5 m, is
measured in the city's 3D model (Project PLATEAU, 2024). Estimated from the photographs: eaves 3.2 m, the foot of the end
gable 7 m, the walk 3 m and the gatehouse 5.2 m. The back slope lies in shadow in the picture and is drawn like the front.
`along` runs 122 degrees (south-east, along the street), `out` runs 212 degrees, toward the street.
"""


def draw(h):
    s = h.site(122, 35.479189, 133.049776)

    def slope(pts, top, falls):
        return [[s.ring(pts)], 3.2, top, round(top - 3.2, 2), 'skillion', falls, 0]

    w, e, n, f = -15.4, 19, -13.4, 8.4        # the eaves
    r0, r1, r = -6, 14, -2.5                  # the ridge
    p = [
        # The walls: the veranda on the garden side is open between them.
        h.part(s.box(-14, 17.6, -12, 4), 0, 3.2),
        h.part(s.box(-14, -8, 4, 7), 0, 3.2),
        h.part(s.box(9.5, 17.6, 4, 7), 0, 3.2),
        *[h.part(s.box(a - .3, a + .3, 6.4, 7), 0, 3.2) for a in (-3.6, .8, 5.2)],
        # The roof: front, back, the west hip, and the lower hip under the east gable.
        slope([(w, f), (e, f), (r1, 2.8), (r1, r), (r0, r)], 10.5, 212),
        slope([(w, n), (r0, r), (r1, r), (r1, -7.8), (e, n)], 10.5, 32),
        slope([(w, f), (r0, r), (w, n)], 10.5, 302),
        slope([(e, f), (e, n), (r1, -7.8), (r1, 2.8)], 7, 122),
        # The covered walk on its posts.
        h.part(s.ring([(11.5, 8.4), (14.3, 8.4), (12.4, 19), (9.6, 19)]), 2.7, 3),
        *[h.part(s.box(a - .2, a + .2, o - .2, o + .2), 0, 2.7) for a, o in ((11.6, 10), (11, 13.2), (10.4, 16.4), (13.6, 10), (13, 13.2), (12.4, 16.4))],
        # The gatehouse, open in the middle.
        h.part(s.ring([(.3, 18.6), (8.2, 19.3), (7.8, 23.8), (-.1, 23.1)]), 0, 3.3),
        h.part(s.ring([(11.6, 19.6), (15.2, 19.9), (14.8, 24.4), (11.2, 24.1)]), 0, 3.3),
        h.part(s.ring([(0, 17.9), (15.9, 19.4), (15.3, 25.1), (-.6, 23.6)]), 3.3, 5.2, 1.9, 'gabled'),
    ]
    o = s.ring([(w, n), (w, f), (e, f), (e, n)])
    mark = ['.......#...',
            '...######..',
            '...######..',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.###']
    return {'o': [o, s.ring([(0, 17.9), (15.9, 19.4), (15.3, 25.1), (-.6, 23.6)])], 'p': p, 'v': 15, 'g': mark}
