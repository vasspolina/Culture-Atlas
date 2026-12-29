"""Jawahar Kala Kendra, Jaipur (Charles Correa).

Nine squares for nine planets, as in the plan of the old city, with one square turned out of the grid to make the
entrance. The plan is measured on the Esri aerial: three rows of three squares, 30 m each, the grid turned 13.6 degrees,
the free square 26.6; it is set 3.5 m to the west of the aerial, where OpenStreetMap has the streets. The walls are 8 m
high, as published (archeyes.com), and step down towards every corner, as in the photographs (Flickr: from the lawn, from
the gate, from the open-air theatre and from a roof). Estimated from those photographs: the dome (10.6 m), the staircase
tower (15 m), the gateway (10 m), the depth of the courts. The gateway's place on the entrance path is judged from
the photographs, since the aerial does not show it plainly.
`along` runs north up the grid from its southwest corner, `out` runs east.
"""


def draw(h):
    lat, lon = 26.8766, 75.8093
    import math
    k = math.cos(math.radians(lat)) * 111320
    s = h.site(13.6, lat - 63.2 / 111320, lon - 68.4 / k)
    p = []

    def square(f, a0, o0, holes=(), side=29.6):
        """One of the nine: walls of 8 m whose tops step down to the corners."""
        a1, o1 = a0 + side, o0 + side
        for inset, base, top in ((0, 0, 5.4), (3.0, 5.4, 6.7), (5.4, 6.7, 8.0)):
            i = inset
            ring = [(a0, o0), (a0, o1), (a1, o1), (a1, o0)] if not i else [
                (a0 + i, o0), (a0 + i, o0 + i), (a0, o0 + i), (a0, o1 - i), (a0 + i, o1 - i), (a0 + i, o1),
                (a1 - i, o1), (a1 - i, o1 - i), (a1, o1 - i), (a1, o0 + i), (a1 - i, o0 + i), (a1 - i, o0)]
            q = h.part(f.ring(ring), base, top)
            q[0] += [f.ring(x) for x in holes]
            p.append(q)

    rect = lambda a0, a1, o0, o1: [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]
    box = lambda a0, a1, o0, o1, b, t: p.append(h.part(s.box(a0, a1, o0, o1), b, t))

    # West column, south to north: studios with a lawn, the cross-shaped court, the library with its garden.
    square(s, 0.2, 0.2, [[(1.2, 6.2), (6.2, 6.2), (6.2, 1.2), (12.5, 1.2), (12.5, 15.5), (1.2, 15.5)]])
    square(s, 30.2, 0.2, [[(38, 12), (41, 12), (41, 9.7), (51.5, 9.7), (51.5, 12), (54.5, 12), (54.5, 19), (51.5, 19), (51.5, 21.4), (41, 21.4), (41, 19), (38, 19)]])
    square(s, 60.2, 0.2, [rect(72.5, 84, 16.5, 28)])
    # Middle column: the red court with its staircase tower, the open-air theatre, the domed square.
    square(s, 0.2, 30.4, [[(1.4, 43), (11, 43), (11, 31.6), (17, 31.6), (17, 43), (24.7, 43), (24.7, 51.6), (17, 51.6), (17, 58.8), (11, 58.8), (11, 51.6), (1.4, 51.6)]])
    box(10, 15, 40, 45, 0, 15.0)
    for i in range(4):
        q = h.part(s.box(30.2 + 1.7 * i, 59.8 - 1.7 * i, 30.4 + 1.7 * i, 60.0 - 1.7 * i), 0, 2.2 - 0.5 * i)
        q[0].append(s.box(31.9 + 1.7 * i, 58.1 - 1.7 * i, 32.1 + 1.7 * i, 58.3 - 1.7 * i))
        p.append(q)
    p.append(h.part(s.circle(44.6, 45.2, 4.2), 0, 0.5))
    square(s, 60.2, 30.4, [[(68.4, 31.4), (83.5, 31.4), (83.5, 36.8), (88.8, 36.8), (88.8, 51.6), (68.4, 51.6)]])
    p.append(h.part(s.circle(74.3, 44.6, 5.8), 0, 10.0, 4.4, 'dome'))
    p.append(h.part(s.circle(74.3, 44.6, 1.3, 12), 9.2, 10.6))
    # East column: the round theatre in its walled garden, the galleries with a slatted court.
    square(s, 0.2, 60.8, [[(1.4, 67.4), (1.4, 83.8), (6.8, 83.8), (6.8, 89.2), (23.5, 89.2), (23.5, 62.0), (6.8, 62.0), (6.8, 67.4)]])
    p.append(h.part(s.circle(12.2, 78.8, 8.7), 0, 8.0))
    p.append(h.part(s.arc(14.0, 74.6, 11.3, 11.9, 100, 290, 24), 0, 6.5))
    square(s, 30.2, 60.8, [rect(36, 45, 62, 71)])
    for i in range(4):
        box(37 + 2.2 * i, 37.5 + 2.2 * i, 62, 71, 7.2, 7.8)
    # The ninth square, turned out of the grid.
    t = s.lat + 81.7 / 111320, lon + 35.2 / k
    f = h.site(26.6, *t)
    square(f, -14.8, -14.8, [[(-9.2, -9.2), (-5.2, -9.2), (-5.2, -5.2), (-9.2, -5.2)]])
    # The gateway on the path from the road.
    for a in (67.8, 79.0):
        box(a, a + 1.8, 88.2, 90.2, 0, 10.0)
    box(69.6, 71.4, 88.2, 90.2, 7.2, 10.0)
    box(77.2, 79.0, 88.2, 90.2, 7.2, 10.0)
    box(71.4, 77.2, 88.2, 90.2, 8.4, 10.0)
    box(72.6, 76.0, 88.2, 90.2, 10.0, 11.2)
    o = [s.ring([(0, 0), (0, 90.7), (60, 90.7), (60, 60.3), (90, 60.3), (90, 0)]), f.box(-14.8, 14.8, -14.8, 14.8)]
    # The plan everybody knows it by: nine squares, one of them turned out of line.
    mark = ['.........##',
            '###.###.###',
            '#.#.#.#.##.',
            '###.###....',
            '...........',
            '###.#.#.###',
            '#.#..#..#.#',
            '###.#.#.###',
            '...........',
            '###.###.###',
            '###.###.###']
    return {'o': o, 'p': p, 'v': 300, 'g': mark}
