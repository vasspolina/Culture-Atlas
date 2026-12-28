"""The Orangery Museum in the palace park at Ulriksdal, Solna: a long, low stone-fronted orangery by Nicodemus Tessin the Younger
(end of the 1600s), since 1988 a museum of the Nationalmuseum's sculpture.

One storey, 93 m long: a taller entrance bay in the middle, two glazed galleries, two taller portals, and a lower room at each end. The front
wall rises above the roofs as a parapet; over the three taller parts it rises further and turns back along their sides.

Plan: OpenStreetMap's outline (way 5346618), which agrees with dated Esri aerials; the bays are measured on a photograph taken square to the front.
Heights: solved from four photographs together against the known length (sv.wikipedia.org, sfv.se, freedomtravel.se, stockholmmuseum.com),
good to about 0.4 m: parapet 6.0, the three taller fronts 7.6, ridge of the gallery roofs about 7.4.
Estimated: the lower roofs along the back of the galleries and those of the end rooms, which only the aerials show.
Simplified: the hips where the taller parts meet the gallery roofs. Left out: columns against the front, balusters, chimneys, skylights.

`along` runs east-north-east with the front, `out` runs towards the park; 0, 0 is 59.390556, 18.013611.
"""


def draw(h):
    s = h.site(80.6, 59.390556, 18.013611)
    P = h.part
    C = -5.8                                    # the middle of the front
    F, B = -1.1, -14.9                          # front and back walls
    W, T, K, M = 6.0, 7.6, 7.4, -9.0            # parapet, taller parapets, ridge, and where the ridge lies
    t = 0.5                                     # thickness of a parapet

    def slope(a, b, near, far, low, high, facing):
        q = P(s.box(a, b, min(near, far), max(near, far)), low, high, round(high - low, 2), 'skillion')
        q[5] = facing
        return q
    front, back = 170.6, 350.6
    p = []
    for k in (-1, 1):
        def x(a, b):
            return sorted((C + k * a, C + k * b))
        g, e, i = x(6.2, 29.0), x(37.2, 46.4), x(29.0, 37.2)
        p += [
            # A gallery: parapet, roof rising from it to the ridge, lower roof along the back.
            P(s.box(*g, M, F), 0, 5.7), P(s.box(*x(6.2, 30.7), F - t, F), 5.7, W), slope(*g, F - t, M, 5.7, K, front),
            P(s.box(*g, B, M), 0, 5.2), slope(*g, M, B, 5.2, 6.5, back),
            # A portal, its parapet turning back along the outer side.
            P(s.box(*i, B - 0.3, F), 0, 5.7), P(s.box(*x(30.7, 37.2), F - t, F + 0.5), 0, T), P(s.box(*x(37.2 - t, 37.2), B - 0.3, F), 5.7, T),
            slope(*x(29.0, 37.2 - t), F - t, M, 5.7, K, front), slope(*x(29.0, 37.2 - t), M, B - 0.3, 5.7, K, back),
            # The end room behind its parapet.
            P(s.box(*e, B, F), 0, 5.3), P(s.box(*e, F - t, F), 5.3, W), P(s.box(*x(46.4 - t, 46.4), B, F - t), 5.3, W)]
    m = (C - 6.2, C + 6.2)
    p += [P(s.box(*m, B - 0.3, F), 0, 5.7), P(s.box(*m, F - t, F + 0.5), 0, T),
          P(s.box(m[0], m[0] + t, M, F - t), 5.7, T), P(s.box(m[1] - t, m[1], M, F - t), 5.7, T),
          slope(m[0] + t, m[1] - t, F - t, M, 5.7, K, front), slope(*m, M, B - 0.3, 5.7, K, back)]
    o = [(C - 46.4, B), (C - 46.4, F)]
    for a, b in ((-37.2, -30.7), (-6.2, 6.2), (30.7, 37.2)):
        o += [(C + a, F), (C + a, F + 0.5), (C + b, F + 0.5), (C + b, F)]
    o += [(C + 46.4, F), (C + 46.4, B)]
    return {'o': [s.ring(o)], 'p': p, 'v': 10,
            'g': ['...........',
                  '.#..###..#.',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########']}
