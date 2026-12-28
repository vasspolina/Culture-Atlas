"""Musei San Domenico, Piazza Guido da Montefeltro 12, Forli: a former Dominican convent of the 13th century on, two-storey ranges round two courts,
with the brick church of San Giacomo along its north side (tall nave, lower aisles, stepped front, round apse, short bell tower).

Plan: OpenStreetMap (its outlines come from the region's map), whose ranges agree with the straight-down aerial (Esri World Imagery, 2025); ridges and
the shape of every roof are placed from that aerial and an oblique view (romagnarchitettura.it). No open height data could be read for Forli.
Heights are scaled from photographs whose camera was solved from the plan. Church front, from two photographs that agree to 0.6 m: nave eaves 18.8,
top 21.9, shoulders of the front 12.6, north aisle 10.8; the wing beside it 8. The other ranges, from one to three views each that differ by 1 to 2 m:
south range of the first court 13.2 at the eaves, east and south ranges 10.8, entrance range 10.5, south-west wing 8.6, glazed arcade 6.6.
Less sure: bell tower (21.5 to its eaves) and apse (16). The sheds south of the convent and small lean-tos by the apse and cloister are left out.
Photographs seen: the church from the north-west (two), the forecourt, the second court from the square, the complex from the west and
south-west (artsupp.com, romagnarchitettura.it).

Frame: h.site(124, 44.2213, 12.0361): `along` runs south-east down the church, away from the square; `out` runs south-west.
"""


def draw(h):
    s = h.site(124, 44.2213, 12.0361)
    E, S, W, N = 124, 214, 304, 34
    p, o = [], []

    def wall(pts, top, base=0, plan=True):
        p.append(h.part(s.ring(pts), base, top))
        if plan:
            o.append(s.ring(pts))

    def lean(pts, high, low, falls, base=None):
        q = h.part(s.ring(pts), low - .1 if base is None else base, high, high - low, 'skillion')
        q[5] = falls
        p.append(q)

    def ridge(a0, a1, o0, o1, eave, top, falls):
        # two slopes; `falls` is square to the ridge
        q = h.part(s.box(a0, a1, o0, o1), eave - .1, top, top - eave, 'gabled')
        q[5] = falls
        p.append(q)

    # church: nave, aisles, front with its shoulders, chapel
    wall([(-15.4, -36.2), (31.9, -36.2), (31.9, -22.6), (-15.4, -22.6)], 18.8)
    ridge(-15.9, 32.3, -36.8, -22, 18.7, 21.9, N)
    wall([(-15.3, -39.7), (31.9, -39.7), (31.9, -36.2), (-15.3, -36.2)], 10.8)
    lean([(-14.6, -40.2), (31.9, -40.2), (31.9, -36.2), (-14.6, -36.2)], 12.2, 10.7, N)
    wall([(-15.4, -22.6), (31.5, -22.6), (31.4, -19.3), (-15.5, -20.6)], 11)
    lean([(-14.6, -22.6), (31.5, -22.6), (31.4, -19), (-14.6, -20.3)], 12.2, 10.9, S)
    wall([(-15.5, -39.7), (-14.6, -39.7), (-14.6, -20.6), (-15.5, -20.6)], 12.6, plan=False)
    wall([(7.5, -44.8), (15.4, -44.6), (15.7, -39.7), (7.7, -39.7)], 11)
    lean([(7, -45.2), (15.8, -45.1), (16, -36.2), (7.2, -36.2)], 12.8, 10.9, N)
    # choir and apse, low room beside it, bell tower
    wall([(31.9, -35.1), (47.3, -35.1), (47.3, -21.5), (31.9, -22.6)], 16)
    ridge(31.9, 47.3, -35.6, -21, 15.9, 18.6, N)
    p.append(h.part(s.circle(47.3, -28.3, 6.8), 0, 16))
    p.append(h.part(s.circle(47.3, -28.3, 7.3), 15.9, 18.6, 2.6, 'cone'))
    o.append(s.arc(47.3, -28.3, 0, 6.8, -90, 90))
    wall([(31.9, -39.7), (39.2, -39.5), (39.2, -35.1), (31.9, -35.1)], 6.2)
    lean([(31.9, -40), (39.5, -39.9), (39.5, -35.1), (31.9, -35.1)], 8.2, 6.1, N)
    wall([(31.4, -23.3), (36.6, -23.3), (36.6, -18.6), (31.4, -18.6)], 21.5)
    p.append(h.part(s.box(31, 37, -23.7, -18.2), 21.4, 23.5, 2, 'pyramidal'))
    # east range from the church to the south end, its end block and the pavilion halfway
    wall([(23.6, -19), (30.7, -18.7), (39.4, -18.4), (39.5, -9.6), (35.9, -9.4), (36.6, 67.4), (25, 67.6), (24.9, 28), (24.2, 15.8)], 10.8)
    wall([(36.1, 15.8), (38.5, 15.8), (38.7, 23.4), (36.2, 23.6)], 10.8)
    for a in ([(23.5, -19), (30.2, -19), (30.8, 61.8), (24.6, 55.6)], [(30.2, -19), (36.5, -9), (37.1, 68), (30.8, 61.8)]):
        lean(a, 13.5, 10.8, W if a[0][0] < 24 else E)
    lean([(30.2, -19), (39.9, -18.8), (40, -9.2), (30.2, -9.2)], 13.5, 10.8, E)
    lean([(30.8, 19.6), (39.1, 15.4), (39.2, 23.9)], 13.5, 10.8, E)
    lean([(30.8, 15.4), (39.1, 15.4), (30.8, 19.6)], 13.5, 10.8, N)
    lean([(30.8, 19.6), (39.2, 23.9), (30.8, 23.9)], 13.5, 10.8, S)
    # south range of the second court, hipped into the east range
    wall([(-10, 56.1), (25, 55.9), (25, 67.6), (-10, 68)], 10.8)
    lean([(-10.4, 55.6), (24.6, 55.6), (30.8, 61.8), (-10.4, 61.9)], 13.5, 10.8, N)
    lean([(-10.4, 61.9), (30.8, 61.8), (37.1, 68), (-10.4, 68.5)], 13.5, 10.8, S)
    # range between the courts
    wall([(-10.3, 15.7), (24.2, 15.8), (25, 28), (-9.8, 27.8)], 13.2)
    ridge(-10.6, 25.4, 15.2, 28.3, 13.1, 15.9, N)
    # entrance range, with the glazed arcade before it
    wall([(-19.8, -12.2), (-11, -12.1), (-10.7, -17.3), (-6.5, -17.1), (-6.3, 15.7), (-10.3, 15.7), (-19.3, 14)], 9.4)
    p.append(h.part(s.ring([(-19.8, -12.2), (-13.3, -12.2), (-13.3, 14.6), (-19.3, 14)]), 9.4, 10.5))
    lean([(-20.3, -12.4), (-13.3, -12.4), (-13.3, 15.4), (-19.8, 14)], 12.8, 10.4, W)
    lean([(-13.3, -12.4), (-11, -12.4), (-10.7, -17.6), (-5.9, -17.4), (-5.7, 15.7), (-13.3, 15.4)], 12.8, 9.3, E)
    wall([(-25.2, -9.9), (-19.8, -9.7), (-19.3, 14), (-24.5, 14.1)], 6.6)
    lean([(-25.8, -9.9), (-19.8, -9.7), (-19.3, 14), (-25.1, 14.1)], 8.7, 6.5, W)
    # wing beside the church
    wall([(-35.3, -18.1), (-15.6, -17.6), (-10.7, -17.3), (-11, -12.1), (-19.8, -12.2), (-19.8, -9.7), (-35.1, -10)], 8)
    ridge(-35.8, -15, -18.6, -9.6, 7.9, 10.2, N)
    # south-west wing, its low end and the link to the range between the courts
    wall([(-33.7, 14.2), (-19.3, 14), (-10.5, 14), (-10, 23.1), (-18.2, 23.2), (-18.1, 25.7), (-33.5, 26.5)], 8.6)
    ridge(-34.1, -18, 13.7, 26.7, 8.5, 11, N)
    ridge(-18, -10.2, 13.7, 23.5, 8.5, 10.6, N)
    wall([(-38.8, 14.4), (-33.7, 14.2), (-33.8, 19), (-38.6, 19.1)], 8.2)
    wall([(-38.6, 19.1), (-33.8, 19), (-33.5, 26.5), (-38.5, 26.7)], 4.7)
    lean([(-38.8, 19.1), (-33.8, 19), (-33.5, 27), (-38.8, 27.2)], 7.4, 4.7, S)
    return {
        'o': o,
        'p': p,
        'v': 145,
        'g': ['....###....',
              '...#...#...',
              '..#..#..#..',
              '..#..#..#..',
              '###.....###',
              '#.........#',
              '#...###...#',
              '#...###...#',
              '#...###...#'],
    }
