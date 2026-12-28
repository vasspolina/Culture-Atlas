"""The Walther Collection, Reichenauer Straße 21, Burlafingen (Neu-Ulm): four houses on one lawn in a street of family houses. The White
Box (Braunger Wörtz, Ulm) is a plain white block; the Black House a hipped bungalow with a glass annex; the Green House a gabled
house grown over with ivy; the fourth, gabled, holds the office, the library and a flat (walthercollection.com, baunetzwissen.de).

Measured: plans and roof planes, Bavaria's open LoD2 building model, which agrees with the state aerial (OpenStreetMap's outlines lie 5
to 8 m to the north-west); heights checked on the state's 0.2 m surface model less its terrain: White Box 8.3 m, Black House
eaves 4 and ridge 6.4, Green House eaves 6.5 and ridge 9.6, office house eaves 7.2 and ridge 11.1, glass annex about 3.
Seen: the White Box and the Black House from the west and from a drone, the Green House's street gable, all on the collection's site.
Not seen in a photograph from the ground: the office house. The large gallery under the lawn does not show. The chimney is left out.

`along` runs east, `out` runs south.
"""
import math


def draw(h):
    B, G = 90, 0.8     # G: the lawn on the model's scale
    s = h.site(B, 48.414, 10.0649)
    r, part = s.ring, h.part

    def face(*pts):
        """One roof plane from its corners (along, out, height above sea level less the state model's zero)."""
        nx = ny = nz = 0
        for (x, y, z), (X, Y, Z) in zip(pts, pts[1:] + pts[:1]):
            nx, ny, nz = nx + (y - Y) * (z + Z), ny + (z - Z) * (x + X), nz + (x - X) * (y + Y)
        if nz < 0:
            nx, ny = -nx, -ny
        lo, hi = min(p[2] for p in pts) - G, max(p[2] for p in pts) - G
        q = part(r([p[:2] for p in pts]), round(lo, 1), round(hi, 1), round(round(hi, 1) - round(lo, 1), 1), "skillion")
        q[5] = round(B + math.degrees(math.atan2(ny, nx))) % 360
        return q

    white = [(-6.8, 2.7), (0.7, -3.5), (10.7, 8.5), (3.2, 14.7)]
    p = [part(r(white), 0, 8.3)]

    # the Black House
    N, E, W = (-11.1, 13.7), (-2.4, 24.1), (-20.5, 21.7)
    S1, S2, S3 = (-14.1, 29.1), (-12.3, 27.6), (-9.8, 30.5)      # the glass annex takes the south corner
    e, t = 4.8, 7.2
    a, b, c = (-11.7, 20.6, t), (-13.8, 22.4, t), (-9.0, 23.8, t)
    z = lambda q: q + (e,)
    p += [part(r([N, E, S3, S2, S1, W]), 0, e - G),
          face(z(N), a, b, z(W)), face(z(N), z(E), c, a), face(z(W), b, z(S1)),
          face(z(E), z(S3), c), face(b, a, z(S2), z(S1)), face(a, c, z(S3), z(S2)),
          part(r([S1, S2, S3, (-7.9, 28.9), (-7.3, 29.5), (-11.1, 32.8)]), 0, 3.0)]

    def house(ring, m, k, eave, ridge):
        """A gabled house: corners in order, m and k the feet of its ridge on the first and third sides."""
        q = [x + (eave,) for x in ring]
        return [part(r(ring), 0, eave - G), face(q[0], m + (ridge,), k + (ridge,), q[3]), face(m + (ridge,), q[1], q[2], k + (ridge,))]

    green = [(12.8, 25.4), (18.3, 31.9), (25.7, 25.8), (20.2, 19.2)]
    p += house(green, (15.5, 28.7), (23.0, 22.5), 7.3, 10.4)
    p += [part(r([(11.9, 24.3), (15.5, 21.2), (16.5, 22.4), (12.8, 25.4)]), 0, 3.0)]
    office = [(-39.5, 24.3), (-32.4, 18.4), (-24.7, 27.6), (-31.7, 33.5)]
    p += house(office, (-36.0, 21.4), (-28.2, 30.6), 8.0, 11.9)
    mark = ['.######....',
            '.######....',
            '.#.####....',
            '.######....',
            '.######..#.',
            '.######.###',
            '.######.###',
            '.##...#.###',
            '.##...#.###',
            '.######.###']
    # From the west, across the lawn: the White Box with the Black House beside it.
    return {'o': [r(white), r([N, E, (-7.9, 28.9), (-7.3, 29.5), (-11.1, 32.8), S1, W]), r(green), r(office)], 'p': p, 'v': 105, 'g': mark}
