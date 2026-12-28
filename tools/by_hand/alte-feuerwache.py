"""Alte Feuerwache, Mannheim: the fire station opened in 1912, a house for concerts and theatre since the conversion; the youth
theatre's studio stands in it too (OpenStreetMap), and the whole building is known by the one name.

A long hall under a kinked slate roof, with the arched gates of the engines toward the street, lies between two cross wings that
end in tall curved gables. The octagonal hose tower with its two-stage helm stands at the back of the southern wing.

Measured: outline (OpenStreetMap) and roof lines (Baden-Wuerttemberg's open 1 m lidar): hall eaves 10 m and ridge 18.4, wing
eaves 11, ridges 17.9, gables 18.7, tower wall 29.8 and helm 39.5. Seen in photographs: the street side, both ends, the tower
from the back. Estimated: the steps of the gables' curve, the waist of the helm.
Left out: dormers, the spire on the helm, the terrace, awnings and gates.

`along` runs south-south-west with the street front (bearing 210.4), `out` runs west-north-west to the street.
"""


def draw(h):
    B = 210.4
    s = h.site(B, 49.49553, 8.47413)
    b, r, part = s.box, s.ring, h.part

    def lean(pts, low, top, fall):
        q = part(r(pts), low, top, top - low, 'skillion')
        q[5] = round(fall % 360, 1)
        return q

    def turned(ring, base, top, roof, shape, fall):     # a ridged roof that falls to `fall` and the other way
        q = part(ring, base, top, roof, shape)
        q[5] = round(fall % 360, 1)
        return q

    N, S, W, E = B + 180, B, B + 90, B - 90      # falls to -along, +along, the street, the back
    p = [part(b(-21.2, 21.1, -7.2, 9.5), 0, 10.0),                                             # the hall
         lean([(-21.2, 9.5), (21.1, 9.5), (21.1, 7.6), (-21.2, 7.6)], 10.0, 14.6, W),
         lean([(-21.2, -7.2), (21.1, -7.2), (21.1, -5.3), (-21.2, -5.3)], 10.0, 14.6, E),
         turned(b(-22.6, 23, -5.3, 7.6), 10.0, 18.4, 3.8, 'gabled', W),
         # the northern wing, hipped at the back
         part(b(-32.3, -21.3, -13.5, 15), 0, 11.0),
         lean([(-32.3, -13.5), (-30.5, -11.7), (-30.5, 15), (-32.3, 15)], 11.0, 15.0, N),
         lean([(-21.3, -13.5), (-23.1, -11.7), (-23.1, 15), (-21.3, 15)], 11.0, 15.0, S),
         lean([(-32.3, -13.5), (-30.5, -11.7), (-23.1, -11.7), (-21.3, -13.5)], 11.0, 15.0, E),
         turned(b(-30.5, -23.1, -8, 15), 11.0, 17.9, 2.9, 'gabled', S),
         part(b(-30.5, -23.1, -11.7, -8), 11.0, 15.0),
         lean([(-30.5, -11.7), (-23.1, -11.7), (-26.8, -8)], 15.0, 17.9, E),
         lean([(-30.5, -11.7), (-26.8, -8), (-30.5, -8)], 15.0, 17.9, N),
         lean([(-23.1, -11.7), (-26.8, -8), (-23.1, -8)], 15.0, 17.9, S),
         part(b(-32.3, -21.3, 15, 16), 0, 12.4),                                                # its street gable
         part(b(-31.2, -22.4, 15, 16), 12.4, 14.4),
         turned(b(-30.6, -23.0, 15, 16), 14.4, 18.7, 4.0, 'round', S),
         # the southern wing
         part(b(21.1, 29.7, -9.2, 15), 0, 11.0),
         lean([(21.1, 0), (22.6, 0), (22.6, 15), (21.1, 15)], 11.0, 15.0, N),
         lean([(29.7, 0), (28.2, 0), (28.2, 15), (29.7, 15)], 11.0, 15.0, S),
         turned(b(22.6, 28.2, 0, 15), 11.0, 17.9, 2.9, 'gabled', S),
         part(b(21.1, 29.7, 15, 16), 0, 12.4),
         part(b(22.0, 28.8, 15, 16), 12.4, 14.4),
         turned(b(22.5, 28.3, 15, 16), 14.4, 18.7, 4.0, 'round', S)]
    # the tower: an octagon with its flats to the walls
    ca, co = 24.15, -3.85

    def octa(w):
        c = w * 0.4142
        return r([(ca - w, co - c), (ca - c, co - w), (ca + c, co - w), (ca + w, co - c), (ca + w, co + c), (ca + c, co + w), (ca - c, co + w), (ca - w, co + c)])
    p += [part(octa(4.55), 0, 29.8),
          part(octa(5.1), 29.8, 34.0, 4.0, 'mansard'),
          part(octa(3.1), 34.0, 35.6),
          part(octa(3.6), 35.6, 39.5, 3.8, 'dome')]
    o = [r([(-32.3, -13.5), (-21.3, -13.5), (-21.3, -7.2), (20.3, -7.2), (21.1, -9.2), (29.7, -9.2), (29.7, 16), (21.1, 16), (21.1, 9.5),
            (-21.3, 9.5), (-21.3, 16), (-32.3, 16)])]
    # Its mark: the curved gable, the long hall with its gates, and the tower.
    mark = ['........#..',
            '.......###.',
            '.......###.',
            '........#..',
            '.##....###.',
            '####...###.',
            '###########',
            '#.#########',
            '###########',
            '#.#.#.#.#.#',
            '###.#.#.###']
    # From across the street at the northern end, with the gable near and the tower behind.
    return {'o': o, 'p': p, 'v': 150, 'g': mark}
