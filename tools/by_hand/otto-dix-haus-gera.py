"""Otto-Dix-Haus, Mohrenplatz 4, Gera: the painter's birthplace, a plastered two-storey house under a tiled mansard roof with a gabled bay in the
middle of its front, and the wing at the street corner on its left, under the same kind of roof, with the glazed entrance porch.

Measured: plan and highest roof (11.4 m above its lowest ground), Thuringia's open LoD2 building model as served by basemap.de, which agrees with the
state's 20 cm aerial to about 0.5 m; ridges, hip and the low-pitched metal roof at the back are placed from the aerial.
Worked out from a frontal photograph (thueringer-staedte.de) and one from above (mdr.de), within about 0.5 m: eaves 5.7 m, break of the roof 8.5, bay 8.6 to 10.6, its place
and width, porch 3.9.
Estimated: levels at the back, seen only from above. The model shows plain roofs without the break. Dormers and chimneys are left out.

The record's pin stands in the square, about 20 m south of the house. `along` runs east with the front (bearing 88), `out` runs to the square.
"""
import math


def draw(h):
    B = 88
    s = h.site(B, 50.88238, 12.06423)
    r, b, part = s.ring, s.box, h.part

    def face(*pts):
        """One roof plane from its corners (along, out, height)."""
        nx = ny = nz = 0
        for (x, y, z), (X, Y, Z) in zip(pts, pts[1:] + pts[:1]):
            nx, ny, nz = nx + (y - Y) * (z + Z), ny + (z - Z) * (x + X), nz + (x - X) * (y + Y)
        if nz < 0:
            nx, ny = -nx, -ny
        lo, hi = min(p[2] for p in pts), max(p[2] for p in pts)
        q = part(r([p[:2] for p in pts]), lo, hi, round(hi - lo, 2), 'skillion')
        q[5] = round(B + math.degrees(math.atan2(ny, nx))) % 360
        return q

    E, K, R = 5.7, 8.5, 11.2            # eaves, break of the roof, ridge
    back = [(2.5, -12.2), (2.3, -8.2), (8.4, -7.0), (5.4, -0.2), (9.4, -0.3)]
    walls = [(-9.8, 6.7), (-9.8, -12.3)] + back + [(9.4, 6.9)]
    p = [part(r(walls), 0, E),
         part(r([(-9.0, 6.0), (-9.0, -12.3)] + back + [(9.4, 6.2)]), E, K)]
    # the steep lower slopes, then the upper ones
    p += [face((-10.1, 7.0, E), (-10.1, -12.3, E), (-9.0, -12.3, K), (-9.0, 6.0, K)),
          face((-10.1, 7.0, E), (9.5, 7.2, E), (9.5, 6.2, K), (-9.0, 6.0, K)),
          face((-9.0, 6.0, K), (-9.0, -12.3, K), (-4.4, -12.3, R), (-4.4, 3.5, R)),
          face((-9.0, 6.0, K), (9.5, 6.2, K), (9.5, 3.5, R), (-4.4, 3.5, R)),
          face((-4.4, -12.2, R), (2.5, -12.2, 10.03), (2.3, -8.2, 10.07), (8.4, -7.0, 9.04), (5.2, 1.3, 9.58), (-4.4, 3.5, R)),
          face((-4.4, 3.5, R), (9.5, 3.5, R), (9.5, -0.3, 8.5), (5.2, -0.3, 8.5), (5.2, 1.3, 9.62))]
    # the gabled bay
    p += [part(b(-0.6, 5.6, 3.8, 7.1), 0, 8.6),
          face((-0.9, 7.4, 8.6), (2.5, 7.4, 10.6), (2.5, 3.8, 10.6), (-0.9, 3.8, 8.6)),
          face((5.9, 7.4, 8.6), (2.5, 7.4, 10.6), (2.5, 3.8, 10.6), (5.9, 3.8, 8.6))]
    # the entrance porch
    p += [part(b(-8.5, -5.6, 6.5, 7.8), 0, 2.8),
          part(b(-8.7, -5.4, 5.8, 8.0), 2.8, 3.9, 1.1, 'pyramidal')]
    mark = ['......#....',
            '######.####',
            '#####...###',
            '#.####.####',
            '#####.#.#.#',
            '###########',
            '#.#.##.#.##',
            '###########',
            '#..##.##.##',
            '#..##.##.##']
    # From the square, the side street on the left.
    return {'o': [r(walls)], 'p': p, 'v': 22, 'g': mark}
