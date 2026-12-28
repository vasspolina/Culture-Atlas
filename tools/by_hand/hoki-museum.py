"""Hoki Museum, on the edge of Showa no Mori park.

Galleries in long bent tubes laid on one another. The upper north tube is steel, about 100 m long, and its east end runs out some
30 m over nothing, open at the tip and slit along the side by a window at floor level; a concrete tube curves the other way
beside it, over a wider one whose roof is its terrace. Two of the three floors are below the street. Architects (published): Nikken
Sekkei. Plan: OpenStreetMap, which agrees with the aerial of the Geospatial Information Authority to about 1 m; the lower tubes
are off that aerial and the published plans and cross-section (ArchDaily, Pinterest copies). Published: height 7.06 m, length about
100 m, overhang 30 m. Off the section, taking the tube as 6.5 m wide: steel tube 4 m deep, its top 7.6 m over the street beside it.
Heights here stand on the lowest ground, the lawn under the tip (88.6 m, state lidar), 1 m below that street; the west end,
where the ground is 3 m higher, therefore shows more wall than it does. Estimated: where the lower tubes end. Left out: the
courtyard's ground, the ramp and its walls. `along` runs a little north of east (bearing 80), `out` runs south.
"""


def draw(h):
    s = h.site(80, 35.52215, 140.28015)
    p = []

    def lerp(a, b, f):
        return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)

    def tube(one, two, base, top, f0=0, f1=1):
        """Between two edges that run together, from f0 to f1 of the way across."""
        a = [lerp(x, y, f0) for x, y in zip(one, two)]
        b = [lerp(x, y, f1) for x, y in zip(one, two)]
        p.append(h.part(s.ring(a + b[::-1]), base, top))

    # The steel tube: its long middle, then the open tip.
    north = [(-49.4, -5.6), (-31.8, -8), (-8.6, -9.5), (13.5, -9.5), (33.6, -8.5), (49.3, -7.1)]
    south = [(-45, -1), (-31.3, -1.3), (-8.8, -3.1), (13.3, -3), (33.4, -2.2), (48.5, -.7)]
    tube(north, south, 4.6, 5.1)
    tube(north[:5], south[:5], 5.1, 6.1, 0, .88)
    tube(north[:5], south[:5], 6.1, 8.6)
    tube(north[4:], south[4:], 5.1, 8.3, 0, .06)
    tube(north[4:], south[4:], 6.1, 8.3, .94, 1)
    tube(north[4:], south[4:], 8.3, 8.6)
    # The concrete tube under it, a little to the south.
    p.append(h.part(s.ring([(-46, -2.8), (-31.6, -5.6), (-8.6, -7.2), (13.4, -7.1), (19, -6.9), (19, .6), (13.3, .5), (-8.8, .5), (-31.3, 1.5), (-42, .6)]), 0, 3.9))
    # The south tube, with its open west end.
    inner = [(-54.1, -5.8), (-52.4, -4.8), (-46, -1.3), (-36.6, 2.3), (-24, 5.4), (-10.8, 6.9), (-1.2, 6.6), (7.4, 5.4), (15.5, 3)]
    outer = [(-57.3, -.3), (-55.6, .7), (-49.3, 4.2), (-37.5, 8.9), (-25.7, 11.7), (-10.7, 13.5), (2.4, 12.9), (11, 11.3), (17.6, 9.4)]
    tube(inner[1:], outer[1:], 4.4, 8.4)
    tube(inner[:2], outer[:2], 4.4, 4.8)
    tube(inner[:2], outer[:2], 4.8, 8, 0, .06)
    tube(inner[:2], outer[:2], 4.8, 8, .94, 1)
    tube(inner[:2], outer[:2], 8, 8.4)
    # The wider tube below, its roof the terrace.
    p.append(h.part(s.ring([(-52.4, -4.8), (-46, -1.3), (-36.6, 2.3), (-24, 5.4), (-10.8, 6.9), (-1.2, 6.6), (7.4, 5.4), (18.6, 2.2), (22.4, 9.2), (13, 13.4), (4, 15.4), (-10, 16),
                            (-26, 14.4), (-39, 11.4), (-51, 6.6), (-56.8, 2.8)]), 0, 4.4))
    o = [north + south[:0:-1] + [(-42, .6), (-46, -1.3)],
         [(-54.1, -5.8), (-46, -1.3), (-36.6, 2.3), (-24, 5.4), (-10.8, 6.9), (-1.2, 6.6), (7.4, 5.4), (18.6, 2.2), (22.4, 9.2), (13, 13.4), (4, 15.4), (-10, 16), (-26, 14.4), (-39, 11.4),
          (-51, 6.6), (-57.3, -.3)]]
    # From under the tip: the steel tube running out over nothing.
    mark = ['.......####',
            '....#######',
            '.#######..#',
            '#######...#',
            '####......#',
            '..#########',
            '######.....',
            '#####......',
            '#####......']
    return {'o': [s.ring(r) for r in o], 'p': p, 'v': 282, 'g': mark}
