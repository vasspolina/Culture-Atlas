"""MuNDA, Museo Nazionale d'Abruzzo, in the Castello Cinquecentesco (Forte Spagnolo), L'Aquila: a square fort with a pointed bastion at each corner,
a court in the middle, tiled ranges round it behind the wall walk, and the taller entrance range on the bridge side.

Measured: the whole plan, bastions and court included, from the Abruzzo region's 1:5,000 survey, checked on its aerials of 2018-19 and 2022
(OpenStreetMap has no outline here). The survey's levels: wall top 751.0 m above sea, bridge and street 736.3, foot of the wall in the ditch 724.2.
Zero is the street, so the walls stand 14.7 m; the 12 m of wall below the street, in the ditch, cannot be shown on a flat map.
From the shadows in the 2018-19 aerial, scaled on the wall's measured height, good to about 1 m: the eaves on the court 18.4, the eaves of the entrance
range 19.2. Estimated: the slopes of the roofs, the thick parapets of the bastions (15.8), the attic wall behind the walk.
Left out: the ditch, the bridge over it, the tower crane and works seen in some pictures.

`along` runs south-east (bearing 131) to the entrance range and the bridge, `out` south-west.
"""
import math


def draw(h):
    B = 131
    s = h.site(B, 42.354007, 13.404775)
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

    # the bastions as surveyed, each from one end of a curtain wall to the start of the next: east, north, west, south
    e = [(47.8, -22.6), (48.9, -21.3), (50.9, -20.9), (52.5, -21.1), (53.3, -22), (55.4, -20.1), (57.4, -20.1), (59.1, -20.5), (60.6, -22.2), (66.4, -54.4),
         (34.3, -48.9), (32.4, -47), (31.9, -45.1), (33.2, -41.4), (32.8, -39.6), (34.6, -36.5)]
    n = [(-29.9, -36.9), (-28.5, -39), (-28.6, -42.2), (-28.8, -43.4), (-27.8, -45.5), (-27.8, -47.8), (-29.2, -49.6), (-61.8, -55.5), (-56.3, -23.1), (-54.9, -21.9),
         (-53, -21.5), (-49.5, -23.1), (-47.2, -22.2), (-44.7, -22.5), (-43.2, -23.4)]
    w = [(-43.7, 39.3), (-45.7, 38.5), (-48.3, 38.5), (-49.6, 39.9), (-51, 38.5), (-52.6, 38), (-54.2, 38.4), (-55.4, 39.9), (-61.2, 75.5), (-25.3, 65.7),
         (-23.9, 62.7), (-25.9, 59.5), (-24.5, 57.5), (-25.1, 55)]
    u = [(30.4, 55), (27.7, 56), (28.4, 59.4), (29.4, 60), (27.4, 62.2), (27.5, 64.6), (28.6, 66.3), (64.3, 76.5), (58.9, 40.8), (57.4, 39.9), (55.8, 39.7),
         (53, 40.6), (50.9, 39.6), (48.7, 39.9), (47.7, 40.3)]
    court = [(-25.5, -19.3), (22.9, -19.3), (22.9, 30.5), (-25.5, 30.5)]
    out = e + n + w + u
    W, C, X = 14.7, 18.4, 16.6                                       # wall walk; eaves on the court; eaves towards the walk
    fort = part(r(out), 0, W)
    fort[0].append(r(court))
    p = [fort]
    # thick parapets round the bastions
    for own, inner in ((e, [(49, -30), (56, -30), (59, -47), (38, -44), (38, -40), (48, -39)]),
                       (n, [(-36, -37), (-35, -45), (-54, -49), (-50, -31), (-43, -30)]),
                       (w, [(-43, 45), (-50, 45), (-53, 64), (-32, 59), (-31, 54)]),
                       (u, [(35, 54), (35, 58), (57, 65), (54, 46), (48, 47), (48, 51)])):
        p.append(part(r(own + inner), W, 15.8))
    # the three lower ranges: walls, then a roof with its ridge along the middle
    p += [part(b(-38.5, -25.5, -30.5, 31), W, X), part(b(-25.5, 23, -31, -19.3), W, X), part(b(-27.5, 23, 30.5, 45), W, X)]
    R = 20.2
    p += [part(b(-32.4, -25.5, -19.3, 30.5), X, C), part(b(-25.5, 23, -25.4, -19.3), X, C), part(b(-25.5, 23, 30.5, 37.5), X, C)]
    p += [face((-38.5, -30.5, X), (-38.5, 31, X), (-32, 31, R), (-32, -25.2, R)), face((-32, -25.2, R), (-32, 31, R), (-25.5, 31, C), (-25.5, -19.3, C)),
          face((-38.5, -31, X), (23, -31, X), (23, -25.2, R), (-32, -25.2, R)), face((-32, -25.2, R), (23, -25.2, R), (23, -19.3, C), (-25.5, -19.3, C)),
          face((-27.5, 45, X), (23, 45, X), (23, 37.6, R), (-27.5, 37.6, R)), face((-27.5, 37.6, R), (23, 37.6, R), (23, 30.5, C), (-27.5, 30.5, C))]
    # the entrance range, flush with the outer wall, hipped, turning the north corner
    E, T = 19.2, 23.6
    p += [part(b(22.9, 47.8, -36.8, 50), 0, E), part(b(18.3, 22.9, -36.8, -19.3), W, E)]
    p += [face((47.8, -36.8, E), (47.8, 50, E), (35.4, 37.6, T), (35.4, -26, T)), face((22.9, -19.3, E), (22.9, 50, E), (35.4, 37.6, T), (35.4, -26, T)),
          face((22.9, 50, E), (47.8, 50, E), (35.4, 37.6, T)), face((18.3, -36.8, E), (47.8, -36.8, E), (35.4, -28, T), (18.3, -28, T)),
          face((18.3, -28, T), (35.4, -28, T), (22.9, -19.3, E), (18.3, -19.3, E))]
    return {'o': [r(out)], 'p': p, 'v': 352,
            'g': ['...........',
                  '#.........#',
                  '###.....###',
                  '.#########.',
                  '.##.....##.',
                  '.##.....##.',
                  '.##.....##.',
                  '.#########.',
                  '###.....###',
                  '#.........#']}
