"""Kherson Art Museum (Oleksii Shovkunenko): the former City Duma on the corner of Soborna Street, built in 1905-1906
(the years on its front; Adolf Minkus, according to Google Arts & Culture), with a clock tower over the corner.

Sources: four Wikimedia Commons photographs from the street corner and one on dev.ua square to the front; Esri's aerial
view for the roofs; and OpenStreetMap's outline (way 320667761), an L with a 33 m front and a 55 m side wing. The
building has been damaged by shelling since 2022 and scaffolded; it is drawn whole, as the photographs show it.
Plan positions along the front are scaled off the square photograph. Heights are estimates from the same photographs:
wing balustrade 15 m, centre cornice 17, its attic 22, tower 26.5 (a guide speaks of a view from over 30 m, which the
photographs do not bear out).

`along` runs east along the front from the tower corner, `out` south to the street, measured from the record's pin.
"""
import math


def draw(h):
    s = h.site(66.7)
    S = -9.2        # the west end of the front, along

    def ring(pts):
        return s.ring([(a + S, o) for a, o in pts])

    def box(a0, a1, o0, o1):
        return ring([(a0, o0), (a1, o0), (a1, o1), (a0, o1)])

    def octagon(a, o, across, turn=0.5):
        r = across / 2 / math.cos(math.pi / 8)
        return ring([(a + r * math.cos((turn + k) * math.pi / 4), o + r * math.sin((turn + k) * math.pi / 4)) for k in range(8)])

    def corner(d):
        return ring([(-d, 20.5), (-d, 26.2 + d * 0.5), (4.2 - d * 0.4, 31.3 + d), (6.6 + d * 0.5, 31.3 + d), (6.6 + d * 0.5, 20.5)])

    P = h.part
    p = [
        # the side wing, hipped at its far end, with its cornice
        P(box(0.3, 18.2, -24.0, 21.0), 0, 13.6),
        P(box(0, 18.4, -24.3, 21.0), 13.6, 14.0),
        P(box(0.5, 18.0, -23.8, 24.0), 14.0, 17.4, 3.4, 'hipped'),
        P(box(0.1, 0.6, -23.8, 20.5), 14.0, 14.8),
        # the front range: entrance bays on both sides of the centre, with balustrades
        P(box(6.0, 33.0, 7.2, 30.7), 0, 13.6),
        P(box(6.0, 33.4, 6.9, 31.1), 13.6, 14.0),
        P(box(6.6, 10.4, 29.8, 30.5), 14.0, 15.0),
        P(box(26.4, 33.0, 29.8, 30.5), 14.0, 15.0),
        P(box(25.0, 32.8, 8.0, 29.6), 14.0, 16.4, 2.4, 'hipped'),
        # balcony line above the first floor
        P(box(6.6, 32.9, 30.7, 31.5), 8.4, 9.0),
        # the taller centre: walls, cornice, roof, balustrade
        P(box(10.4, 26.2, 15.0, 31.3), 0, 16.4),
        P(box(10.0, 26.6, 14.7, 31.9), 16.4, 17.0),
        P(box(10.6, 26.0, 15.2, 30.4), 17.0, 19.4, 2.4, 'hipped'),
        P(box(10.6, 26.0, 30.5, 31.3), 17.0, 18.0),
        # its attic: a stepped gable up to a pedimented panel
        P(box(13.4, 23.2, 30.4, 31.3), 18.0, 18.6),
        P(box(14.6, 22.0, 30.4, 31.3), 18.6, 19.2),
        P(box(16.2, 20.4, 30.2, 31.4), 19.2, 21.0),
        P(box(15.9, 20.7, 30.1, 31.6), 21.0, 21.3),
        P(box(16.7, 19.9, 30.2, 31.5), 21.3, 21.7),
        P(box(17.6, 19.0, 30.2, 31.5), 21.7, 22.1),
    ]
    for a in (11.3, 25.3):          # the two pinnacles
        p.append(P(box(a - 0.6, a + 0.6, 30.2, 31.4), 17.0, 18.6))
        p.append(P(s.circle(a + S, 30.8, 0.5, 10), 18.6, 20.6, 1.6, 'cone'))
    # the corner bay under the tower, with its cut corner, balcony, cornice and parapet
    p += [
        P(corner(0), 0, 14.2),
        P(corner(0.7), 8.4, 9.0),
        P(corner(0.4), 14.2, 14.6),
        P(corner(-0.2), 14.6, 15.6),
    ]
    # the clock tower
    ta, to = 4.4, 26.6
    p += [
        P(octagon(ta, to, 5.6), 15.6, 16.6),
        P(octagon(ta, to, 4.9), 16.6, 17.4),
        P(octagon(ta, to, 4.0), 17.4, 21.4),
        P(octagon(ta, to, 4.8), 21.0, 21.5),
        P(octagon(ta, to, 3.7), 21.5, 25.0),
        P(octagon(ta, to, 4.5), 25.0, 25.5),
        P(octagon(ta, to, 4.0), 25.5, 26.5),
    ]
    for da, do in ((0, 2.1), (-2.1, 0), (2.1, 0), (0, -2.1)):    # the columned window bays of its lower stage
        p.append(P(box(ta + da - 0.8, ta + da + 0.8, to + do - 0.4, to + do + 0.4), 17.0, 20.6))
    o = [ring([(0, 25.9), (4.4, 31.3), (32.6, 31.3), (33.4, 7.2), (18.3, 7.0), (18.3, -24.0), (0.3, -24.0)])]
    # The front: the clock tower at the left, the attic over the taller centre.
    mark = ['###........',
            '###........',
            '#.#....#...',
            '###...###..',
            '###.#.###.#',
            '###.#######',
            '###########',
            '#.###.#.#.#',
            '###########',
            '#.###.#.#.#',
            '###########']
    return {'o': o, 'p': p, 'v': 348, 'g': mark}
