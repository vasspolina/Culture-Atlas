"""The Herbert Art Gallery & Museum, Jordan Well, Coventry.

The brick museum of 1954-60 is by Albert Herbert & Son of Leicester; the timber-framed court with the flowing glazed roof, on the side
towards the cathedral, belongs to the rebuilding that ended in 2008 (Wikipedia).
Sources: OpenStreetMap for the plan, which agrees with the lidar; the Environment Agency's 1 m lidar surface model for every
height, taken above 85 m above sea level (the entrance and the south forecourt lie about 1 m higher, the street at the east
end 1.5 m lower, the service yard 3.7 m lower); photographs on Flickr from Jordan Well, of the east end, of the entrance and of the
walk beside the court; Esri's aerial picture.
Measured: the section of the court's roof (13.6 m at its crown, 4.5 m at its eaves), the galleries behind it (11 m), the
long brick range (14.2 to 15 m), the east block (13.7 m, its hipped roof 15 m), the lift tower (16.7 m). Read off the photographs: the
height of the brick below the zinc storey at the south-west corner, the posts of the court, the piers of the east end, the canopy.
`along` runs from Jordan Well north to University Square (bearing 4.5); `out` runs east, from the cathedral side to the yard.
"""


def draw(h):
    s = h.site(4.5, 52.40722222, -1.50622222)
    b, part = s.box, h.part
    N, E, S, W = 4.5, 94.5, 184.5, 274.5

    def slope(pts, base, low, high, toward):
        return [[s.ring(pts)], base, high, round(high - low, 1), 'skillion', toward, 0]

    # The court's north end runs aslant: how far north the roof reaches, for each `out`.
    def end(o):
        k = [(-25.3, 42.4), (-15.8, 44.5), (-11.9, 49.9), (-7.4, 56.3), (99, 56.3)]
        for (o0, a0), (o1, a1) in zip(k, k[1:]):
            if o <= o1:
                return a0 + (a1 - a0) * max(0, o - o0) / (o1 - o0)

    p = []
    # The court: a glass box inside, and its roof as strips along it, from the eaves over the walk up to the crown.
    p.append(part(s.ring([(4.6, -21.0), (42.6, -21.0), (end(-15.8), -15.8), (end(-11.9), -11.9), (55.6, -7.4), (55.6, -3.0), (4.6, -3.0)]), 0, 4.6))
    p.append(part(s.ring([(4.6, -12.6), (48.0, -12.6), (55.6, -7.4), (55.6, -3.0), (4.6, -3.0)]), 4.6, 7.4))
    p.append(part(s.ring([(4.6, -10.2), (51.6, -10.2), (55.6, -7.4), (55.6, -3.0), (4.6, -3.0)]), 7.4, 11.4))
    line = [(-25.0, 4.4), (-20.0, 5.2), (-15.4, 6.0), (-13.2, 7.0), (-11.6, 8.9), (-10.0, 11.7), (-8.6, 13.0), (-6.6, 13.6)]
    under = [4.1, 4.6, 5.2, 5.6, 7.0, 9.6, 11.4]
    for i in range(7):
        (o0, z0), (o1, z1) = line[i], line[i + 1]
        p.append(slope([(4.2, o0), (end(o0), o0), (end(o1), o1), (4.2, o1)], under[i], z0, z1, W))
    p.append(slope([(4.2, -6.6), (56.3, -6.6), (56.3, -3.0), (4.2, -3.0)], 11.4, 12.8, 13.6, E))
    for a in (7.0, 14.0, 21.0, 28.0, 35.0, 41.5):
        p.append(part(b(a - 0.25, a + 0.25, -22.6, -22.1), 0, 4.6))
    p += [
        # The galleries behind the court, and the stone wall that closes them.
        part(b(4.0, 56.3, -3.0, 7.2), 0, 11.0),
        part(b(55.5, 56.6, -3.0, 7.2), 0, 11.6),
        part(b(4.0, 56.3, 6.5, 7.2), 11.0, 11.6),
        # The south-west corner on Jordan Well: brick, with the zinc storey over it, and the canopy before the cafe.
        part(b(-32.6, -10.4, -16.6, -7.2), 0, 12.0),
        slope([(-31.8, -15.4), (-6.4, -15.4), (-6.4, -8.0), (-31.8, -8.0)], 12.0, 14.1, 15.7, E),
        part(b(-29.0, -10.6, -7.2, -4.4), 3.8, 4.2),
        part(b(-10.4, 4.2, -16.6, -11.0), 0, 11.6),
        # The long range: the glazed south front, the pitched roof beside it, and the row of ridges to the east.
        part(b(-10.8, -4.6, -11.0, 17.6), 0, 14.2),
        part(b(-4.6, 4.0, -11.0, 15.0), 0, 13.2),
        [[b(-4.6, 3.6, -11.0, 15.0)], 13.2, 15.1, 1.9, 'gabled', 4.5, 0],
        part(b(-10.8, 4.0, 15.0, 32.6), 0, 14.1),
        part(b(-14.0, 2.8, 32.6, 55.0), 0, 13.0),
        part(b(-11.6, 2.4, 32.6, 55.0), 13.0, 13.8),
        # The red block in the garden, the lift tower, and the plant block over the yard.
        part(b(-17.9, -10.8, 23.2, 29.2), 0, 10.7),
        part(b(-2.0, 4.4, 24.4, 31.4), 0, 16.7),
        part(b(4.0, 16.2, 7.2, 24.4), 0, 11.0),
        part(b(4.6, 15.6, 7.6, 12.8), 11.0, 12.2),
        part(b(16.2, 20.0, 7.2, 24.2), 0, 2.2),
        # The east block, slightly bowed, with its hipped roof.
        part(s.ring([(-18.3, 55.0), (11.0, 54.6), (10.9, 65.4), (7.2, 65.8), (3.3, 66.2), (-1.6, 66.4), (-6.3, 66.4), (-12.3, 66.2), (-18.3, 65.4)]), 0, 13.7),
        part(b(-16.4, 9.6, 55.4, 64.6), 13.7, 15.1, 1.4, 'hipped'),
    ]
    for o in (36, 40, 44, 48, 52):
        p.append([[b(-10.8, 2.0, o - 2, o + 2)], 13.8, 14.9, 1.1, 'gabled', 94.5, 0])
    for i in range(6):
        a = -11.8 + 3.8 * i
        o = 66.4 - 0.006 * (a + 3.5) ** 2
        p.append(part(b(a - 0.4, a + 0.4, o - 0.6, o + 0.5), 0, 12.9))
    outline = s.ring([(-18.3, 65.4), (-18.3, 55.0), (-14.0, 55.0), (-14.0, 32.6), (-10.8, 32.6), (-10.8, 29.2), (-17.9, 29.2), (-17.9, 23.2), (-10.8, 23.2), (-10.8, -7.2), (-32.6, -7.2),
                      (-32.6, -16.6), (4.2, -16.6), (4.2, -25.0), (42.4, -25.0), (44.5, -15.8), (49.9, -11.9), (56.6, -7.4), (56.6, 7.2), (20.0, 7.2), (20.0, 24.2), (4.4, 24.4), (4.4, 31.4), (2.8, 32.6),
                      (2.8, 55.0), (11.0, 54.6), (10.9, 65.4), (7.2, 65.8), (3.3, 66.2), (-1.6, 66.4), (-6.3, 66.4), (-12.3, 66.2)])
    # The end of the court: the roof rises to its crown and sweeps down over the entrance to the walk.
    mark = ['.###.......',
            '######.....',
            '#.#.###....',
            '#.#.#.##...',
            '#.#.#.###..',
            '#.#.#.#.###',
            '#######...#',
            '#.#.#.#...#',
            '#.#.#.#...#']
    return {'o': [outline], 'p': p, 'v': 152, 'g': mark}
