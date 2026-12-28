"""Gwangju National Museum, Haseo-ro 110, Gwangju: the main building (opened December 1978).

A two-storey hall in concrete shaped after old Korean timber building: a granite platform, a balcony round the upper floor,
wide tiled roofs that slope in on all four sides to a flat middle, gabled ends on the two front corners, and in the centre
a higher tiled roof on four tall columns over the entrance.
Plan: the Esri picture for the roofs, set back 1.5 m to the platform as OpenStreetMap maps it (way 469896846, 80 by 61 m, the platform
and not the walls). No height is published: all are estimated from the straight view of the front, scaled by the width of
the entrance roof (28 m in the aerial picture), and checked on views of the side and back (Wikimedia Commons): columns to 10.4 m,
wing ridges 15 m, central ridge 18.5 m. The upward curve of the eaves is not drawn. The children's museum and the offices
behind are separate buildings and left out. Opening date: press articles.
`along` runs east with the front (bearing 89.3), `out` runs south, to the approach.
"""


def draw(h):
    s = h.site(89.3, 35.188956, 126.883089)
    part, box = h.part, s.box
    p = []

    def slope(pts, base, top, rise, to):
        """A roof under one slope, low on the side `to` (a bearing)."""
        p.append([[s.ring(pts)], base, top, rise, 'skillion', to % 360, 0])

    p.append(part(box(-38, 38, -32.5, 25), 0, 1))
    p.append(part(box(-10, 10, 25, 27.5), 0, 0.5))
    # Two storeys, the front ends stepping forward, the balcony between the floors.
    p.append(part(box(-31, 31, -26, 9), 1, 10.8))
    p.append(part(box(-32.4, 32.4, -27.4, 10.4), 5.2, 6.4))
    for d in (-1, 1):
        a0, a1 = sorted((d * 31, d * 18.6))
        p.append(part(box(a0, a1, 8, 14), 1, 10.8))
        p.append(part(box(a0 - 1.4, a1 + 1.4, 8, 15.4), 5.2, 6.4))
    # The roofs: four slopes round a flat middle.
    p.append(part(box(-26, 26, -20.5, 5.3), 10.8, 13.4))
    e, r = (-34.2, 34.2, -29.4, 13), (-26.3, 26.3, -21.2, 5.3)
    slope([(e[0], e[2]), (r[0], r[2]), (r[0], 13), (e[0], 13)], 10.4, 15, 4.2, 269.3)
    slope([(e[1], e[2]), (r[1], r[2]), (r[1], 13), (e[1], 13)], 10.4, 15, 4.2, 89.3)
    slope([(e[0], e[2]), (e[1], e[2]), (r[1], r[2]), (r[0], r[2])], 10.4, 15, 4.2, 359.3)
    slope([(r[0], r[3]), (r[1], r[3]), (r[1], e[3]), (r[0], e[3])], 10.4, 15, 4.2, 179.3)
    # The gabled ends on the front corners, with the skirt of roof below each gable.
    for d in (-1, 1):
        a0, a1 = sorted((d * 32.6, d * 20))
        p.append([[box(a0, a1, 4, 13)], 11, 15.6, 4, 'gabled', None, 1])
        slope([(d * 26.3 - 6.3, 13), (d * 26.3 + 6.3, 13), (d * 26.3 + 7.9, 17), (d * 26.3 - 7.9, 17)], 10.4, 12.4, 1.6, 179.3)
    # The entrance: four columns and the high roof, a gable on a skirt.
    for a in (-10.5, -3.5, 3.5, 10.5):
        p.append(part(s.circle(a, 17, 0.7, 14), 1, 10.4))
    p.append(part(box(-12.5, 12.5, -2, 17.6), 10.4, 11.2))
    slope([(-9.6, 4), (9.6, 4), (14.2, 20), (-14.2, 20)], 10.8, 18.5, 7.3, 179.3)
    slope([(-9.6, -2.5), (9.6, -2.5), (9.6, 4), (-9.6, 4)], 13.4, 18.5, 3.4, 359.3)
    slope([(-14.2, 9), (-9.6, 9), (-9.6, 13), (-14.2, 20)], 10.8, 13.2, 2, 269.3)
    slope([(14.2, 9), (9.6, 9), (9.6, 13), (14.2, 20)], 10.8, 13.2, 2, 89.3)
    mark = ['...#####...',
            '...#####...',
            '..#######..',
            '###########',
            '###########',
            '.#.#.#.#.#.',
            '.###.#.###.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########']
    # The front, from a little to the east of the approach.
    return {'o': [box(-38, 38, -32.5, 25)], 'p': p, 'v': 338, 'g': mark}
