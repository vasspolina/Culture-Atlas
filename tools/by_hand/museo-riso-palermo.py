"""Museo Riso, the regional museum of modern and contemporary art in Palazzo Belmonte Riso, Via Vittorio Emanuele 365, Palermo: the palace of the
Ventimiglia princes of Belmonte, finished in 1784, bombed in 1943 (a study by the university of Palermo says the back was destroyed) and restored by
the region since the 1990s. A three-storey front on Piazza Bologni, two wings behind it, and a court closed by an arcade under a terrace, with the
stumps of the ruined walls still standing on it.

Measured: outline of the front and wings, OpenStreetMap (the city's own map) and the Sicilian region's 1:10,000 map, which agree within about 2 m;
height of the cornice above the street (19.8 m) from the region's map, which gives a height to each corner, less its 2 m terrain model; roof lines, the
long east wing and the court from the region's 20 cm aerial of 2019, moved back by its lean (up to 5 m).
Worked out from photographs of the court, within about 1 m: the terrace at the level of the first floor (7.4 m), the arcades, the wall stumps.
Estimated: the rise of the roofs, the glazed stair at the end of the east wing.

`along` runs with the street (bearing 60), `out` runs to Piazza Bologni.
"""
import math


def draw(h):
    B = 60
    s = h.site(B, 38.11528, 13.36)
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

    E, R, T = 19.8, 22.8, 7.4
    # front block, with its arcade open to the court at the ground
    p = [part(r([(-25.4, 0.0), (2.0, 0.0), (2.0, 13.0), (-25.4, 12.2)]), 0, E),
         part(b(-17.0, -4.8, -5.4, 0.0), 6.2, E - 0.5)]
    p += [part(s.circle(a, -4.9, 0.4, 10), 0, 6.2) for a in (-16.4, -12.8, -9.0, -5.4)]
    # its roof: one long slope to the street, turned down at the east end; a lower slope to the court
    p += [face((-25.4, 12.2, E), (2.0, 13.0, E), (-5.0, 3.2, R), (-25.4, 3.2, R)),
          face((2.0, 13.0, E), (2.0, 3.2, E), (-5.0, 3.2, R)),
          part(b(-25.4, -17.0, 0.0, 3.2), E, 21.4),
          part(b(-17.0, 2.0, 0.0, 3.2), E, 20.6),
          face((-17.0, 3.2, 21.6), (-4.8, 3.2, 21.6), (-4.8, -5.4, E - 0.5), (-17.0, -5.4, E - 0.5))]
    # west wing, gabled to the garden
    p += [part(b(-25.6, -17.0, -10.6, 0.0), 0, E),
          face((-25.6, -10.6, E), (-25.6, 3.2, E), (-21.3, 3.2, 21.4), (-21.3, -10.6, 21.4)),
          face((-17.0, -10.6, E), (-17.0, 3.2, E), (-21.3, 3.2, 21.4), (-21.3, -10.6, 21.4))]
    # east wing, running far back, and the glazed stair at its end
    p += [part(r([(-4.8, 0.0), (2.0, 0.0), (1.4, -28.7), (-4.8, -28.7)]), 0, E),
          face((-4.8, 3.2, E), (-4.8, -28.7, E), (-1.6, -28.7, 21.2), (-1.4, 3.2, 21.2)),
          face((2.0, 3.2, E), (1.4, -28.7, E), (-1.6, -28.7, 21.2), (-1.4, 3.2, 21.2)),
          part(b(-4.4, 1.2, -36.0, -28.7), 0, 15.0)]
    # court: the west wall with its gallery, the far arcade under a terrace, the wall stumps on it
    p += [part(b(-17.6, -16.4, -29.5, -10.6), 0, T),
          part(b(-17.6, -4.4, -36.0, -29.5), 6.2, T), part(b(-17.6, -16.0, -36.0, -29.5), 0, 6.2), part(b(-5.6, -4.4, -36.0, -29.5), 0, 6.2)]
    p += [part(s.circle(a, o, 0.4, 10), 0, 6.2) for a in (-12.6, -9.0) for o in (-30.1, -35.4)]
    p += [part(b(a, a + 2.2, -31.0, -29.9), T, 10.6) for a in (-17.6, -13.6, -9.8, -6.6)]
    mark = ['...........',
            '###########',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########',
            '.#########.',
            '.#.#...#.#.',
            '.#.#...#.#.',
            '.###...###.']
    o = [(-25.4, 12.2), (2.0, 13.0), (2.0, 0.0), (1.4, -28.7), (1.2, -36.0), (-17.6, -36.0), (-17.6, -10.6), (-25.6, -10.6)]
    # The front, from the piazza.
    return {'o': [r(o)], 'p': p, 'v': 318, 'g': mark}
