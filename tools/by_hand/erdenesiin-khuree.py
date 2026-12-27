"""Erdenesiin Khuree, Kharkhorin: a calligraphy and art centre made only of gers, opened to the public in July 2021.

Round white felt tents stand in a fenced meadow, joined by wooden paths: exhibition gers of several sizes around the
paths, and a row of seven small ones along the north-west fence. There is no other building.

The places and radii of 18 gers are OpenStreetMap's, checked against an Esri satellite picture, which shows a 19th in
the south-west corner (added, radius read from the picture). Photographs seen: the centre from above its gate, on its own
site, and the same view in snow. No height is published: each ger is drawn with a wall and a shallow cone in the
proportions of those photographs, about 0.45 of its width high for the small ones and a third for the largest. The gate,
the flags, the fence and the paths are left out.
`along` runs north and `out` east from the record's pin when drawn.
"""

GERS = [  # east, north, radius
    (-51.2, 44.9, 3.1), (-41.5, 48.9, 3.1), (-32.4, 52.6, 3.1), (-22.8, 56.2, 3.1), (-13.6, 59.8, 3.1), (-4.0, 63.4, 3.1),
    (6.2, 67.1, 3.1), (28.1, 46.5, 3.1), (7.0, 33.1, 3.1), (36.7, 14.3, 3.5), (31.2, -7.4, 3.1), (16.3, -27.6, 5.1),
    (-14.1, -32.3, 3.1), (-19.3, -21.9, 3.1), (-26.9, 7.7, 3.1), (-29.9, -8.9, 7.7), (-10.9, 19.8, 5.0), (-62.4, 9.6, 4.7),
    (-37.5, -53.0, 2.8)]


def draw(h):
    s = h.site(0, 47.196944, 102.835833)
    p = []
    for e, n, r in GERS:
        wall = 1.6 + 0.16 * (r - 3.1)
        top = wall + 0.36 * r
        p += [h.part(s.circle(n, e, r, 20), 0, round(wall, 2)),
              h.part(s.circle(n, e, r + 0.05, 20), round(wall, 2), round(top, 2), round(top - wall, 2), 'cone'),
              h.part(s.circle(n, e, 0.16 * r, 10), round(top - 0.3, 2), round(top + 0.12, 2))]
    mark = ['....###....',
            '..#######..',
            '.#########.',
            '###########',
            '###########',
            '#.#######.#',
            '###.....###',
            '#.#.###.#.#',
            '###.###.###',
            '###.###.###']
    return {'o': [s.circle(n, e, r, 20) for e, n, r in GERS], 'p': p, 'v': 250, 'g': mark}
