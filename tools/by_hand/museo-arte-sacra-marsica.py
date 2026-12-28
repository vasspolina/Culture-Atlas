"""Museo d'Arte Sacra della Marsica, in the Castello Piccolomini, Celano: a rectangular keep with a square battlemented tower at each corner and a court in
the middle, standing on a terrace inside its own ring of walls with round and D-shaped towers; an outer ward lies to the north-east.

Measured: the plan of keep, court and ring, and the heights, from the Abruzzo region's 1:5,000 survey (OpenStreetMap has no outline here). Zero is
the street before the gate, 846 m above sea; the foot of the keep is at 855.4 (9.4 m), its eaves 16.6 m higher (26), its towers 22.8 m higher
(32.2). Tops of the ring: gate side 861.5 (15.5), ward 863.5 (17.5), west side 858 to 860 (13). The street falls about 5 m more on the west
and south, which a flat map cannot show. Checked on the region's aerial of 2018-19, whose picture of the keep leans about 5 m to the north-west.
Estimated: roof slopes, thickness of the ring walls, ground of the ward (set level with the terrace), height of the lower terraces to the south.
Left out: battlements, window frames, the ruined outworks along the street.

`along` runs east-south-east (bearing 110) to the gate, `out` south-south-west.
"""
import math


def draw(h):
    B = 110
    s = h.site(B, 42.0847, 13.5452)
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

    def wall(line, t, top):
        """A wall t thick to the right of a line of corners, mitred."""
        def shift(i):
            x, y = line[i]
            d = []
            for j in (i - 1, i):
                if 0 <= j < len(line) - 1:
                    (p, q), (P, Q) = line[j], line[j + 1]
                    n = math.hypot(P - p, Q - q)
                    d.append((-(Q - q) / n, (P - p) / n))
            nx, ny = sum(v[0] for v in d) / len(d), sum(v[1] for v in d) / len(d)
            k = t / max(nx * nx + ny * ny, .5)
            return x + nx * k, y + ny * k
        return part(r(line + [shift(i) for i in reversed(range(len(line)))]), 0, top)

    G, E, T = 9.4, 26.0, 32.2                      # terrace, eaves of the keep, its towers
    # the ring, clockwise from the postern tower on the north
    ward = [(6.6, -37.8), (17.2, -51.5), (24, -55.7), (36.9, -50.5), (39.3, -46.1), (44, -36.4), (45.5, -28.4), (38.2, -16)]
    gate = [(38.2, -16), (36.7, -11.9), (35.4, 1.2), (35.3, 6), (35.3, 23.1), (38.7, 24.5)]
    south = [(41, 31), (33.7, 33.8), (24.3, 38.8), (21.2, 43), (1.7, 43.1), (-1.8, 42.7), (-36, 32.2)]
    west = [(-39.6, 28.9), (-50.5, 14.7), (-52.9, 10.9), (-49, -4), (-42.7, -7.2), (-33.2, -10.5), (-35, -17.5), (-18.8, -27.4), (-1.4, -40)]
    ring = ward + gate[1:] + south + west
    court = [(-13.7, 1.6), (5.5, 1.6), (5.5, 10.3), (-13.7, 10.3)]
    p = [part(r(ward + gate[1:] + [(36, 28), (33.7, 33.8), (24.3, 38.8), (22.5, 34), (3, 33), (-25, 26), (-37, 31)] + west), 0, G),      # terrace
         part(r([(24.3, 38.8), (22.5, 34), (3, 33), (-25, 26), (-37, 31), (-36, 32.2), (-1.8, 42.7), (1.7, 43.1), (21.2, 43)]), 0, 4),
         wall(ward, 2, 17.5), wall(gate, 2.2, 15.5), wall([(35.5, 28), (33.7, 33.8), (24.3, 38.8)], 1.8, 12.5), wall(west[:4], 2, 13), wall(west[5:], 1.8, 14),
         wall([(6, -37), (12.6, -25.7), (17, -22.6)], 1.2, 10.4), wall([(38.7, 23), (42, 30)], 1.5, 8.8)]
    # towers of the ring: two round ones on the ward, one at each south corner, a D-shaped one on the west, the postern
    p += [part(s.circle(20.2, -54.8, 4.3, 24), 0, 17.6), part(s.circle(47, -31, 4.3, 24), 0, 17.6), part(s.circle(43.2, 33, 4.3, 24), 0, 9.8),
          part(s.circle(-39.6, 32, 4.3, 24), 0, 12.4),
          part(r([(-41, -4.6), (-49, -4), (-53.3, -8.2), (-53.8, -9.8), (-53, -12.4), (-50.7, -13.7), (-49.1, -13.5), (-44.2, -8.8)]), 0, 14.2),
          part(r([(-1.9, -40.8), (1.5, -43.2), (7, -37.4), (4.5, -33.9), (2.2, -36.3)]), 0, 13.9)]
    # the keep
    keep = part(b(-29, 21.2, -14.1, 24.4), G, E)
    keep[0].append(r(court))
    p.append(keep)
    p += [part(b(-30, -17.5, -14.9, -2.3), G, T), part(b(10, 22.6, -15.3, -1.6), G, T), part(b(-29.7, -17.4, 12.5, 25.2), G, T), part(b(10.2, 22.6, 12.7, 25.3), G, T)]
    # its roofs: a ridge round the court, falling to both sides
    R = 28.6
    x0, x1, y0, y1 = -29, 21.2, -14.1, 24.4
    a0, a1, c0, c1 = -21.5, 13.5, -6.2, 17.3
    p += [face((x0, y0, E), (x1, y0, E), (a1, c0, R), (a0, c0, R)), face((a0, c0, R), (a1, c0, R), (5.5, 1.6, E), (-13.7, 1.6, E)),
          face((x0, y1, E), (x1, y1, E), (a1, c1, R), (a0, c1, R)), face((a0, c1, R), (a1, c1, R), (5.5, 10.3, E), (-13.7, 10.3, E)),
          face((x0, y0, E), (x0, y1, E), (a0, c1, R), (a0, c0, R)), face((a0, c0, R), (a0, c1, R), (-13.7, 10.3, E), (-13.7, 1.6, E)),
          face((x1, y0, E), (x1, y1, E), (a1, c1, R), (a1, c0, R)), face((a1, c0, R), (a1, c1, R), (5.5, 10.3, E), (5.5, 1.6, E))]
    return {'o': [r(ring)], 'p': p, 'v': 312,
            'g': ['#.#.....#.#',
                  '###.....###',
                  '###########',
                  '###########',
                  '##.#.#.#.##',
                  '###########',
                  '###########',
                  '####...####',
                  '####...####']}
