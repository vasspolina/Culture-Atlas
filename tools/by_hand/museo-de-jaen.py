"""Museo de Jaen, paseo de la Estacion 29, Jaen: the main building planned in 1919 by Antonio Florez Urdapilleta, a square palace
of two tall storeys round a court, with a tower at each corner.

The towers rise a storey above the roof terrace and carry low hipped roofs on wide eaves. The court is covered by
a glass pyramid. Beside it stands the lower building in the museum's garden, on the same plot, under a pitched roof; it is
taken to be the temporary exhibitions building that sources mention, though none of them shows which one that is.

Sources: a photograph of the front (Audiala), the national aerial, lidar and cadastre, OpenStreetMap. Measured, above the garden terrace:
roof terrace 13.0 m, tower tops about 20, garden building's ridge 11.4; outlines. Estimated: tower eaves (17.8, from the photograph
and the lidar's edges), the height of the glass pyramid. Left out: the garden's retaining wall, which puts the front some 3 m above the
street, the two old stone portals set in the walls, and the long building at the back of the plot.

Frame: h.site(90) at 37.774661, -3.789212: `along` runs east, `out` south, in metres.
"""


def draw(h):
    s = h.site(90, 37.77466122, -3.78921239)
    P, r = h.part, s.ring
    court = [(-29.9, 51), (-16.4, 49.1), (-14.6, 62.4), (-28, 64.3)]
    hall = [(-40.1, 47.9), (-41, 40), (-35.2, 39.6), (-13.2, 37.4), (-5.5, 43.6), (-3, 65.1), (-9.7, 72.7), (-30.1, 75.4), (-37.5, 69.7)]
    block = P(r(hall), 0, 13)
    block[0].append(r(court))
    towers = [
        [(-43.6, 39.2), (-35.2, 38.2), (-34.1, 46.9), (-42.6, 48.2)],
        [(-13.4, 35.4), (-4.5, 34.3), (-3.4, 43.3), (-12.4, 44.3)],
        [(-9.7, 65.9), (-0.9, 64.8), (0.1, 73.9), (-8.6, 75)],
        [(-39.8, 70), (-30.9, 68.8), (-30, 77.5), (-38.9, 78.5)],
    ]
    p = [block, P(r(court), 0, 15.2, 2.2, 'pyramidal')]
    for t in towers:
        a, o = sum(q[0] for q in t) / 4, sum(q[1] for q in t) / 4
        p += [P(r(t), 0, 17.6), P(r([(a + (x - a) * 1.17, o + (y - o) * 1.17) for x, y in t]), 17.6, 20, 2.2, 'pyramidal')]
    annex = [(-42.3, 22.3), (-14.9, 18.9), (-13.6, 30.1), (-41, 33.3)]
    p.append(P(r(annex), 0, 11.4, 1.8, 'gabled'))
    o = [(-43.6, 39.2), (-35.2, 38.2), (-35, 39.8), (-13.2, 37.4), (-13.4, 35.4), (-4.5, 34.3), (-3.4, 43.3), (-5.5, 43.6), (-3, 65.1), (-0.9, 64.8),
         (0.1, 73.9), (-8.6, 75), (-8.7, 72.7), (-30.1, 75.4), (-30, 77.5), (-38.9, 78.5), (-39.8, 70), (-37.5, 69.7), (-40.1, 47.9), (-42.6, 48.2)]
    return {'o': [r(o), r(annex)], 'p': p, 'v': 263, 'g': [
        '####...####',
        '.##.....##.',
        '.#########.',
        '.##.#.#.##.',
        '.#########.',
        '.###...###.',
        '.##.#.#.##.',
        '.###...###.',
        '.###...###.',
        '###########']}
