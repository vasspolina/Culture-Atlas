"""Wichita Art Museum, Kansas: three brick blocks set at angles to each other, a taller entrance hall between two low galleries.

Measured: heights and plan come from the open USGS laser survey of 2008 (KS_Sedgwick-Wichita_2008), read in this frame, and the plan
agrees with OpenStreetMap to about a metre: galleries 9.5 m, entrance hall 14.1 m, the raised square on each gallery 14.1 m and 14.4 m,
the terrace on the south-east 4.2 m. Photographs and the aerial of today show the same roofs, so nothing here has changed since the
survey. Heights are above the entrance court on the south-west. The open well for machinery in the east
square is seen in the survey and the aerial; its floor is drawn at the gallery roof.

`along` runs east, `out` runs south; the zero is 37.695, -97.3563, close to the record's pin of December 2026.
"""


def draw(h):
    s = h.site(90, 37.695, -97.3563)
    p = []
    add = lambda pts, base, top: p.append(h.part(s.ring(pts), base, top))
    west = [(-41, -34.2), (-7.6, -40.6), (-2, -20.4), (-11.5, -5.3), (-19, -3.4), (-34.8, 0)]
    hall = [(-0.6, -22.6), (14.4, -12.8), (12.7, -9.9), (2.1, 6.2), (-0.6, 10), (1, 20.2), (-24.6, 2.6), (-15.8, 0.7), (-11.5, -5.3)]
    east = [(12.7, -9.9), (49.6, -16.2), (55.6, 19), (50.8, 17.8), (41.2, 32.6), (46.4, 36.2), (10, 42.6), (3.4, 7.5), (2.3, 5.9)]
    add(west, 0, 9.5)
    add([(-22.2, -32), (-9.8, -22.6), (-18.4, -9), (-31.6, -18)], 9.5, 14.1)
    add(hall, 0, 14.1)
    add(east, 0, 9.5)
    # the east square is a wall round an open well
    sq = [(26.6, -1.2), (43.2, 9.4), (31.6, 28), (15.4, 17.2)]
    b, d = sq[1], sq[3]
    q = lambda u, v: (sq[0][0] + (b[0] - sq[0][0]) * u + (d[0] - sq[0][0]) * v, sq[0][1] + (b[1] - sq[0][1]) * u + (d[1] - sq[0][1]) * v)
    r = h.part(s.ring(sq), 9.5, 14.4)
    r[0].append(s.ring([q(.14, .42), q(.14, .9), q(.86, .9), q(.86, .42)]))
    p.append(r)
    # the terrace
    t = [(50.8, 17.8), (68.4, 27.4), (58, 43.6), (41.2, 32.6)]
    add(t, 0, 4.2)
    o = s.ring([west[0], west[1], west[2], hall[0], hall[1], east[0], east[1], east[2], t[1], t[2], east[5], east[6], east[7],
                hall[3], hall[4], hall[5], hall[6], hall[7], west[4], west[5]])
    return {'o': [o], 'p': p, 'v': 34, 'g': [
        '...######..',
        '...######..',
        '...######..',
        '###########',
        '###########',
        '###.....###',
        '###.....###',
        '###..#..###',
        '###..#..###']}
