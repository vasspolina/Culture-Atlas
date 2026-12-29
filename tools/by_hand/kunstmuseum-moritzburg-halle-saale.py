"""Kunstmuseum Moritzburg, Friedemann-Bach-Platz 5, Halle (Saale): a late-medieval castle round a court: the gate tower and low tiled ranges on
the town side, the steep-roofed chapel, round towers at three corners and a round bastion at the fourth, a half-timbered house with
gables; on the old walls of the north and west ranges lies a folded metal roof with raised rooflights, and a metal stair tower
stands at the south-west corner. The whole castle is drawn; the chapel in it is used by a parish.

Measured: plan, walls, every roof plane and the folds of the metal roof, Saxony-Anhalt's open LoD2 building model as served by basemap.de,
which agrees with the state's 20 cm aerial to about 0.5 m. Heights are above the foot of the walls in the moat: gate tower 33.7 m, chapel
ridge 37.4, rooflights 30.7 to 32.3, half-timbered house 29.6, west wall 22.9.
From the model's one building in the court: level of the court, 8.3 m. Level of the bridge about 7.2 m, its thickness is a guess.
Checked against air photographs from the south-east, south and north-west (gettyimages.com, luftbildsuche.de, alamy.com). The moat and the
raised terrace before the north-east bastion are ground and are not drawn; buttresses, small dormers and chimneys are left out.

`along` runs north-north-west with the town front (bearing 345), `out` runs east to the bridge.
"""
import math


def draw(h):
    B = 345
    s = h.site(B, 51.486505, 11.963714)
    r, b, part = s.ring, s.box, h.part
    p = []

    def flat(z, *pts, base=0):
        p.append(part(r(pts), base, z))

    def face(*pts):
        """One roof plane from its corners (along, out, height)."""
        nx = ny = nz = 0
        for (x, y, z), (X, Y, Z) in zip(pts, pts[1:] + pts[:1]):
            nx, ny, nz = nx + (y - Y) * (z + Z), ny + (z - Z) * (x + X), nz + (x - X) * (y + Y)
        if nz < 0:
            nx, ny = -nx, -ny
        lo, hi = min(q[2] for q in pts), max(q[2] for q in pts)
        q = part(r([c[:2] for c in pts]), lo, hi, round(hi - lo, 2), 'skillion')
        q[5] = round(B + math.degrees(math.atan2(ny, nx))) % 360
        p.append(q)

    def gable(e1, e2, b2, b1, front, back, ze, zr, base):
        """A gabled dormer: its four eave corners, the two ends of its ridge."""
        flat(ze, e1, e2, b2, b1, base=base)
        for e, k in ((e1, b1), (e2, b2)):
            face((*e, ze), (*front, zr), (*back, zr), (*k, ze))

    # the court, on its own level inside the walls, and the bridge to the gate
    flat(8.3, (21, 0), (21.6, 11), (0.9, 11.2), (-9.4, 18.4), (-35.7, 18.5), (-39.9, 15.1), (-38.9, 2.6), (-29.6, 3.5), (-28.4, -13),
         (-27.9, -20.6), (20, -31.3))
    p.append(part(b(-6.5, -1.3, 24.5, 49), 5.6, 7.2))

    # west and north ranges: old walls, then the metal roof
    flat(22.9, (-36.2, -38.1), (36.9, -54.9), (39.8, -0.4), (21.1, 0.3), (19.9, -31.3), (-33, -19.5))
    flat(24.9, (-36.2, -37.7), (36.2, -54.2), (38.8, -4.2), (21, -3.5), (19.9, -31.3), (-33, -19.5), base=22.9)
    flat(24.4, (39.4, -0.4), (21.1, 0.3), (21, -3.5), (38.8, -4.2), base=22.9)
    E, K = 24.9, 27.4
    face((30.4, -47.9, K), (-4.2, -39.8, K), (-5.3, -44.7, E), (36.2, -54.2, E))
    face((-36.2, -37.7, E), (-5.3, -44.7, E), (-4.2, -39.8, K))
    face((31, -37.9, K), (30.4, -47.9, K), (36.2, -54.2, E), (38.5, -9.8, E))
    face((19.9, -31.3, E), (-1, -26.6, E), (-1.9, -30.5, K), (31, -37.9, K))
    face((-1.9, -30.5, K), (-1, -26.6, E), (-33, -19.5, E))
    face((-33, -19.5, E), (-36.2, -37.7, E), (-4.3, -39.8, K), (-2.1, -30.5, K))
    face((28, -36, 27.1), (33, -30.4, 26.7), (38.5, -9.8, 25.3), (22.2, -9.1, 25.2))
    face((28, -36, 27.1), (19.9, -31.3, E), (22.2, -9.1, 25.2))
    flat(26.7, (31, -37.9), (33, -30.4), (28, -36), base=E)
    # the long ridge that rises towards the north-west corner
    T = 31.4
    face((30, -44.6, T), (31, -37.9, K), (8.1, -32.8, K), (20.8, -42.4, T))
    face((8.1, -32.8, K), (5.8, -42.2, K), (20.2, -45.3, T), (20.8, -42.4, T))
    flat(T, (20.8, -42.4), (20.2, -45.3), (29.8, -47.5), (30, -44.6), base=E)
    face((5.8, -42.2, K), (8.1, -32.8, K), (0.8, -31.9, 25), (-0.4, -37.2, 25))
    face((5.8, -42.2, K), (-0.4, -37.2, 25), (-3.4, -36.6, 25), (-4.1, -39.8, K))
    # raised rooflights
    lo, hi = [(-27.5, -38.3, 25.8), (-17.3, -38.9, 26.6), (-15.6, -31.9, 26.6), (-25.5, -29.5, 25.8)], \
        [(-24.7, -35.8, 30.7), (-20.7, -36.8, 30.7), (-20.2, -34.7, 30.7), (-24.2, -33.7, 30.7)]
    for i in range(4):
        face(lo[i], lo[(i + 1) % 4], hi[(i + 1) % 4], hi[i])
    flat(30.7, *[q[:2] for q in hi], base=E)
    face((-33.2, -25.2, 31), (-34.6, -29.5, 25), (-30.1, -30.5, 25.5), (-30.9, -25.6, 31))
    face((-30.1, -30.5, 25.5), (-28.3, -21.3, 25.5), (-30.1, -22.2, 31), (-30.9, -25.6, 31))
    flat(31, (-33.2, -25.2), (-32.5, -21.7), (-30.1, -22.2), (-30.9, -25.6), base=E)
    face((31.8, -6.9, 32.3), (23.6, -6.6, 32.3), (23.4, -9.2, E), (38.5, -9.8, E))
    face((38.5, -9.8, E), (38.8, -4.2, E), (31.9, -4, 32.3), (31.8, -6.9, 32.3))
    flat(32.3, (31.8, -6.9), (23.6, -6.6), (23.7, -3.7), (31.9, -4), base=E)
    # south end with its roof terrace, the metal stair tower, the small buildings on the court side
    flat(23.5, (-33, -19.5), (-43.5, -17.2), (-42, -33), (-39.8, -37.1), (-36.2, -38.1))
    flat(24.4, (-33, -19.5), (-38.4, -18.3), (-41.8, -33.3), (-39.8, -36.5), (-36.1, -37.3), base=23.5)
    flat(23.2, (-43.3, -19), (-53.8, -20), (-53.2, -25.9), (-45, -39.5), (-46.2, -28.1), (-42.5, -27.8))
    flat(18.5, (-0.1, -22.3), (-1, -26.6), (6.6, -28.3), (7.5, -24), base=8.3)
    flat(13.2, (16, -22.4), (19.9, -31.3), (20.4, -17.7), (16.3, -17.5), base=8.3)
    face((16, -22.4, 13.2), (19.7, -31.3, 15.3), (20.4, -17.7, 15.3), (16.3, -17.5, 13.2))

    # the chapel
    C, R = 23.1, 37.4
    flat(C, (21.1, 0.3), (39.8, -0.4), (40.8, 18.8), (35.7, 24.9), (27.9, 25), (22, 20.1))
    face((21.1, 0.3, C), (30.5, -0.1, R), (31.4, 19.5, R), (22, 20.1, C))
    face((39.8, -0.4, C), (30.5, -0.1, R), (31.4, 19.5, R), (40.8, 18.8, C))
    for u, w in (((40.8, 18.8), (35.7, 24.9)), ((35.7, 24.9), (27.9, 25)), ((27.9, 25), (22, 20.1))):
        face((*u, C), (*w, C), (31.4, 19.5, R))

    # town side: the range north of the gate, the gate tower, the range south of it
    flat(16.9, (0.9, 11.2), (21.6, 11), (22, 20.1), (27.9, 25), (1, 25))
    face((1, 25, 16.9), (22.2, 25, 16.9), (21.9, 18, 23.4), (1, 18.1, 23.4))
    face((0.9, 11.2, 16.9), (21.6, 11, 16.9), (21.9, 18, 23.4), (1, 18.1, 23.4))
    tower = [(1, 17.7), (1, 23.2), (-2, 25), (-6.5, 25), (-9.4, 23.5), (-9.4, 18.4), (-4, 15.3)]
    flat(29, *tower)
    n, m = (-4.2, 18.1, 33.7), (-4.2, 23.3, 33.7)
    for u, w, top in ((0, 1, (m, n)), (1, 2, (m,)), (2, 3, (m,)), (3, 4, (m,)), (4, 5, (n, m)), (5, 6, (n,)), (6, 0, (n,))):
        face((*tower[u], 29), (*tower[w], 29), *top)
    flat(17.4, (-9.4, 18.4), (-9.4, 25), (-39, 25.1), (-47, 16.7), (-45.5, 1.9), (-38.9, 2.6), (-39.9, 15.1), (-35.7, 18.5))
    face((-39, 25.1, 17.4), (-9.4, 25, 17.4), (-9.4, 21.2, 22.6), (-39.8, 21.2, 22.6))
    face((-35.7, 18.5, 18.4), (-9.4, 18.4, 18.4), (-9.4, 21.2, 22.6), (-39.8, 21.2, 22.6))
    face((-39.8, 21.2, 22.6), (-43.1, 18.4, 22.6), (-39.9, 15.1, 18.4), (-35.7, 18.5, 18.4))
    face((-47, 16.7, 17.4), (-45.5, 1.9, 17.4), (-41.5, 2.3, 22.6), (-43, 17.8, 22.6))
    face((-38.9, 2.6, 18.4), (-39.9, 15.1, 18.4), (-43, 17.8, 22.6), (-41.5, 2.3, 22.6))
    for a in (-16.1, -23.7, -31.2):
        gable((a - 2, 25), (a + 2, 25), (a + 2, 23.5), (a - 2, 23.5), (a, 25), (a, 21.5), 19.5, 22.2, 17.4)

    # the half-timbered house on the south side
    H = 18.4
    flat(H, (-45.5, 1.9), (-43.5, -17.2), (-31.4, -19.8), (-31.9, -13.1), (-28.4, -13), (-29.6, 3.5))
    face((-28.4, -13, H), (-29.6, 3.5, H), (-37.5, 2.7, 29.6), (-36.2, -13.3, 29.6))
    face((-43.9, -13.7, H), (-45.5, 1.9, H), (-37.5, 2.7, 29.6), (-36.2, -13.3, 29.6))
    face((-31.4, -19.8, H), (-31.9, -13.1, H), (-37.9, -13.4, 27.1), (-37.5, -18.5, 27.1))
    face((-43.5, -17.2, H), (-43.9, -13.7, H), (-37.9, -13.4, 27.1), (-37.5, -18.5, 27.1))
    flat(14.4, (-31.9, -13.1), (-31.4, -19.8), (-27.9, -20.6), (-28.4, -13))
    gable((-28.6, -11.2), (-29, -5.4), (-31.8, -5.6), (-31.3, -11.4), (-28.8, -8.3), (-34, -8.7), 22.4, 26, H)
    gable((-29.1, -3.3), (-29.5, 2.4), (-32.4, 2.2), (-31.9, -3.5), (-29.3, -0.5), (-34.6, -0.9), 22.4, 26, H)
    gable((-45.1, -1.7), (-44.6, -6.1), (-42.4, -5.9), (-42.8, -1.5), (-44.9, -3.9), (-40.3, -3.5), 21.6, 24.9, H)
    gable((-44.3, -9.5), (-43.9, -13.7), (-41.7, -13.5), (-42.1, -9.3), (-44.1, -11.6), (-39.6, -11.2), 21.6, 25, H)

    # the round corner towers and the bastion
    p.append(part(s.circle(-49.5, 27.2, 10.4), 0, 19.4))
    p.append(part(s.circle(-49.5, 27.2, 10.7), 19.4, 29.3, 9.9, 'cone'))
    p.append(part(s.circle(37.4, -56.8, 7.3), 0, 22.9))
    p.append(part(s.circle(43.4, 27, 10.3), 0, 13.3))
    ring = part(s.circle(43.4, 27, 10.3), 13.3, 14.4)
    ring[0].append(s.circle(43.4, 27, 8.2))
    p.append(ring)

    mark = ['.......##..',
            '....#..###.',
            '...###.####',
            '...#.#.####',
            '.#.###.#.##',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '####.######',
            '####.######']
    def arc(a, o, rad, d0, d1):
        return [(a + rad * math.cos(math.radians(d0 + (d1 - d0) * i / 14)), o + rad * math.sin(math.radians(d0 + (d1 - d0) * i / 14)))
                for i in range(15)]
    o = r([(-6.5, 25), (-6.5, 49), (-1.3, 49), (-1.3, 25)] + [(27.9, 25), (33.2, 25)] + arc(43.4, 27, 10.3, 190, -105) + [(39.8, -0.4)]
          + arc(37.4, -56.8, 7.3, 75, -190)[::1] + [(-36.2, -38.1), (-45, -39.5), (-53.2, -25.9), (-53.8, -20), (-43.3, -19), (-45.5, 1.9), (-47, 16.7)]
          + arc(-49.5, 27.2, 10.4, 285, 0) + [(-39, 25.1)])
    # From the town side, over the bridge to the gate.
    return {'o': [o], 'p': p, 'v': 290, 'g': mark}
