"""Taman Ismail Marzuki, the arts centre on Jalan Cikini Raya, Jakarta: its five main buildings.

Gedung Ali Sadikin (2022, architect Andra Matin): the long, narrow library and artists' lodging, 14 storeys, its upper
storeys climbing in steps from the street. Teater Jakarta: a glass foyer with a zigzag front under a pointed roof shell
that ends in an open prow on two joined columns. Graha Bhakti Budaya, rebuilt in 2022: a concrete box and stage tower
over a glass wedge. The planetarium: a white dome in a court of lower wings, with a round observatory tower. The car park
by the street, under a planted roof that rises from the ground.

Measured: outlines from OpenStreetMap (ways 1089094598, 485269892, 483594689, 483594690, 1089094594, relation 14502452);
the inner divisions, the steps, the dome (about 24.5 m across) and the shell from Esri's aerial view, moved to allow for its lean.
Estimated: all heights. The 14 storeys are published; the rest is set from the lean of the roofs in the aerial view, which
agrees with the storeys, and from people in the photographs: prow 26 m.
Seen: the long building from the street and its end; the hall from the south-west, from the air; the theatre from the
front, the north and the north-west; the planetarium in the architect's bird's-eye drawing and from the library.
Architect and storeys: The Jakarta Post and other press. The art institute next door and Menteng Park are left out.

Each building has its own frame; e and n are metres east and north of the pin (-6.189155, 106.8398854).
"""
import math


def draw(h):
    la, lo = -6.189155, 106.8398854
    w = h.site(90, la, lo)                      # along = east, out = south
    part = h.part
    p = []

    def frame(e, n, bearing):
        c = w.at(e, -n)
        return h.site(bearing, c[1], c[0])

    def en(pts):
        return w.ring([(e, -n) for e, n in pts])

    def slope(ring, base, top, fall, to):
        p.append([[ring], base, round(top, 1), round(fall, 1), 'skillion', round(to % 360), 0])

    # Gedung Ali Sadikin: along runs north-east from the street end, out runs south-east.
    s = frame(-184.2, -94.9, 44.1)
    b = s.box
    p.append(part(b(0, 202, 0, 14.5), 0, 5.5))
    p.append(part(b(4, 200, 2.5, 11.5), 5.5, 11))
    p.append(part(b(0, 202, 0, 14.5), 11, 12.2))
    p.append(part(b(-.8, 202, -.6, 15.2), 12.2, 29))
    p.append(part(b(0, 24, .2, 14.4), 29, 34.5))
    p.append(part(b(24, 202, .2, 14.4), 29, 31.5))
    for i in range(7):
        p.append(part(b(24 + 10.4 * i, 202, .2, 14.4), 31.5 + 3 * i, 34.5 + 3 * i))
    p.append(part(b(100, 112, 3, 11), 52.5, 56))

    # Graha Bhakti Budaya: along runs east-north-east, out runs south.
    s = frame(-24.5, 14.4, 68.1)
    b = s.box
    p.append(part(b(1, 40, 1, 37), 0, 11))
    p.append(part(b(0, 40, 0, 38), 11, 20))
    p.append(part(b(9, 38, 5, 29), 20, 22))
    p.append(part(b(40, 59, 0, 37), 0, 30))
    p.append(part(s.ring([(0, 38), (34.5, 38), (-4, 50.7)]), 0, 10.5))

    # Teater Jakarta: the foyer and the stage tower.
    foyer = [(17.6, -44.5), (43.8, -29.7 - 8), (52, -52), (61.3, -64), (70, -64.5), (74, -76.5), (40.9, -112.2), (20.1, -136.4),
             (16.2, -134.7), (12.7, -136.9), (-9, -126.6), (-9.3, -121.3), (-11.6, -121.2), (-27.9, -78), (-20.3, -74.7),
             (-23.4, -67.1), (-15.6, -63.8), (-18.5, -56.9), (-11.2, -53.8), (-14.1, -46.7), (10.1, -37.5)]
    hall = foyer[:1] + [(30, -52), (48, -60)] + foyer[3:]
    p.append(part(en(hall), 0, 11.5))
    # The glass wedge at the north corner, highest at its point.
    slope(en([(10.1, -37.5), (17.6, -44.5), (-9, -54), (-14.1, -46.7)]), 11.5, 16.5, 5, 249)
    p.append(part(en([(8, -90), (38, -103), (31, -121), (-1, -110)]), 11.5, 29.5))
    p.append(part(en([(-1, -110), (31, -121), (20, -134), (-7, -124)]), 11.5, 20))
    # The shell: a = distance back from the prow along its ridge; half-width of the flat crown and of the whole, crown and edge heights.
    t = frame(51, -31.5, 200.9)                 # along runs back from the prow, out runs west
    prof = [(0, 1.3, 2, 26, 24.5), (9, 2, 4.5, 26.6, 20), (18, 3, 8.5, 26.8, 13.5), (27, 4.5, 13, 26.6, 6.5), (38, 6, 17, 26, 8.5),
            (49, 7.5, 20.5, 25.2, 10.5), (60, 8.5, 22.5, 24, 11.5), (72, 9, 22, 22, 11.5), (84, 8, 18, 19, 11.5)]
    for (a0, c0, w0, z0, e0), (a1, c1, w1, z1, e1) in zip(prof, prof[1:]):
        z, e = (z0 + z1) / 2, (e0 + e1) / 2
        under = z - 2.5 if a1 <= 38 else 11.5
        p.append(part(t.ring([(a0, -c0), (a1, -c1), (a1, c1), (a0, c0)]), round(under, 1), round(z, 1)))
        for q in (-1, 1):
            foot = round(max(e - 1.5, 0), 1) if a1 <= 38 else min(11.5, round(e - .5, 1))
            slope(t.ring([(a0, q * c0), (a1, q * c1), (a1, q * w1), (a0, q * w0)]), foot, z, z - e, 200.9 + q * 90)
    # Its feet, and the two joined columns under the prow.
    for q in (-1, 1):
        p.append(part(t.box(26, 35, *sorted((q * 11, q * 15.5))), 0, 7))
    for q in (-1, 1):
        for z0, z1, o in ((0, 4, 2.6), (4, 8, 1.7), (8, 17, .9), (17, 24.5, 1.5)):
            p.append(part(t.box(19.5, 21.5, *sorted((q * (o - .7), q * (o + .7)))), z0, z1))

    # The planetarium: along runs east-north-east on the north front, out runs south.
    s = frame(-132, -81.2, 70.6)
    b = s.box
    p.append(part(b(0, 20, 1, 20), 0, 14))
    p.append(part(b(2, 26, 20, 65), 0, 13))
    p.append(part(b(6, 22, 28, 55), 13, 14.5))
    p.append(part(b(21, 73, 1, 11), 5, 6.2))
    for a in range(24, 73, 12):
        p.append(part(b(a, a + .8, 5.6, 6.4), 0, 5))
    p.append(part(b(60, 73, 12, 23), 0, 7))
    p.append([[s.circle(63, 15, 1.8, 16)], 7, 9.6, 1.8, 'dome', None, 0])
    p.append(part(b(56, 75.5, 23, 66), 0, 12))
    p.append(part(b(2, 75.5, 66, 95), 0, 17))
    p.append(part(s.circle(39.5, 44.5, 14), 0, 7))
    p.append([[s.circle(39.5, 44.5, 12.3)], 7, 19.5, 12.3, 'dome', None, 0])
    p.append([[s.circle(14, 23.5, 2.4, 20)], 13, 16.5, 2.4, 'dome', None, 0])
    # The round observatory tower.
    c = (-52.1, 58.9)
    p.append(part(w.circle(*c, 3.9), 0, 11))
    p.append([[w.circle(*c, 2.9)], 11, 15, 2.9, 'dome', None, 0])

    # The car park: its planted roof rises from the street corner.
    park = [(-164.7, -173.2), (-176.7, -127.1), (-138.5, -82.8), (-119.3, -138.5), (-113.5, -155.6)]
    slope(en(park), 0, 8.5, 7.5, 330)

    s1, s2, s3 = frame(-184.2, -94.9, 44.1), frame(-24.5, 14.4, 68.1), frame(-132, -81.2, 70.6)
    outline = [s1.box(0, 202, 0, 14.5), s2.ring([(0, 0), (59, 0), (59, 37), (34.5, 38), (-4, 50.7)]), en(foyer), s3.box(0, 75.5, 0, 95), en(park)]
    # The theatre's prow: the pointed shell over the two joined columns.
    mark = ['.....#.....',
            '....###....',
            '....###....',
            '...#####...',
            '...##.##...',
            '..##.#.##..',
            '..##.#.##..',
            '.##..#..##.',
            '.##.###.##.',
            '##..#.#..##',
            '##.##.##.##']
    return {'o': outline, 'p': p, 'v': 60, 'g': mark}
