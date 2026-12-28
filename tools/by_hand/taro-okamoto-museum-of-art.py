"""Taro Okamoto Museum of Art, in Ikuta Ryokuchi park, Kawasaki.

A museum built into a wooded valley. From the lower court on the east a broad stair climbs between an oval glass drum on the
right and planted steps on the left to a paved roof terrace. A long low gallery with a grass roof lies on each side of the
terrace; the northern one ends in a half-round glazed wall round a small court, the southern one in a round pavilion.
No map outline exists for it. Plans: the PLATEAU city model (Kawasaki, 2022) and the aerials of the Geospatial Information
Authority and Esri; the shapes at the east end from an aerial photograph from the north-east on Wikipedia. Measured, over the
lower court at 54.3 m: the drum 12.9 m and the north gallery about 11.7 m (PLATEAU), the terrace 7 m (the same authority's
lidar), the south gallery 11.3 m. Off photographs from the court and terrace: the white wall along the terrace 3 m, the
half-round wall 8.5 m. Estimated: the pavilion, 11 to 12 m, the roof inside the half-round wall and the number of steps.
Left out: the Tower of Mother, the tall sculpture at the west end of the terrace, and the planted steps. The hill on three
sides is not shown.
`along` runs east from the point the city model was read from, `out` runs south.
"""


def draw(h):
    s = h.site(90, 35.6078, 139.5575)
    p = []

    def add(pts, base, top, roof=0, shape=''):
        p.append(h.part(s.ring(pts), base, top, roof, shape))

    # The terrace over the lower rooms, running out to the pavilion.
    terrace = [(-32, -19), (8.5, -18), (13, -11), (14, 0), (24, 1), (36, 2), (41.5, 8), (41, 16), (38, 23), (32, 26), (25.5, 24.5), (22, 21), (22, 5.8), (-32, 5.8)]
    add(terrace, 0, 7)
    # The stair down to the court.
    top, low = [(13, -11), (14, 0)], [(33, -20.5), (33.5, -8.5)]
    for i in range(6):
        t, u = i / 6, (i + 1) / 6
        at = lambda q, r, t: (q[0] + (r[0] - q[0]) * t, q[1] + (r[1] - q[1]) * t)
        add([at(top[0], low[0], t), at(top[0], low[0], u), at(top[1], low[1], u), at(top[1], low[1], t)], 0, 6 - i)
    # The north gallery, the lower strip behind its white wall, the south gallery and the small wing at its west end.
    add([(-28, -50.7), (24.8, -47.6), (24.2, -26), (-28.5, -28.5)], 0, 11.7)
    add([(-36.8, -36.3), (-28.4, -36.2), (-28.5, -28.5), (12, -26.6), (8.5, -18), (-12, -17.3), (-30, -18.7), (-37, -20)], 0, 9.9)
    add([(-18.5, 5.8), (22.4, 7.4), (21.7, 30.3), (-18.7, 28.5)], 0, 11.3)
    add([(-28.4, 2.3), (-17.6, 2.2), (-18, 5.8), (-28, 5.2)], 7, 10.2)
    # The oval glass drum, flat on its north side: the wall and the roof inside it.
    oval = [(12, -23.8), (25.6, -23.3), (25.8, -20.6), (24, -17), (20.6, -14), (17, -12.2), (13.4, -11.7), (10.4, -12.6), (8.7, -14.6), (8.6, -17.6), (9.8, -21)]
    add(oval, 0, 12)
    inner = [(17 + (a - 17) * .9, -17.7 + (o + 17.7) * .87) for a, o in oval]
    p.append([[s.ring(oval), s.ring(inner)], 12, 12.9, 0, '', None, 0])
    # The half-round wall round its court, and the lower roof on the court's south half.
    out = [(25.4, -47.2), (30, -46.8), (33.6, -43.6), (36.4, -38.4), (37.2, -33), (35.4, -27.8), (31, -23), (25.8, -20.6)]
    back = [(25.8, -22), (30.2, -24), (34.3, -28.4), (36, -33), (35.2, -38), (32.7, -42.8), (29.5, -45.7), (25.4, -46)]
    add(out + back, 0, 8.5)
    add([(24.2, -35), (35.7, -35.5), (36, -33), (34.3, -28.4), (30.2, -24), (25.8, -22), (24.2, -26)], 0, 7)
    # The round pavilion: a ring on posts round a drum with a low cone.
    c = (32.2, 16.8)
    p.append([[s.circle(*c, 7.8), s.circle(*c, 6.5)], 10.3, 11, 0, '', None, 0])
    for k in range(8):
        a, o = s.of(s.circle(*c, 7.15, 8)[k])
        p.append(h.part(s.box(a - .4, a + .4, o - .4, o + .4), 7, 10.3))
    p.append(h.part(s.circle(*c, 4.8), 7, 11))
    p.append(h.part(s.circle(*c, 2.6), 11, 12, 1, 'cone'))
    o = [(-28, -50.7), (24.8, -47.6)] + out[1:6] + [(33, -20.5), (33.5, -8.5), (14, 0)] + terrace[4:12] + [(21.7, 30.3), (-18.7, 28.5), (-18.4, 5.8), (-32, 5.8), (-32, -19), (-37, -20), (-36.8, -36.3), (-28.4, -36.2)]
    # From the lower court: the stair, the glass drum, the half-round wall.
    mark = ['...#####...',
            '...#####...',
            '...########',
            '...########',
            '#..########',
            '##.########',
            '###########',
            '###########']
    return {'o': [s.ring(o)], 'p': p, 'v': 250, 'g': mark}
