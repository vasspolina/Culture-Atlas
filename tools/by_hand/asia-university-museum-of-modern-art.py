"""Asia University Museum of Modern Art, Wufeng, Taichung (Tadao Ando, opened 24 October 2013).

Three storeys, each an equilateral triangle of glass about 56 m on a side, each slid sideways from the one below. The top
one stands on tall concrete walls and leaves a deep open porch towards the lawn; a triangular well is cut through it.
From the museum's site (architect, date, the scheme), an aerial view on filmtaichung.org.tw and the museum's photographs
on designboom.com, from the south-west, west, north-west and south-east. The triangles follow OpenStreetMap's outline and parts,
which agree with the photographs; Esri's satellite picture shows the roof leaning about 8 m to the north-east of its foot.
No height is published: 5.5 m a storey, 17 m in all, is measured against the 56 m side in a square-on photograph. The
length and place of the concrete walls are read from the same pictures. The outer edges of the roofs, which reach out about a metre, are
not drawn apart. The long wall beside the path is part of the design.
`along` runs east, `out` runs south.
"""
import math


def draw(h):
    s = h.site(90, 24.04708333, 120.68819444)
    p = []
    NE, W, S = (9.2, -20.6), (-41.9, 1.2), (2.3, 34.8)            # the top storey
    wne, ww, ws = (-3.6, -4.0), (-20.9, 4.5), (-6.2, 16.0)        # its well
    first = [(-41.9, -5.3), (9.3, -27.0), (2.3, 28.3)]
    second = [(17.8, -31.6), (-38.9, -7.8), (10.4, 25.7)]

    def tri(pts, base, top):
        p.append(h.part(s.ring(pts), base, top))

    def wall(a, b, d0, d1, inset, thick, base, top):
        """A wall along the side a-b, from d0 to d1 metres from a, set in towards the middle of the roof."""
        n = math.hypot(b[0] - a[0], b[1] - a[1])
        u = ((b[0] - a[0]) / n, (b[1] - a[1]) / n)
        v = (-u[1], u[0])
        c = (sum(q[0] for q in (NE, W, S)) / 3 - a[0], sum(q[1] for q in (NE, W, S)) / 3 - a[1])
        if v[0] * c[0] + v[1] * c[1] < 0:
            v = (-v[0], -v[1])
        tri([(a[0] + u[0] * d + v[0] * i, a[1] + u[1] * d + v[1] * i)
             for d, i in ((d0, inset), (d1, inset), (d1, inset + thick), (d0, inset + thick))], base, top)

    tri(first, 0, 5.5)
    tri(second, 5.5, 11)
    tri([W, S, ws, ww], 11, 17)
    tri([S, NE, wne, ws], 11, 17)
    tri([NE, W, ww, wne], 11, 17)
    # The concrete walls under the top storey, at its two corners on the lawn.
    wall(W, S, 3, 9.8, 0.9, 1.0, 0, 11)
    wall(S, W, 3, 9.8, 0.9, 1.0, 0, 11)
    wall(W, NE, 6, 11, 0.9, 1.0, 5.5, 11)
    wall(S, NE, 6, 11, 0.9, 1.0, 5.5, 11)
    # The post under the east corner of the middle storey.
    p.append(h.part(s.box(9.0, 9.9, 20.4, 21.3), 0, 5.5))
    # The long wall beside the path.
    tri([(-24.6, 8.4), (-55.6, 20.3), (-55.3, 21.2), (-24.2, 9.3)], 0, 3)
    o = s.ring([(17.8, -31.6), (-38.9, -7.8), (-38, -6.9), (-41.9, -5.3), (-38, -2.3), (-34.5, -2), W, S, (3.4, 26), (10.4, 25.7)])
    mark = ['###########',
            '#.#.#.#.#.#',
            '##.#.#.#.##',
            '###########',
            '.##.....##.',
            '.##.....##.',
            '.#########.',
            '.##.#.#.##.',
            '.###.#.###.']
    return {'o': [o], 'p': p, 'v': 50, 'g': mark}
