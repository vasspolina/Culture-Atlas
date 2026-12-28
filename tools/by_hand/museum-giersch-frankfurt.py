"""Museum Giersch der Goethe-Universitaet, Schaumainkai 83, Frankfurt am Main: the Villa Holzmann of about 1910 on the river, two sandstone
storeys on a high base under a slate mansard roof, a round bay in the middle of the front that rises through the roof under a dome, a small
gabled porch at the side entrance; a flat-roofed storey was built into the back of the roof later (mggu.de, visitfrankfurt.travel).

Measured: plan and ridge line, Hesse's open LoD2 building model as served by basemap.de; heights of cornice, roof and dome, Hesse's open lidar; porch from the OpenStreetMap outline, which
agrees with the model to about 0.3 m. The model has one plain hipped roof, so the mansard is not in it.
Above the street: cornice 10.2 m, break of the mansard 13.3, ridge 16.9, dome 15.
Seen: the front and the porch side (Frankfurt's tourist board; an old photograph on mggu.de), the roof from above on dated aerials.
Estimated: height of the porch and of the terrace block behind the house; the
garden side was seen only from above. Dormers, chimneys, friezes and the fence are left out.

The record's pin stands on the next house, no. 81. `along` runs south-west with the front (bearing 227), `out` runs to the street and river.
"""
import math


def draw(h):
    B = 227
    s = h.site(B, 50.10135, 8.67027)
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

    C, K, R, F = 10.2, 13.3, 16.9, 15.8      # cornice, break of the mansard, ridge, flat roof at the back
    walls = [(-8.8, 6.6), (-8.8, -6.5), (-3.6, -6.5), (-2.6, -7.6), (2.9, -7.6), (3.9, -6.5), (8.2, -6.5), (8.2, 6.6)]
    p = [part(r(walls), 0, C - 0.5),
         part(b(-9.3, 8.7, -6.5, 7.1), C - 0.5, C),
         part(b(-8.4, -2.6, -10.1, -6.5), 0, 5.8)]
    # the steep lower slopes, with the attic inside them
    p += [face((-9.0, 6.8, C), (8.4, 6.8, C), (7.3, 5.6, K), (-7.9, 5.6, K)),
          face((-9.0, 6.8, C), (-7.9, 5.6, K), (-7.9, -6.5, K), (-9.0, -6.5, C)),
          face((8.4, 6.8, C), (8.4, -6.5, C), (7.3, -6.5, K), (7.3, 5.6, K)),
          part(b(-7.9, 7.3, -6.5, 5.6), C, K)]
    # the upper slopes: the front, and the sloping sides
    t = -7.9 + (F - K) / (R - K) * 3.8
    u = 7.3 - (F - K) / (R - K) * 3.9
    p += [face((-7.9, 5.6, K), (7.3, 5.6, K), (3.4, 0.0, R), (-4.1, 0.0, R)),
          face((-7.9, 5.6, K), (-4.1, 0.0, R), (t, -0.1, F), (t, -6.5, F), (-7.9, -6.5, K)),
          face((7.3, 5.6, K), (3.4, 0.0, R), (u, -0.1, F), (u, -6.5, F), (7.3, -6.5, K)),
          part(b(t, u, -6.5, 0.0), K, F),
          part(b(-8.8, t, -6.5, -3.2), C, 16.5)]
    # the round bay under its dome
    p += [part(s.circle(-0.1, 5.1, 3.4), 0, C - 0.5),
          part(s.circle(-0.1, 5.1, 3.9), C - 0.5, C),
          part(s.circle(-0.1, 5.1, 3.2), C, 13.0),
          part(s.circle(-0.1, 5.1, 3.5), 13.0, 13.3),
          part(s.circle(-0.1, 5.1, 3.3), 13.3, 15.0, 1.7, 'dome')]
    # the porch at the side entrance
    p += [part(b(-10.9, -10.5, -1.2, -0.8), 0, 3.5), part(b(-10.9, -10.5, 1.2, 1.6), 0, 3.5),
          [[b(-11.1, -8.8, -1.4, 1.8)], 3.5, 5.0, 0.9, 'gabled', None, 1]]
    mark = ['...#####...',
            '..#######..',
            '.###...###.',
            '.##.###.##.',
            '####.#.####',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########',
            '#.##.#.##.#',
            '###########']
    arc = [(-0.1 + 3.4 * math.cos(math.radians(d)), 5.1 + 3.4 * math.sin(math.radians(d))) for d in range(26, 155, 16)]
    o = r([(-8.8, 6.6), (-8.8, 1.6), (-10.9, 1.6), (-10.9, -1.2), (-8.8, -1.2), (-8.8, -6.5), (-8.4, -6.5), (-8.4, -10.1), (-2.6, -10.1),
           (-2.6, -7.6), (2.9, -7.6), (3.9, -6.5), (8.2, -6.5), (8.2, 6.6)] + arc)
    # From the river side, the porch on the left.
    return {'o': [o], 'p': p, 'v': 165, 'g': mark}
