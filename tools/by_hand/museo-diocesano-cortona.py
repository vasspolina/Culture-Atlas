"""Museo Diocesano di Cortona, Piazza del Duomo 1, Cortona: the former church and brotherhood of the Gesu, across the square from the cathedral.
A long two-storey stone house with a hipped roof (the museum's entrance), a narrow gap closed by a carved doorway, and the gabled church beside it.
Built between 1498 and 1505, one church over another, with a stair by Pietro Berrettini of 1633 (cortona.ws).

Measured, from Tuscany's open data: the plan (building survey of 2006, which OpenStreetMap repeats as the church and the museum) and the roofs (2021
1 m surface model). Heights count from the square before the church, 489.0 m above the sea: house eaves 8.4 and top 11, church eaves 6.8 and ridge 9.
The surface model rounds off the church's ridge; 9 fits the eaves to ridge ratio (3 to 4) of the photographs.
Photographs seen: the fronts from the north and the east (piccoligrandimusei.it, cortonaeventi.it, alamy.com), many times.
Estimated: the doorway in the gap (4.5 m high, from its ratio to the church's eaves). The gap behind it falls to a stair below the square and is left open.
Not shown: the ground drops some 6 m behind the church, where the lower church has its own storey; the model stands on the level of the square.
Left out: the lower houses joined to the back of the house, which no source gives to the museum.

Frame: h.site(318.6, 43.27625, 11.98377): `along` runs north-west with the fronts, `out` north-east to the square; the fronts face `out`.
"""


def draw(h):
    s = h.site(318.6, 43.27625, 11.98377)

    def lean(ring, high, low, falls):
        q = h.part(s.ring(ring), 0, high, high - low, 'skillion')
        q[5] = falls
        return q
    A, B = (-4.7, 4.8), (-4.6, 3)      # the short ridge of the house
    a, b, c, d = (-13.4, 12.5), (3.7, 12.5), (3.9, 4.4), (-12.4, 1.9)
    return {
        'o': [s.ring([a, (15.1, 12.5), (14.9, -9.7), (5.6, -9.7), (5.7, 11.4), (3.7, 11.4), c, d])],
        'p': [
            lean([a, b, A], 11, 8.4, 48.6),
            lean([b, c, B, A], 11, 8.4, 318.6),
            lean([d, a, A, B], 11, 8.4, 138.6),
            lean([(5.7, 12.5), (10.4, 12.5), (10.25, -9.7), (5.6, -9.7)], 9, 6.8, 138.6),     # church
            lean([(10.4, 12.5), (15.1, 12.5), (14.9, -9.7), (10.25, -9.7)], 9, 6.8, 318.6),
            h.part(s.box(3.7, 5.7, 11.4, 12.4), 0, 4.5),                                       # doorway in the gap
        ],
        'v': 215,
        'g': ['.........#.',
              '######..###',
              '######.####',
              '#.#.##.####',
              '######.##.#',
              '##########.',
              '#.#.##.####',
              '##.######.#',
              '##.##.###.#'],
    }
