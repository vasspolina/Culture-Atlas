"""Kunstsammlungen Zwickau, Max-Pechstein-Museum (the former King Albert Museum), Lessingstrasse 1, Zwickau: a round stone hall under a
copper dome with a lantern, set forward on a round ground-floor storey with the entrance, between two long wings under hipped tiled roofs,
each closed by a low round bay; a lower range runs out behind.

Measured: plan and roof planes, Saxony's open LoD2 building model as served by basemap.de; heights above the street, the state's open surface
model read point by point (ridges 17.3 m, links 14.5, cornice of the hall 16.8, flat ring of the dome 22.2, lantern to about 34, rear range 10.3 and
13.5). Model, surface and outline agree to about 0.5 m; the state's aerial shows high parts about 2.5 m off.
Worked out from photographs of the front (foerderverein-kunstsammlungen-zwickau.de, whichmuseum.co.uk), within about 0.5 m: width of the drum and
stages of the lantern, entrance bay with its pediment.
Estimated: steps. The rear was seen only from above. Dormers, balustrades, urns, the figure over the door, the railing and the finial are left out.
In 2026 the building is closed for repair (OpenStreetMap).

`along` runs north-east with the front (bearing 62.1), `out` runs to Lessingstrasse.
"""
import math


def draw(h):
    B = 62.1
    s = h.site(B, 50.724904, 12.486995)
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

    def hip(a0, a1, o0, o1, eave, x0, x1, y0, y1, ridge):
        """The four planes over a rectangle, up to a ridge from (x0, y0) to (x1, y1)."""
        c = [(a0, o0, eave), (a1, o0, eave), (a1, o1, eave), (a0, o1, eave)]
        u, w = (x0, y0, ridge), (x1, y1, ridge)
        if y0 == y1:
            return [face(c[0], c[1], w, u), face(c[1], c[2], w), face(c[2], c[3], u, w), face(c[3], c[0], u)]
        return [face(c[0], c[1], u), face(c[1], c[2], w, u), face(c[2], c[3], w), face(c[3], c[0], u, w)]

    p = []
    # the two wings, their end bays, and the links to the round hall
    for a0, a1, x0, x1, e in ((-45.8, -11.8, -37.6, -20.0, -45.8), (11.8, 45.8, 20.1, 37.6, 45.8)):
        p += [part(b(a0 + 0.3, a1 - 0.3, -12.0, 6.2), 0, 9.6), part(b(a0, a1, -12.4, 6.6), 9.6, 10.1)]
        p += hip(a0, a1, -12.4, 6.6, 10.1, x0, x1, -2.8, -2.8, 17.3)
        d = 1 if e > 0 else -1
        p += [part(r([(e, -7.6)] + [(e + d * 3.3 * math.cos(math.radians(t)), -2.7 + 4.9 * math.sin(math.radians(t))) for t in range(-75, 76, 15)]
                     + [(e, 2.2)]), 0, 10.3)]
    p += [part(b(-11.8, 11.8, -12.0, 1.3), 0, 10.0)]
    for d in (-1, 1):
        p += [face((d * 4, 1.4, 10.0), (d * 11.8, 1.4, 10.0), (d * 16.9, -4.9, 14.5), (d * 4, -4.9, 14.5)),
              face((d * 4, -12.2, 10.0), (d * 11.8, -12.2, 10.0), (d * 16.9, -4.9, 14.5), (d * 4, -4.9, 14.5))]
    # the round ground floor with the entrance and its steps
    p += [part(b(-11.8, 11.8, 1.0, 5.2), 0, 5.4),
          part(s.circle(0.1, -0.2, 10.3), 0, 5.4),
          part(b(-3.7, 3.9, 6.0, 10.7), 0, 5.4)]
    p += [face((-3.9, 10.9, 5.4), (0.1, 10.9, 6.9), (0.1, 6.5, 6.9), (-3.9, 6.5, 5.4)),
          face((4.1, 10.9, 5.4), (0.1, 10.9, 6.9), (0.1, 6.5, 6.9), (4.1, 6.5, 5.4)),
          part(b(-4.4, 4.6, 9.0, 12.4), 0, 0.5), part(b(-4.0, 4.2, 9.0, 11.6), 0.5, 1.0)]
    # the hall: drum, cornice, copper skirt, flat ring, lantern
    c = (0.1, -2.8)
    p += [part(s.circle(*c, 8.9), 0, 16.1), part(s.circle(*c, 9.5), 16.1, 16.8)]
    for rad, z0, z1 in ((8.9, 16.8, 17.4), (8.3, 17.4, 18.1), (7.7, 18.1, 18.9), (7.2, 18.9, 19.8), (6.8, 19.8, 20.8), (6.4, 20.8, 22.2)):
        p.append(part(s.circle(*c, rad), z0, z1))
    p += [part(s.circle(*c, 2.8, 8), 22.2, 26.7),
          part(s.circle(*c, 3.1, 8), 26.7, 27.1), part(s.circle(*c, 2.5, 8), 27.1, 27.9), part(s.circle(*c, 1.9, 8), 27.9, 30.2),
          part(s.circle(*c, 2.1, 8), 30.2, 30.6), part(s.circle(*c, 1.8, 16), 30.6, 34.0, 3.4, 'dome')]
    # the range behind
    p += [part(b(-7.7, 7.7, -26.8, -12.0), 0, 6.3),
          face((-7.7, -12, 6.3), (-7.7, -26.8, 6.3), (0, -26.8, 10.3), (0, -12, 10.3)),
          face((7.7, -12, 6.3), (7.7, -26.8, 6.3), (0, -26.8, 10.3), (0, -12, 10.3)),
          part(b(-4.6, 5.3, -38.5, -26.8), 0, 11.0)]
    p += hip(-4.6, 5.3, -38.5, -26.8, 11.0, 0.35, 0.35, -34.5, -30.8, 13.6)
    for a0, a1 in ((-10.7, -4.6), (5.3, 10.3)):
        p += [part(b(a0, a1, -38.0, -26.8), 0, 5.4),
              face((a0, -26.8, 5.4), (a1, -26.8, 5.4), (a1, -32.4, 7.8), (a0, -32.4, 7.8)),
              face((a0, -38.0, 5.4), (a1, -38.0, 5.4), (a1, -32.4, 7.8), (a0, -32.4, 7.8))]
    p.append(part(s.circle(0.35, -38.4, 3.5), 0, 6.0))
    mark = ['.....#.....',
            '.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '...#.#.#...',
            '...#.#.#...',
            '####.#.####',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####']
    o = [(-45.8, 6.6), (-11.8, 6.6), (-11.8, 5.2), (-9.0, 5.0), (-7.2, 7.4), (-3.7, 9.6), (-3.7, 10.7), (3.9, 10.7), (3.9, 9.6), (7.4, 7.4), (9.2, 5.0),
         (11.8, 5.2), (11.8, 6.6), (45.8, 6.6), (45.8, 2.2), (48.5, 0.0), (49.1, -2.7), (48.5, -5.4), (45.8, -7.6), (45.8, -12.4), (7.7, -12.4),
         (7.7, -26.8), (10.3, -26.8), (10.3, -38.0), (5.3, -38.5), (3.8, -38.5), (2.8, -40.9), (0.35, -41.9), (-2.1, -40.9), (-3.1, -38.5),
         (-4.6, -38.5), (-10.7, -38.0), (-10.7, -26.8), (-7.7, -26.8), (-7.7, -12.4), (-45.8, -12.4), (-45.8, -7.6), (-48.5, -5.4), (-49.1, -2.7),
         (-48.5, 0.0), (-45.8, 2.2)]
    # The front, a little from the left.
    return {'o': [r(o)], 'p': p, 'v': 345, 'g': mark}
