"""Musee-Chateau d'Annecy, the castle of the counts of Geneva above the old town: towers and lodgings of the 13th to 16th
centuries round one long court (dates and names of the parts: the castle's coloured plan, Annecy's press pack 2021).
The museum and the lake observatory hold the whole castle.

Seen from the court, clockwise from the gate: Tour de la Reine, the gate range with its small inner court, Logis
Nemours, the Vieux Logis with its stair turret, Logis Neuf; behind them the towers Saint-Pierre and Saint-Paul; at the
far end Logis Perriere with a stair tower and the big Tour Perriere; the curtain wall closes the south side.

Measured: roof heights and slopes from IGN's LiDAR HD, taken as absolute heights less the court (476.7 m, level within
half a metre). Tour de la Reine 35.8 m, Tour Perriere 31.4 m. Outline from OpenStreetMap, which agrees with the survey.
The hill falls on the north and east, so the outer walls there stand 5 to 15 m taller than drawn. Read from
photographs: eaves of the stair turret and of the small Perriere tower. Estimated: the walls round the small gate court.
Left out: chimneys, dormers, finials, the corbelled gallery's brackets, garden terrace and its walls.

Frame: h.site(74) at 45.8976558, 6.1260521: `along` runs up the court away from the gate, towards the lake, `out` from the
lodgings across the court.
"""
import math


def draw(h):
    b = 74
    s = h.site(b, 45.8976558, 6.1260521)
    P, r, x = h.part, s.ring, s.box

    def plane(*pts):        # a block from the ground up under one sloping roof; pts: (along, out, height), the first three set the slope
        (a, c, e), (a1, c1, e1), (a2, c2, e2) = pts[:3]
        p, q, u, v = a1 - a, c1 - c, a2 - a, c2 - c
        d = p * v - q * u
        ga, go = ((e1 - e) * v - (e2 - e) * q) / d, (p * (e2 - e) - u * (e1 - e)) / d
        z = [e + (k[0] - a) * ga + (k[1] - c) * go for k in pts]
        mid = sum(k[0] for k in pts) / len(pts), sum(k[1] for k in pts) / len(pts)
        ring = sorted((k[:2] for k in pts), key=lambda k: math.atan2(k[1] - mid[1], k[0] - mid[0]))
        m = P(r(ring), 0, round(max(z), 2), round(max(z) - min(z), 2), 'skillion')
        m[5] = round((b + math.degrees(math.atan2(-go, -ga))) % 360, 1)
        return m
    W = (-31, -2.8, 23.6)                       # where the ridge of Logis Nemours starts
    N, E = (20, -1.9, 24.6), (35, -1.9, 24.6)   # ridge of Logis Neuf
    Q, R = (41.5, 22.8, 22), (56, 19.3, 22)     # ridge of Logis Perriere
    p = [
        # Tour de la Reine
        P(r([(-54.6, 24.8), (-39.9, 22.9), (-37.7, 37.9), (-52.6, 39.8)]), 0, 35.8, 11.3, 'pyramidal'),
        # gate range: wing, gatehouse, ranges round the small court
        P(x(-48.6, -43.8, 13, 23.6), 0, 17.6, 2.5, 'gabled'),
        P(r([(-49.9, 6), (-45.1, 6), (-44.4, 13.4), (-49.6, 13.4)]), 0, 20.5, 3.2, 'gabled'),
        P(r([(-49.5, -3.1), (-45.3, -3.3), (-45.3, 6.2), (-49, 6.2)]), 0, 17.9, 2.9, 'gabled'),
        P(r([(-50.1, -8.7), (-37, -10), (-37, -3.5), (-49.4, -3)]), 0, 17.7, 2.8, 'gabled'),
        P(x(-45.3, -40.5, -3.1, 6), 0, 6.9),
        P(x(-40.7, -38, -3.5, 5.6), 0, 13),
        # Logis Nemours, hipped at the gate end; its deeper part towards the garden
        plane((-38.3, 5.4, 16.1), (-9, 5.4, 16.1), W, (-9, -2.8)),
        plane((-38.2, -11.5, 16.9), (-7.5, -11.5, 16.9), W, (-7.5, -2.8)),
        plane((-38.2, -11.5, 16.5), (-38.3, 5.4, 16.5), W),
        plane((-38, -15.6, 15.2), (-26.2, -15.6, 15.2), (-38, -11.5, 16.9), (-26.2, -11.5)),
        plane((-14.8, -13.8, 14.6), (-7.8, -13.8, 14.6), (-14.8, -7.5, 17.8), (-7.8, -7.5)),
        # Vieux Logis: the great roof, a taller cross roof at its west end, the stair turret
        plane((-9, 5.3, 13.3), (17, 5.3, 13.3), (-9, -8.7, 21.8), (17, -8.7)),
        plane((-2, -26, 12.5), (18.2, -23, 12.5), (18.2, -8.7, 21.8), (-2, -8.7)),
        plane((-7.6, -15, 16.5), (-7.6, -4, 16.5), (-1.3, -15, 24.3), (-1.3, -4)),
        plane((3.5, -15, 20.2), (3.5, -4, 20.2), (-1.3, -15, 24.3), (-1.3, -4)),
        P(r([(.2, 1), (1.8, -.2), (4.2, -.2), (5.8, 1), (5.8, 5.7), (.2, 5.7)]), 0, 20.8, 3.6, 'pyramidal'),
        # towers Saint-Pierre and Saint-Paul
        P(r([(-7.2, -22), (-1.6, -26.3), (3.6, -19.5), (-2.8, -14.8)]), 0, 25.8, 6, 'pyramidal'),
        P(r([(18.2, -24.8), (28.4, -22.5), (27, -14.6), (18, -15.6)]), 0, 25.3, 7.6, 'pyramidal'),
        # Logis Neuf, hipped at both ends
        plane((16.6, 5.3, 15.9), (42.5, 5.3, 15.9), E, N),
        plane((17.6, -9.6, 15.9), (42.5, -9.6, 15.9), E, N),
        plane((42.5, 5.3, 15.9), (42.5, -9.6, 15.9), E),
        plane((16.6, 5.3, 15.9), (17.6, -9.6, 15.9), N),
        # Logis Perriere, its stair tower, Tour Perriere
        plane((36.1, 15.6, 13.4), (55.9, 12.6, 13.4), Q, R),
        plane((36.1, 15.6, 13.4), (35.9, 29.5, 13.4), Q),
        plane((41, 31.2, 13.2), (60.5, 21.8, 13.2), Q),
        plane(R, (60.5, 21.8, 13.2), Q),
        plane((35.9, 29.5, 13.4), (41, 31.2, 13.2), Q),
        P(x(35.5, 40.2, 26.6, 31.6), 0, 22, 3.2, 'pyramidal'),
        P(r([(61.9, 5.4), (71.5, 14.3), (62.6, 23.9), (52.3, 15.8)]), 0, 31.4, 6.7, 'pyramidal'),
        # curtain wall on the south side of the court
        P(r([(-38.6, 29.1), (-17.4, 27.9), (23.5, 29.4), (35.9, 28.8), (36, 31), (24.6, 32.2), (-15.5, 30.3), (-38.3, 32.2)]), 0, 6.4),
    ]
    outer = [(-50.1, -8.7), (-38.2, -9.9), (-38, -15.6), (-26.2, -14.9), (-26.2, -12.2), (-14.8, -12), (-14.6, -13.9), (-7.8, -12.5), (-5.3, -18.5),
             (-7.2, -22), (-1.6, -26.3), (18.2, -24.8), (28.4, -22.5), (27, -14.6), (18, -15.6), (17.8, -9.6), (42.5, -9.6), (42.5, 5.3), (-38.3, 5.5),
             (-45, 6.2), (-43.8, 22.9), (-39.9, 22.9), (-38.6, 29.1), (-17.4, 27.9), (23.5, 29.4), (35.9, 28.8), (36.1, 15.6), (55.9, 12.6),
             (61.9, 5.4), (71.5, 14.3), (62.6, 23.9), (60.5, 21.8), (41, 31.2), (24.6, 32.2), (-15.5, 30.3), (-38.3, 32.2), (-37.7, 37.9),
             (-52.6, 39.8), (-54.6, 24.8), (-48.6, 23.8), (-49.9, 6)]
    # the end of the court: Tour Perriere, the lodging's steep roof, the small tower
    return {'o': [r(outer)], 'p': p, 'v': 40, 'g': [
        '..#........',
        '.###.......',
        '#####...#..',
        '#######.##.',
        '.########..',
        '.##.#####..',
        '.###.#.##..',
        '.########..',
        '.##.#.###..',
        '.##########',
        '.##########']}
