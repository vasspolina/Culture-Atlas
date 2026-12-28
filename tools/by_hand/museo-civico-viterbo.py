"""Museo Civico Luigi Rossi Danielli, Piazza Crispi, Viterbo: the former convent of Santa Maria della Verità, north of its church. A long two-storey
wing to the piazza, a taller stone wing with a gable to the north, and a square cloister with a pointed arcade below and an open timber loggia on
posts above, on all four sides. The church on the south, a separate building, is left out.

Measured: walls and roof lines from Esri's dated aerials (2022 to 2026), which show little lean; OpenStreetMap (way 414674136) gives the same west
front but sets the east wall 3 m too far out, so the aerials are followed there.
Worked out from photographs, within about 1 m, for no open height data was reachable: eaves on the piazza 11.5 m and the gate wall 7.3 m, scaled on
the church front beside them (13.9 m wide on the map); cloister wall 5.5 m and loggia eaves 7.9 m, scaled on its five bays a side.
Estimated: the roof slopes, the covered entrance behind the gate, thickness of piers.

`along` runs east (bearing 91), `out` south to the church; the front on the piazza is the west side.
"""
import math


def draw(h):
    B = 91
    s = h.site(B, 42.417398, 12.110979)
    r, b, part = s.ring, s.box, h.part

    def face(*pts):
        """One roof plane from its corners (along, out, height)."""
        nx = ny = nz = 0
        for (x, y, z), (X, Y, Z) in zip(pts, pts[1:] + pts[:1]):
            nx, ny, nz = nx + (y - Y) * (z + Z), ny + (z - Z) * (x + X), nz + (x - X) * (y + Y)
        if nz < 0:
            nx, ny = -nx, -ny
        lo, hi = min(p[2] for p in pts), max(p[2] for p in pts)
        q = part(r([p[:2] for p in pts]), round(lo, 2), round(hi, 2), round(hi - lo, 2), 'skillion')
        q[5] = round(B + math.degrees(math.atan2(ny, nx))) % 360
        return q

    c0, c1, d0, d1 = -6.6, 12.4, -6.0, 17.2      # the cloister garden
    w1, n1, E, S = -10.4, -9.4, 17.4, 22.4       # walls behind its walks; the church wall is at S
    P, L = 5.5, 7.9                              # cloister wall, loggia eaves
    # west wing on the piazza, and the north wing with its gable
    p = [part(r([(-22.6, n1), (w1, n1), (w1, 18.0), (-20.9, 18.0)]), 0, 10.8),
         part(r([(-22.6, n1), (-16.6, n1), (-16.0, 18.0), (-20.9, 18.0)]), 10.8, 11.5),
         part(b(-22.8, E, -19.2, n1), 0, 11.3)]
    p += [face((-23.0, -14.0, 11.5), (-21.2, 18.4, 11.5), (-15.6, 18.4, 13.3), (-16.6, -14.0, 13.3)),
          face((-16.6, -14.0, 13.3), (-15.6, 18.4, 13.3), (-10.0, 18.4, 10.8), (-10.0, -14.0, 10.8)),
          face((-23.0, -19.8, 11.5), (E + .3, -19.8, 11.5), (E + .3, -14.0, 13.9), (-23.0, -14.0, 13.9)),
          face((-23.0, -14.0, 13.9), (E + .3, -14.0, 13.9), (E + .3, -9.1, 11.3), (-23.0, -9.1, 11.3))]
    # outer wall of the east walk, and the upper floor of all four walks
    p.append(part(r([(E, n1), (E + .5, n1), (E + .4, -6.0), (15.6, 7.0), (13.9, S), (13.4, S), (15.1, 7.0)]), 0, 9.0))
    p.append(part(b(w1, 13.6, S - .3, S), 0, 9.2))
    fl = 4.9
    p += [part(b(w1, c0, n1, S), fl, 5.2), part(b(c0, c1, n1, d0), fl, 5.2), part(r([(c1, n1), (E, n1), (15.1, 7.0), (13.4, S), (c1, S)]), fl, 5.2),
          part(b(c0, c1, d1, S), fl, 5.2)]
    # roofs of the loggias, leaning on the walls behind
    x0, x1, y0, y1, H = c0 + .7, c1 - .7, d0 + .7, d1 - .7, 9.5
    p += [face((x0, y0, L), (x0, y1, L), (w1, S, H), (w1, n1, H)), face((x0, y0, L), (x1, y0, L), (E, n1, H), (w1, n1, H)),
          face((x1, y0, L), (x1, y1, L), (13.6, S, H - .6), (E, n1, H)), face((x0, y1, L), (x1, y1, L), (13.6, S, H), (w1, S, H))]
    # the cloister wall: a sill, the arches' opening, a wall above up to the loggia
    t = .6
    for lo, hi in ((0, .8), (3.3, P)):
        p += [part(b(c0 - t, c0, d0 - t, d1 + t), lo, hi), part(b(c1, c1 + t, d0 - t, d1 + t), lo, hi),
              part(b(c0, c1, d0 - t, d0), lo, hi), part(b(c0, c1, d1, d1 + t), lo, hi)]
    # five bays a side: buttresses, and a post on each
    A = [c0 + (c1 - c0) * i / 5 for i in range(6)]
    O = [d0 + (d1 - d0) * i / 5 for i in range(6)]
    at = [(a, o) for a in A for o in (d0 - .15, d1 + .15)] + [(a, o) for o in O[1:-1] for a in (c0 - .15, c1 + .15)]
    for a, o in at:
        p += [part(b(a - .45, a + .45, o - .45, o + .45), 0, P), part(b(a - .15, a + .15, o - .15, o + .15), P, L + .2)]
    # the gate between the wing and the church, and the way in behind it
    p += [part(b(-20.9, -20.0, 18.0, S + .6), 0, 7.3), part(b(-20.0, w1, 18.0, S), 0, 6.0)]
    mark = ['.#.........',
            '###........',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    o = [(-22.8, -19.2), (E, -19.2), (E + .4, -6.0), (15.6, 7.0), (13.9, S), (-20.9, S), (-20.9, 18.0)]
    # From the piazza, a little from the south.
    return {'o': [r(o)], 'p': p, 'v': 62, 'g': mark}
