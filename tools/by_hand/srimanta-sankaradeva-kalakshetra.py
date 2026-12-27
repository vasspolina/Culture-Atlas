"""Srimanta Sankaradeva Kalakshetra, Guwahati: the museum at the middle of the grounds, the hall beside it and the red
gallery across the drive.

The museum is a white concrete hexagon with open floors on tall columns under three tiers of tiled roof, facing a round
fountain. The long cream hall to its east has a low sheet roof on posts over its battlements. The red gallery stands on
two feet over the drive, with a footbridge from its end across the pond. The twin-arched street gate (some 260 m north
of the museum), the craft village and the open-air theatre are left out.
Not in OpenStreetMap: the plan is measured on Esri World Imagery, moved 3 m south for the lean of the picture, good to
2 or 3 m. Heights are scaled from people in photographs from the north and are good to about 1.5 m: museum eaves 16 m
and top 22.5, hall 11 and its canopy 14.5, gallery 9.5. The museum's floor levels are estimated within those, as are
the eastern wings of the hall, seen mainly from above, and the bridge.

`along` runs north, `out` runs east, from the middle of the museum.
"""
import math


def draw(h):
    s = h.site(0, 26.130657, 91.822384)
    part, p = h.part, []

    def hexagon(r):
        return [(r * math.cos(math.radians(20.5 + 60 * k)), r * math.sin(math.radians(20.5 + 60 * k))) for k in range(6)]

    def six(r, z0, z1, *roof):
        p.append(part(s.ring(hexagon(r)), z0, z1, *roof))

    # The museum: recessed rooms, open floors on columns, the closed top floor.
    six(15.5, 0, 12)
    six(18.5, 4, 5)
    six(21, 7.6, 8.4)
    six(21.6, 11.6, 12.5)
    six(17.5, 12.5, 15.2)
    six(21.9, 15.2, 16)
    c = hexagon(20.8)
    for k in range(6):
        (a0, o0), (a1, o1) = c[k], c[(k + 1) % 6]
        for t in (0, 1 / 3, 2 / 3):
            a, o = a0 + (a1 - a0) * t, o0 + (o1 - o0) * t
            p.append(part(s.box(a - .45, a + .45, o - .45, o + .45), 0, 15.2))
        # the boxed windows that push out of the top floor
        q = hexagon(1)
        (b0, d0), (b1, d1) = q[k], q[(k + 1) % 6]
        p.append(part(s.ring([(r * (b0 + (b1 - b0) * t), r * (d0 + (d1 - d0) * t)) for r, t in ((17, .36), (20.4, .39), (20.4, .61), (17, .64))]), 12.9, 14.9))
    # The three tiers of roof.
    six(18.6, 16, 16.6)
    six(15.2, 16.6, 17.2)
    six(13.4, 17.2, 18.6)
    six(14.6, 18.6, 19.1)
    six(11.6, 19.1, 19.7)
    six(7.8, 19.7, 21)
    six(8.7, 21, 22.5, 1.2, 'pyramidal')

    # The hall: points measured on the aerial view, in its pixels.
    def at(x, y):
        return (89.6 - .12 * y, .12 * x - 36.4)

    def wing(pts, z0, z1, roof=0, shape=''):
        p.append(part(s.ring([at(*q) for q in pts]), z0, z1, roof, shape))

    wing([(432, 420), (668, 376), (686, 466), (450, 518)], 0, 10.4)
    wing([(432, 420), (412, 440), (408, 485), (450, 518)], 0, 10.4)
    wing([(429, 416), (668, 372), (687, 470), (448, 522)], 10.4, 11)
    for x0, y0, x1, y1 in ((440, 428, 455, 510), (516, 414, 532, 493), (592, 400, 608, 476), (660, 386, 678, 460)):
        for x, y in ((x0, y0), (x1, y1)):
            a, o = at(x, y)
            p.append(part(s.box(a - .2, a + .2, o - .2, o + .2), 11, 13))
    wing([(424, 414), (666, 367), (690, 470), (444, 527)], 13, 14.5, 1.3, 'gabled')
    wing([(668, 370), (780, 342), (850, 425), (824, 538), (752, 484), (688, 468)], 0, 11.5)
    wing([(664, 366), (782, 338), (855, 424), (826, 543), (748, 489), (690, 472)], 11.5, 13.5, 1.6, 'hipped')
    wing([(845, 430), (978, 428), (968, 508), (832, 512)], 0, 11)
    wing([(840, 426), (983, 424), (973, 512), (828, 516)], 11, 13, 1.6, 'hipped')

    # The red gallery over the drive: two feet, a long room with rounded ends, a flat vault of a roof.
    t = math.radians(49)

    def turn(x, y):
        return (103.4 + x * math.cos(t) - y * math.sin(t), -60.9 + x * math.sin(t) + y * math.cos(t))

    def long(x, y, z0, z1, cut=0, *roof):
        p.append(part(s.ring([turn(*q) for q in ((x, -y + cut), (x, y - cut), (x - cut, y), (-x + cut, y), (-x, y - cut), (-x, -y + cut), (-x + cut, -y), (x - cut, -y))]
                             if cut else [turn(*q) for q in ((x, -y), (x, y), (-x, y), (-x, -y))]), z0, z1, *roof))

    for a, b in ((-12.4, -7), (7, 12.4)):
        p.append(part(s.ring([turn(*q) for q in ((a, -3), (b, -3), (b, 3), (a, 3))]), 0, 5))
    long(12.4, 3, 5, 8.6, 1.4)
    long(12.9, 3.5, 5, 5.4, 1.5)
    long(12.9, 3.5, 8.6, 9.1, 1.5)
    long(11.8, 2.4, 9.1, 9.6, 1)
    # The arched footbridge.
    for a, b, z in ((12.4, 15.5, 1.2), (15.5, 19, 1.8), (19, 24, 2.2), (24, 27.5, 1.8), (27.5, 30.5, 1.2)):
        p.append(part(s.ring([turn(*q) for q in ((a, -1.4), (b, -1.4), (b, 1.4), (a, 1.4))]), z - .5, z))

    outline = [s.ring(hexagon(21)),
               s.ring([at(*q) for q in ((432, 420), (668, 370), (780, 342), (848, 428), (978, 428), (968, 508), (832, 512), (824, 538), (752, 484), (686, 468), (450, 518), (408, 485), (412, 440))]),
               s.ring([turn(*q) for q in ((-12.4, -3), (12.4, -3), (12.4, 3), (-12.4, 3))])]
    # The three roofs, the closed top floor and the open floors on columns.
    mark = ['....###....',
            '...#####...',
            '..#######..',
            '###########',
            '#.###.###.#',
            '###########',
            '#..#...#..#',
            '###########',
            '#..#...#..#',
            '#..#...#..#',
            '###########']
    return {'o': outline, 'p': p, 'v': 155, 'g': mark}
