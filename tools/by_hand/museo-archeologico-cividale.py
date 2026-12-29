"""Museo Archeologico Nazionale, Piazza Duomo 13, Cividale del Friuli: the Palazzo dei Provveditori Veneti, a long block of white and grey stone
closing the head of the square, open below in nine arches, under one low hipped roof.

Measured, from the region's open 1:5,000 map (building volumes with foot and eaves levels): the plan, and the eaves 16.9 m above the square; a front
photograph gives 16.8. The hips and the ridge are laid out from the region's 10 cm true orthophoto. The arches are measured on the same photograph.
Estimated: the ridge 5.2 m over the eaves (three photographs, by perspective) and the depth of the arcade.
Left out: the bell-cote on the front eaves, the lower house against the back, and the duomo, which touches the south corner. The ground falls away behind;
the drawing stands on the level of the square.

`along` runs south-south-east with the front (bearing 161.3), `out` west-south-west to the square.
"""


def draw(h):
    s = h.site(161.3, 46.09342, 13.43208)
    r, b, part = s.ring, s.box, h.part
    E, R = 16.9, 22.1

    def lean(ring, low, high, falls):
        q = part(r(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = falls % 360
        return q
    A, B = (-14.3, -1.5), (-3.4, -1.5)
    # the block behind the arcade, the wall over the arches, and the piers
    p = [part(r([(-26.2, -14.5), (8.9, -14.6), (8.9, 7.2), (-26.2, 7.2)]), 0, E),
         part(b(-26.2, 7.9, 7.2, 11.3), 6.8, E)]
    pitch, c0, w = 3.68, -9, 2.6
    at = [c0 + pitch * i for i in range(-4, 5)]
    edges = [-26.2] + [x for c in at for x in (c - w / 2, c + w / 2)] + [7.9]
    p += [part(b(round(edges[i], 2), round(edges[i + 1], 2), 10.1, 11.3), 0, 5.5) for i in range(0, 20, 2)]
    for i in range(0, 20, 2):      # the arches, in two steps
        l = edges[i] if i == 0 else edges[i] - .35
        q = edges[i + 1] if i == 18 else edges[i + 1] + .35
        p.append(part(b(round(l, 2), round(q, 2), 10.1, 11.3), 5.5, 6.3))
        l = edges[i] if i == 0 else edges[i] - .8
        q = edges[i + 1] if i == 18 else edges[i + 1] + .8
        p.append(part(b(round(l, 2), round(q, 2), 10.1, 11.3), 6.3, 6.8))
    # roof
    p += [lean([(-26.7, 11.8), (8.4, 11.8), B, A], E, R, 251.3), lean([(-26.7, -15), (9.4, -15), B, A], E, R, 71.3),
          lean([(-26.7, 11.8), A, (-26.7, -15)], E, R, 341.3), lean([(8.4, 11.8), B, (9.4, -15), (9.4, 8.4), (8.4, 8.4)], E, R, 161.3)]
    return {'o': [r([(-26.2, -14.5), (8.9, -14.6), (8.9, 8.4), (7.9, 8.4), (7.9, 11.3), (-26.2, 11.3)])], 'p': p, 'v': 71,
            'g': ['...........',
                  '..#######..',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '###########',
                  '#..#...#..#',
                  '#..#...#..#',
                  '#..#...#..#',
                  '#..#...#..#']}
