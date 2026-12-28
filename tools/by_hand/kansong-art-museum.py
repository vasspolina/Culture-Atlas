"""Kansong Art Museum, Seoul: Bohwagak, the white two-storey gallery of 1938 by Park Gil-ryong (mediahub.seoul.go.kr).

From the blueprint of the building and a photograph of it when new (both in the Korea Times, 30 April 2024), photographs of the
entrance today (GQ Korea) and a satellite picture. The outline is OpenStreetMap's, where the building bears the museum's name; the
blueprint gives how the hall, the stair tower and the end rooms meet, and the heights in proportion to the wing's depth: 9.1 m to the
parapet, 11.6 m to the top of the stairs. The wing was built two windows longer than drawn. The later houses and the storage
building in the grounds are not drawn.
`along` runs south-east (129 degrees) with the front; `out` runs to the forecourt.
"""


def draw(h):
    s = h.site(129, 37.59363, 126.99689)
    bay = [(9 + 2.55 * x, 4.9 + 2.8 * y) for x, y in ((-1, 0), (-1, .25), (-.92, .52), (-.75, .74), (-.52, .9), (-.27, .98), (0, 1),
                                                     (.27, .98), (.52, .9), (.75, .74), (.92, .52), (1, .25), (1, 0))]
    p = [
        h.part(s.box(-12.8, 6.6, -3.9, 5), 0, 9.1),          # the gallery wing
        h.part(s.box(6.6, 11.4, -2.6, 3.6), 0, 9),           # the hall, its door set back under the bay
        h.part(s.box(6.6, 11.4, 3.6, 4.9), 3.5, 9),
        h.part(s.ring(bay), 3.5, 9),                         # the round glazed bay
        h.part(s.box(6.6, 11, 3.6, 5.2), 0, .5),             # the steps
        h.part(s.box(11.4, 15.8, -1.4, 4.9), 0, 8.9),        # the end rooms
        h.part(s.box(6.6, 11, -7, -2.6), 0, 11.6),           # the stair tower
    ]
    o = [(-12.8, 5), (6.45, 5)] + bay[1:-1] + [(11.55, 4.9), (15.8, 4.9), (15.8, -1.4), (11.4, -1.4), (11.4, -2.6), (11, -2.6), (11, -7), (6.6, -7), (6.6, -3.9), (-12.8, -3.9)]
    mark = ['......###..',
            '###########',
            '#.#.#.....#',
            '#####.....#',
            '###########',
            '#.#.#######',
            '######.##.#',
            '######.####']
    return {'o': [s.ring(o)], 'p': p, 'v': 12, 'g': mark}
