"""Kunsthalle Osnabrück, Hasemauer 1, Osnabrück: the Gothic church of the former Dominican monastery (origins in 1283, no services since
1803), a white hall under one steep tiled roof with a cross roof and gables over its middle bays, and the flat-roofed new building of
the 1970s behind it that closes the cloister towards Neue Strasse.

Measured: plans from Lower Saxony's open building model (LoD2), roof heights from the state's 1 m laser surface of 2023 (ridge 26 m, south
eaves 16.6 m, north eaves 12 m, new building 11.3 m), all above the forecourt, 64.4 m above sea.
Seen: the west gable, the south side and the south gable, and the whole from above from the north-west and south-west. The choir end and
the new building are known only from the measurements and the state aerial. Estimated: heights of the buttresses.
Left out: the two stone wings of the monastery that join the church and the new building into a court. City offices use them (the
Kunsthalle has its entrance and the cloister walk on their ground floor). Banners and sculptures are left out too.
Dates: the Kunsthalle's own history page.

`along` runs with the church towards the choir (bearing 111.2), `out` runs south to the forecourt.
"""


def draw(h):
    s = h.site(111.2, 52.2789, 8.03956)
    b, r, part = s.box, s.ring, h.part

    def roof(ring, base, top, rise, shape, d):
        q = part(ring, base, top, rise, shape)
        q[5] = d % 360
        return q
    south, north, east = 201.2, 21.2, 111.2

    # the hall: one ridge, the long slope to the monastery reaching lower than the slope to the forecourt
    a, p1, p2, p3, p4 = (24.3, -3.3), (25.0, 2.6), (28.5, -1.6), (28.2, -6.7), (25.3, -9.6)
    w = (-23.4, -3.3)
    nave_s = [w, a, p1, (-23.4, 2.6)]
    nave_n = [w, a, p4, (25.8, -11.2), (27.8, -17.3), (-20.8, -17.3), (-23.4, -7.5)]
    p = [roof(r(nave_s), 0, 26.0, 9.4, 'skillion', south), roof(r(nave_n), 0, 26.0, 14.0, 'skillion', north),
         roof(r([a, p1, p2]), 0, 26.0, 9.4, 'skillion', east + 50.2), roof(r([a, p2, p3]), 0, 26.0, 9.4, 'skillion', east - 3.4),
         roof(r([a, p3, p4]), 0, 26.0, 9.4, 'skillion', east - 45)]
    # the cross roof with its two gables
    p += [part(b(-6.6, 3.7, -17.3, 7.7), 0, 16.8), roof(b(-6.6, 3.7, -17.3, 7.7), 16.8, 26.0, 9.2, 'gabled', east)]
    # low hipped annex beside the choir
    p += [part(b(25.8, 33.6, -17.3, -11.4), 0, 11.3), roof(b(25.8, 33.6, -17.3, -11.4), 11.3, 13.6, 2.3, 'hipped', north)]
    # buttresses
    p += [part(b(x, x + .9, 2.6, 4.4), 0, 12.2) for x in (-14.6, 8.2, 14.0, 19.7)]
    p += [part(b(x, x + 1.1, -19.0, -17.3), 0, 11) for x in (-19.9, -13.6)]
    for x, y, dx, dy in ((-23.4, 2.6, -.72, .69), (-6.6, 7.7, -.72, .69), (3.7, 7.7, .72, .69), (25.0, 2.6, .4, .92), (28.5, -1.6, .9, .43),
                         (28.2, -6.7, .85, -.53)):
        u, v = -dy * .5, dx * .5
        p.append(part(r([(x - dx + u, y - dy + v), (x + dx * 1.7 + u, y + dy * 1.7 + v), (x + dx * 1.7 - u, y + dy * 1.7 - v),
                         (x - dx - u, y - dy - v)]), 0, 12.2))
    # the new building
    new = [(21.0, -17.3), (21.3, -37.6), (33.1, -37.4), (32.8, -17.3)]
    p.append(part(r(new), 0, 11.3))
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '.####.####.',
            '.###...###.',
            '.###...###.',
            '####...####',
            '####...####',
            '###########']
    o = [r([(-23.4, 2.6), (-6.6, 2.6), (-6.6, 7.7), (3.7, 7.7), (3.7, 2.6), p1, p2, p3, p4, (25.8, -11.4), (33.6, -11.4), (33.6, -17.3),
            (-20.8, -17.3), (-23.4, -7.5)]), r(new)]
    # From the crossing to the south-west: the west gable on the left, the south gable on the right.
    return {'o': o, 'p': p, 'v': 63, 'g': mark}
