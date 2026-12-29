"""Moerenuma Park, drawn as its Glass Pyramid: a glass cube and a great glass slope sharing one point, with a concrete wing.

Isamu Noguchi planned the park; the pyramid holds the Noguchi gallery and the park's offices (the park's own pages).
Plan from OpenStreetMap's outline, checked against the park's floor plans and the aerial of Japan's mapping agency: the slopes are
the south half of a pyramid on a 51 m square, and the cube, 18.6 m a side, stands under the same peak on the north. Measured:
highest point 23.3 m (Sapporo's 3D model, Project PLATEAU, 2020), which the slopes in the square-on photograph agree with; the
cube's walls then come to 14.7 m. Off the shadows on the aerial: the wing 13.2 m, at the peak's scale. Estimated: where the
wing's walls begin to lean, about 7 m. Left out: the rooms under the grass to the north, the stone wall and the cooling tower.
`along` runs east-north-east (bearing 62) from the middle of the outline, `out` runs south-south-east.
"""


def draw(h):
    s = h.site(62, 43.122537, 141.43074)
    top, wall, roof = 23.3, 14.7, 13.2
    peak = (7.8, -7)
    p = [
        [[s.ring([(-5.3, -7), (7.8, 6.1), (20.9, -7), (7.8, -20.1)])], 0, top, round(top - wall, 1), 'pyramidal', None, 0],
        # The two glass slopes, each a plane from the peak down to the ground.
        [[s.ring([peak, (-28.2, -7), (7.8, 29)])], 0, top, top, 'skillion', 197, 0],
        [[s.ring([peak, (7.8, 29), (26.8, 10), (12.2, 10), (8.2, 6.1)])], 0, top, top, 'skillion', 107, 0],
    ]
    # The wing: its south and east walls lean in towards the roof terrace.
    low = [(21.2, -7), (8.3, 6), (12.3, 10), (43, 10), (43, -7)]
    high = [(21.2, -7), (9.5, 4.8), (9.7, 5), (38, 5), (38, -7)]
    p.append(h.part(s.ring(low), 0, 7))
    n = 5
    for i in range(n):
        t = (i + 0.6) / n
        ring = [(a + (c - a) * t, o + (d - o) * t) for (a, o), (c, d) in zip(low, high)]
        p.append(h.part(s.ring(ring), round(7 + (roof - 7) * i / n, 2), round(7 + (roof - 7) * (i + 1) / n, 2)))
    o = [(-28.2, -7), (7.8, 29), (26.8, 10), (43, 10), (43, -7), (20.9, -7), (7.8, -20.1), (-5.3, -7)]
    mark = ['....#......',
            '...#.#.....',
            '..#.#.#....',
            '..##.#.#...',
            '.#..#.#.###',
            '.#.#.#.#.##',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [s.ring(o)], 'p': p, 'v': 345, 'g': mark}
