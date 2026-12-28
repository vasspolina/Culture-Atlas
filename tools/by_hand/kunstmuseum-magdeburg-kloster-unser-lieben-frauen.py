"""Kunstmuseum Magdeburg Kloster Unser Lieben Frauen, Regierungsstrasse 4-6, Magdeburg: a Romanesque monastery. The church has a west front of a
gabled block between two round towers, a nave with lower aisles, a transept and a polygonal choir; north of it four ranges close the cloister,
with a round well house in the court, and a longer wing runs east.

Measured: plan, roof planes and heights, Saxony-Anhalt's open LoD2 building model as served by basemap.de, checked on the state's 20 cm aerial
(they agree to about 1 m): towers 36.6 and 47.9 m, west block 27.5 and 34.5, nave 15.3 and 21.9, west range 8.5 and 16.4, east wing 13.6 and 19.4.
All heights are counted from the church's lowest ground; the wall of the west range beside the towers, scaled from a photograph, agrees (8.3 m).
Worked out from the aerial and its shadows, within about 1 m: the well house (5.5 and 8.5 m).
The ground falls away to the east, so the east end of the wing stands taller than shown. The state's measured surface was
not to be had. Skylights, small dormers, the terrace awnings and most window detail are left out.

The record's pin stands on the forecourt, about 25 m north of the ranges. `along` runs with the church to its choir (bearing 106.5), `out` runs south.
"""
import math


def draw(h):
    B = 106.5
    s = h.site(B, 52.12721, 11.63717)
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

    def gable(a0, a1, o0, o1, eave, ridge, axis='a'):
        """Two slopes over a rectangle, the ridge along (a) or across (o)."""
        if axis == 'a':
            m = (o0 + o1) / 2
            return [face((a0, o, eave), (a1, o, eave), (a1, m, ridge), (a0, m, ridge)) for o in (o0, o1)]
        m = (a0 + a1) / 2
        return [face((a, o0, eave), (a, o1, eave), (m, o1, ridge), (m, o0, ridge)) for a in (a0, a1)]

    # the west front: gabled block between the round towers
    p = [part(b(-48.1, -37.5, 9.8, 20.4), 0, 27.5)] + gable(-48.1, -37.5, 9.8, 20.4, 27.5, 34.5)
    for c in ((-40.7, 8.3), (-41.0, 22.0)):
        p += [part(s.circle(*c, 3.3, 24), 0, 27.5), part(s.circle(*c, 3.0, 24), 27.5, 36.6), part(s.circle(*c, 3.2, 24), 36.6, 47.9, 11.3, 'cone')]
    # nave and aisles
    p += [part(b(-37.5, -4.9, 9.8, 20.4), 0, 15.3)] + gable(-37.5, 0.5, 9.8, 20.4, 15.3, 21.9)
    for o0, o1 in ((4.5, 9.8), (25.8, 20.4)):
        p += [part(b(-37.5, -4.9, min(o0, o1), max(o0, o1)), 0, 7.4), face((-37.5, o0, 7.4), (-4.9, o0, 7.4), (-4.9, o1, 10.0), (-37.5, o1, 10.0))]
    # transept, its small apse, and the choir with its buttresses
    p += [part(b(-4.9, 5.8, 1.6, 29.4), 0, 15.3)] + gable(-4.9, 5.8, 1.6, 29.4, 15.3, 21.9, 'o')
    p += [part(s.circle(5.6, 24.4, 1.9, 16), 0, 8.0), part(s.circle(5.6, 24.4, 2.1, 16), 8.0, 10.1, 2.1, 'cone')]
    end = [(14.2, 10.1), (15.9, 11.7), (17.0, 12.8), (17.9, 15.3), (16.9, 18.0), (15.4, 19.6), (14.2, 20.6)]
    p.append(part(r([(5.8, 10.1)] + end + [(5.8, 20.5)]), 0, 15.3))
    p += [face((0.5, 10.1, 15.3), (14.2, 10.1, 15.3), (14.2, 15.3, 21.9), (0.5, 15.3, 21.9)),
          face((0.5, 20.6, 15.3), (14.2, 20.6, 15.3), (14.2, 15.3, 21.9), (0.5, 15.3, 21.9))]
    p += [face((*u, 15.3), (*w, 15.3), (14.2, 15.3, 21.9)) for u, w in zip(end, end[1:])]
    for t in (-58, -20, 25, 62):
        c, d = math.cos(math.radians(t)), math.sin(math.radians(t))
        p.append(part(r([(14.0 + x * c - y * d, 15.4 + x * d + y * c) for x, y in ((3.4, -0.6), (5.3, -0.6), (5.3, 0.6), (3.4, 0.6))]), 0, 13.2))
    # low rooms in the corners between church and cloister
    p += [part(b(5.8, 19.9, 2.2, 10.1), 0, 6.6), face((5.8, 2.2, 8.7), (19.9, 2.4, 6.6), (19.9, 10.1, 6.6), (5.8, 10.1, 8.7)),
          part(b(-16.2, -4.6, 1.2, 4.4), 0, 8.6)]
    # the west and north ranges
    e, k = 8.5, 16.4
    p += [part(r([(-27.5, -42.1), (-4.4, -41.5), (-4.4, -27.4), (-14.1, -27.6), (-15.4, 0.7), (-29.2, 0.2)]), 0, e),
          face((-29.2, 0.2, e), (-27.5, -42.1, e), (-20.8, -34.8, k), (-22.3, 0.5, k)),
          face((-15.4, 0.7, e), (-14.1, -27.6, e), (-20.8, -34.8, k), (-22.3, 0.5, k)),
          face((-27.5, -42.1, e), (-4.4, -41.5, e), (-4.6, -34.6, k), (-20.8, -34.8, k)),
          face((-14.1, -27.6, e), (-4.6, -27.3, e), (-4.6, -34.6, k), (-20.8, -34.8, k)),
          part(r([(-4.4, -42.7), (29.2, -42.0), (28.8, -30.9), (20.0, -30.9), (19.9, -26.7), (-4.6, -27.3)]), 0, e),
          face((-4.6, -27.3, e), (28.8, -26.4, e), (28.8, -34.3, k), (-4.6, -34.9, k)),
          face((-4.5, -40.1, 15.2), (29.1, -39.4, 15.2), (28.8, -34.3, k), (-4.6, -34.9, k)),
          part(r([(-4.5, -40.1), (29.1, -39.4), (28.8, -34.3), (-4.6, -34.9)]), e, 15.2),
          face((-4.4, -42.7, 8.2), (29.2, -42.0, 8.2), (29.1, -39.4, 15.2), (-4.5, -40.1, 15.2))]
    p += [part(b(29.0, 41.0, -41.9, -30.7), 0, 8.2)] + gable(29.0, 41.0, -41.9, -30.7, 8.2, 17.1)
    # the south range along the church, and the well house in the court
    p += [part(r([(-15.2, -4.2), (14.8, -2.3), (14.6, 2.3), (-15.4, 0.9)]), 0, e),
          face((-15.2, -4.2, e), (14.8, -2.3, e), (17.2, 0.1, 11.4), (-17.8, -2.0, 11.4)),
          face((-15.4, 0.9, e), (14.6, 2.3, e), (17.2, 0.1, 11.4), (-17.8, -2.0, 11.4)),
          part(s.circle(12.6, -18.8, 2.6, 16), 0, 5.5), part(s.circle(12.6, -18.8, 2.7, 16), 5.5, 8.5, 3.0, 'cone')]
    # the east range and the wing running east from it
    f, g = 13.6, 19.4
    p += [part(r([(15.9, -26.7), (22.8, -26.7), (22.8, 2.5), (14.6, 2.3)]), 0, e),
          face((15.9, -26.9, e), (14.6, 2.3, e), (18.9, 2.5, f), (22.4, -8.1, 16.7), (23.3, -34.2, 16.7)),
          part(b(22.8, 26.8, -31.1, -8.1), 0, f), face((27.2, -31.0, f), (26.3, -8.1, f), (22.4, -8.1, 16.7), (23.3, -34.2, 16.7))]
    p += [part(r([(19.4, -8.1), (26.3, -11.8), (50.7, -10.8), (50.1, 3.7), (18.9, 2.5)]), 0, f),
          face((18.9, 2.5, f), (50.1, 3.7, f), (45.0, -3.8, g), (24.9, -4.7, g)),
          face((50.1, 3.7, f), (50.7, -10.8, f), (45.0, -3.8, g)),
          face((50.7, -10.8, f), (26.3, -11.8, f), (19.4, -12.1, f), (24.9, -4.7, g), (45.0, -3.8, g)),
          face((19.4, -12.1, f), (18.9, 2.5, f), (24.9, -4.7, g))]
    mark = ['.#.......#.',
            '.#.......#.',
            '###..#..###',
            '###.###.###',
            '#.#######.#',
            '###.#.#.###',
            '#.#######.#',
            '###########',
            '###########',
            '####...####',
            '####...####']
    o = [(-48.1, 9.8), (-44.0, 9.8), (-43.0, 5.9), (-40.7, 5.0), (-38.0, 6.2), (-37.5, 4.5), (-16.2, 4.4), (-16.2, 0.8), (-29.2, 0.2), (-27.5, -42.1), (-4.4, -42.7),
         (29.2, -42.0), (41.2, -41.8), (40.7, -30.5), (27.2, -31.0), (26.3, -11.8), (50.7, -10.8), (50.1, 3.7), (20.2, 2.6), (19.9, 10.1),
         (15.6, 10.5), (18.8, 13.5), (19.2, 17.5), (16.5, 21.0), (14.2, 20.6), (5.8, 20.5), (7.5, 24.4), (5.8, 26.5), (5.8, 29.4), (-4.9, 29.4), (-4.9, 25.8),
         (-38.5, 25.8), (-41.0, 25.3), (-43.5, 24.1), (-44.0, 20.4), (-48.1, 20.4)]
    court = [(-14.1, -27.6), (15.9, -26.7), (14.8, -2.3), (-15.2, -4.2)]
    # From the forecourt: the west range, and the towers behind it to the right.
    return {'o': [r(o), r(court)], 'p': p, 'v': 130, 'g': mark}
