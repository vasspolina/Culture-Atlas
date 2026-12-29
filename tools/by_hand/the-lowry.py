"""The Lowry, Pier 8, Salford Quays: theatres and galleries on the point of a pier, a metal-clad cluster with a long curved
canopy across the entrance, a round latticed tower beside it and a glazed drum at the water's end.

Measured: every roof level, from the Environment Agency's open 1 m laser survey (first return), laid on OpenStreetMap's
outline and building parts, which it fits once moved 1.5 m west; the plan is those parts (way 286457355 and the parts in it).
Heights are above the plaza at the entrance (25.4 m above sea level); the quay at the drum lies about 1.6 m lower, and the
drawing is level.
Estimated from photographs: the curve under the canopy and its two legs, where the tower's cladding ends and its open top
begins (about 33 m), the drum under its roof disc, and the width of the lower drum under its brim.
Seen: the entrance front, the south-east side and the drum end in photographs, and all roofs from the air.
Left out: the openings in the canopy's legs, plant, rails, lettering.

`along` runs east, towards the entrance plaza (bearing 90), `out` runs south, metres from h.site's point.
"""


def draw(h):
    s = h.site(90, 53.4707, -2.2964)
    part, box, ring = h.part, s.box, s.ring

    def slope(pts, base, top, roof, falls):
        return [[ring(pts)], base, top, round(roof, 2), 'skillion', falls, 0]
    fly = [(13.6, -32.9), (32.9, -31.2), (30.3, .3), (10.8, -1.4)]
    hall = [(30.8, -40.9), (63.8, -31.7), (72, -19.5), (70.3, -3), (60, 7.3), (26.5, 10.4), (27, .1), (30.3, .3), (32.9, -31.2), (30.2, -31.4)]
    north = [(-20.3, -41.6), (-18.7, -43.3), (44.9, -65.7), (42.1, -37.7), (30.8, -40.9), (30.2, -31.4), (-4.3, -32.3), (-4.6, -29.2), (-14.8, -29.9), (-16.1, -39.7)]
    south = [(-20, 2), (-5.6, -7.9), (11.2, -6.5), (10.8, -1.4), (27, .1), (26.5, 10.4), (37.4, 9.4), (36.4, 36.5), (35, 38.2)]
    p = [
        part(ring(north), 0, 13.2),                                                     # galleries on the north quay
        part(ring([(2, -48.5), (15.5, -47), (14.8, -33.5), (.8, -34.8)]), 13.2, 14.9),  # their rooflights
        part(ring([(17, -54), (31, -53), (30, -42.5), (16.2, -43.5)]), 13.2, 14.9),
        part(ring([(32, -60), (44.3, -59), (43.5, -50), (31.2, -51)]), 13.2, 14.9),
        part(ring(south), 0, 13.2),                                                     # south wing
        part(ring([(-7.3, 13.4), (-6.5, 18.4), (3.3, 19.5), (7.4, 21.8), (6.9, 27.3), (18.5, 28.3), (21, 29)]), 0, 3.9),
        part(ring([(7.6, 4.9), (22.3, 5.9), (21.3, 20.5), (6.6, 19.5)]), 13.2, 15.4),
        part(ring([(-14.8, -29.9), (13.4, -30.8), (11.2, -6.5), (-15, -9)]), 0, 12.6),  # between drum and stage
        part(ring([(-8.2, -25.8), (-6.4, -27.8), (-3.7, -28.6), (-1.1, -27.2), (-.2, -25.1), (-1.4, -10.3), (-2.8, -8.7), (-5.6, -7.9), (-7.9, -8.9), (-9.4, -11)]), 12.6, 17.7),
        part(ring(fly), 0, 26.2),                                                       # stage tower
        slope(hall, 0, 26.7, 8.1, 270),                                                 # the large theatre
        slope([(43.8, -53.6), (42.1, -37.7), (63.8, -31.7), (72, -19.5), (73, -30.5), (62.3, -45.6), (58.4, -46.6), (52.1, -44.3), (46.7, -48.2)], 0, 15.1, 4.9, 90),
        slope([(37.4, 9.4), (36.5, 15.4), (35.5, 29.4), (37.2, 29.5), (37.6, 26.3), (41.6, 24.8), (47.1, 17.9), (56.9, 18.9), (62.7, 15.1), (69.4, 7), (70.3, -3), (60, 7.3)], 0, 15.2, 6, 90),
        part(ring([(47.1, 17.9), (41.6, 24.8), (45.4, 35.1), (55.2, 35.7), (61.2, 27.5), (56.9, 18.9)]), 0, 15),
        # the drum at the point of the pier
        part(s.circle(-27.4, -20.2, 19.3), 0, 9),
        part(s.arc(-27.4, -19.4, 17, 23.3, 85, 240), 8.7, 9.6),
        part(s.circle(-27.4, -20.2, 13.4), 9, 17),
        part(s.circle(-27.4, -20.2, 16), 17, 17.7),
        part(s.circle(-27.4, -20.2, 11.5), 17.7, 18.8),
        # the tower: clad below, open lattice above
        part(s.circle(53.2, -51.4, 7.1), 0, 33),
        part(s.arc(53.2, -51.4, 6.4, 7.1, 0, 359.9, 36), 40.2, 40.9),
    ]
    import math
    for i in range(12):
        t = math.radians(30 * i)
        p.append(part(s.circle(53.2 + 6.75 * math.cos(t), -51.4 + 6.75 * math.sin(t), .35, 6), 33, 40.2))
    # the canopy, its curved underside in steps; its top climbs towards the plaza
    a, b, c, d = (73.7, -38.9), (90.9, -37.5), (86.2, 18.6), (68.6, 17.1)
    mix = lambda q, r, t: (q[0] + (r[0] - q[0]) * t, q[1] + (r[1] - q[1]) * t)
    p.append(slope([a, b, c, d], 12.4, 17.1, 3.9, 275))
    for t, u, z in ((.1, .9, 11.2), (.2, .8, 10), (.3, .68, 8.9)):
        p.append(part(ring([mix(a, b, t), mix(a, b, u), mix(d, c, u), mix(d, c, t)]), z, z + 1.2))
    for o in (-29, 8):
        x = 80.3 - (o + 10) * .08
        for w, lo, hi in ((4.2, 0, 3), (3.5, 3, 6), (2.8, 6, 8.9)):
            p.append(part(box(x - w, x + w, o - 1, o + 1), lo, hi))
    outline = ring([(44.9, -65.7), (43.8, -53.6), (46.1, -52.8), (46.8, -54.7), (49, -57.3), (52.8, -58.6), (56.5, -57.7), (59.6, -54.6), (60.3, -50.8), (62.3, -45.6),
                    (73, -30.5), (73.7, -38.9), (90.9, -37.5), (86.2, 18.6), (68.6, 17.1), (69.4, 7), (62.7, 15.1), (56.9, 18.9), (61.2, 27.5), (55.2, 35.7), (45.4, 35.1),
                    (41.6, 24.8), (37.6, 26.3), (36.4, 36.5), (35, 38.2), (21, 29), (6.9, 27.3), (7.4, 21.8), (3.3, 19.5), (-6.5, 18.4), (-7.3, 13.4), (-23.1, 4.5), (-28.7, 4.2), (-36.7, 1.7),
                    (-42.4, -2.2), (-48.6, -10.8), (-50.5, -19.7), (-49.3, -28.3), (-45.7, -35.1), (-38.8, -41.4), (-35.5, -35.9), (-27.7, -38.9), (-17.5, -36.5), (-20.3, -41.6)])
    # The entrance front: the long curved canopy on its two legs, the theatre above it, the tower on the right.
    mark = ['.........#.',
            '........#.#',
            '........#.#',
            '...###..###',
            '..#####.###',
            '..#####.###',
            '###########',
            '.##########',
            '..#.....###',
            '..#.###.###',
            '.##.###.###']
    return {'o': [outline], 'p': p, 'v': 285, 'g': mark}
