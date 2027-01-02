"""The Elgiva, St Mary's Way, Chesham: the town's theatre, a bow-fronted auditorium and a white-clad stage tower behind a
long low foyer whose roof runs on past the entrance to a point, held by one column.

Outline: OpenStreetMap way 76489038, corrected to the lidar (the map leaves out the block behind the stage tower and
draws the bowed front inside the foyer's outline, which is right). Measured: Environment Agency 1 m lidar, moved about
2 m onto the map, above the paving at the entrance: stage tower 13.0 m, auditorium 7.8 m at the eaves and 9.8 m along
its ridge, foyer roof 4.8 m, side blocks 6.6 and 3.3 m, block behind the tower 6.4 m. Photographs of the road front
and of the car park side show the bowed front, the overhanging foyer roof and its column. Estimated: how deep the
roof overhangs (1.3 m), the exact curve of the front and the slant of the
entrance wall under it, whose outer end is solved from a photograph to about 1 m.
`along` runs east with the stage tower (bearing 99.5), `out` runs south towards the road.
"""
import math


def draw(h):
    s, p = h.site(99.5, 51.70803, -0.61238), h.part
    # the auditorium's roof: two slopes up to a ridge, and a fan of slopes over the bowed front
    arc = [(round(0.2 - 10 + 2 * i, 2), round(6.6 - 14.5 + math.sqrt(14.5 ** 2 - (2 * i - 10) ** 2), 2)) for i in range(11)]
    bow = [(-9.8, -4.5), *arc, (10.2, -4.5)]
    top = (0.2, -4.5)
    roof = [s.slope([(-9.8, -14.7), (-9.8, -4.5)], [(0.2, -14.7), (0.2, -4.5)], 7.8, 9.8),
            s.slope([(10.2, -14.7), (10.2, -4.5)], [(0.2, -14.7), (0.2, -4.5)], 7.8, 9.8)]
    for a, b in zip(bow, bow[1:]):
        q = s.slope([a, b], [top, (top[0] + b[0] - a[0], top[1] + b[1] - a[1])], 7.8, 9.8)
        q[0] = [s.ring([a, b, top])]
        roof.append(q)
    foyer = [(-17.1, 3.2), (-17.1, 11.3), (-13.7, 11.5), (-10.4, 18.2), (25.8, -3.6), (25.2, -4.6), (10.2, -4.6), (10.2, 3.2)]
    walls = [(-17.1, 3.2), (-17.1, 11.3), (-13, 11.5), (-10.1, 16.4), (20.2, -1.8), (16.3, -4.2), (10.2, -4.2), (10.2, 3.2)]
    parts = [
        p(s.box(-9.5, 10.1, -23.1, -14.7), 0, 13),                 # stage tower
        p(s.box(4, 9.3, -27.2, -23.1), 0, 6.4),
        p(s.ring([(-9.8, -14.7)] + bow + [(10.2, -14.7)]), 0, 7.8),
        *roof,
        p(s.box(-17.1, -9.8, -8.4, 3.2), 0, 6.6),
        p(s.box(-14.9, -9.8, -19.2, -8.4), 0, 3.3),
        p(s.ring(walls), 0, 4.2),
        p(s.ring(foyer), 4.2, 4.8),                                # the foyer's roof
        p(s.circle(23.8, -3.3, 0.2, 10), 0, 4.2),
    ]
    return {'o': [s.ring([(-9.5, -23.1), (4, -23.1), (4, -27.2), (9.3, -27.2), (9.3, -23.1), (10.1, -23.1), (10.2, -4.6), (25.2, -4.6),
                          (25.8, -3.6), (-10.4, 18.2), (-13.7, 11.5), (-17.1, 11.3), (-17.1, -8.4), (-14.9, -8.4), (-14.9, -19.2), (-9.5, -19.2)])],
            'p': parts, 'v': 325,
            'g': ['......####.',
                  '......####.',
                  '..########.',
                  '.#########.',
                  '.#########.',
                  '###########',
                  '#.#.#.####.',
                  '#.#.#.####.',
                  '###########']}
