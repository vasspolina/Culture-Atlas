"""Museo della Battaglia e di Anghiari, Piazza Mameli 1-2, Anghiari: Palazzo del Marzocco, a plastered town palace at the head of a row, four storeys
and four windows wide to the square, under one tiled roof with a hip at its free north end.

Measured, from Tuscany's open data: the plan (building survey, 2008) and the roof (1 m surface model, 2021). Heights count from the square, 414.8 m
above the sea: eaves 14.1 on the square, 14.3 at the north end and 13.8 behind, ridge 16.2. The hill climbs behind, so the back stands less clear.
Photographs seen: the front straight on and from both sides, with the north corner (alamy.it, viaggieritratti.it, finestresullarte.info, exibart.com).
Which building: OpenStreetMap names Palazzo del Marzocco and the museum here; the grey house to its right in the photographs is the next one.
Estimated: the reach of the eaves, 0.6 m. A lower addition at the back is left out: no source says it is the museum's.

Frame: h.site(208, 43.540827, 12.056415): `along` runs south-south-west on the front, `out` towards the square; the front stands at out = 0.1.
"""


def draw(h):
    s = h.site(208, 43.540827, 12.056415)

    def lean(pts, low, falls):
        q = h.part(s.ring(pts), low - .1, 16.2, 16.2 - low, 'skillion')
        q[5] = falls
        return q
    walls = s.ring([(-7.9, .1), (3.4, .1), (3, -15.4), (-9.7, -15.3)])
    return {
        'o': [walls],
        'p': [h.part(walls, 0, 14),
              lean([(-8.5, .8), (3.4, .8), (3.2, -8.5), (-2.6, -8.5)], 14, 298),
              lean([(-10.3, -15.9), (-2.6, -8.5), (3.2, -8.5), (3, -15.9)], 13.8, 118),
              lean([(-8.5, .8), (-2.6, -8.5), (-10.3, -15.9)], 14.1, 34)],
        'v': 142,
        'g': ['###########',
              '#.#..#..#.#',
              '#.........#',
              '#.#..#..#.#',
              '#.#..#..#.#',
              '#.........#',
              '#.#..#..#.#',
              '#.#..#..#.#',
              '#....##.###',
              '###..##.###',
              '#....##.###'],
    }
