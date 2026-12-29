"""Museo Universidad de Navarra, on the university's campus in Pamplona, by Rafael Moneo: a long, angular building of plain
sand-pink concrete, set into a grass slope.

The auditorium rises at the west end under one steep roof, highest at the back. A long lower block with a roof terrace runs along the
forecourt, and the galleries stand along it as separate boxes turned to different angles, their roofs a little above the terrace.
The entrance is cut back under a canopy between the two.

Sources: photographs from the air, the forecourt and both ends (architecture press, the architect's site), the architect's model and
plans, the national aerial. Measured from the aerial: the plan, to 1 or 2 m. No measured heights exist (the national lidar is older than
the building): 9.5 m for the terrace block, 11 to 11.8 for the galleries, 18 falling to 13 for the auditorium come from the proportions
in the photographs. The slope buries part of the back and east sides; the drawing stands on level ground. OpenStreetMap's outline is simpler
than the building.

Frame: h.site(104) at 42.80347, -1.657576: `along` runs roughly east, `out` south to the forecourt, in metres.
"""


def draw(h):
    s = h.site(104, 42.80347, -1.657576)
    P, r = h.part, s.ring
    base = [(-39, -55.5), (-10.5, -50), (-10.5, -45.5), (-6.5, -44), (-9, -31), (15, -31.5), (33, 1.5), (36, 1.5), (55.5, 43), (29.5, 54), (24, 36.5),
            (28, 33), (27, 24), (21.5, 17), (8, 4.5), (1, -3), (-1.5, 4.5), (-12, 1.5), (-23, -2), (-46, -10), (-46.5, -14.5), (-52, -16)]
    hall = P(r([(-35, -52), (-12, -48), (-19, -9.5), (-41, -14)]), 9.5, 18, 5, 'skillion')
    hall[5] = 204
    boxes = [
        ([(-9, -27), (15, -31.5), (30, 0), (18, 9.5)], 11.6),              # large gallery
        ([(1, 11.5), (8, 4.5), (21.5, 17), (14, 24)], 11.2),               # the three along the forecourt
        ([(22, 9), (31, 3.5), (38, 18), (28, 22)], 11),
        ([(15, 25), (25, 22.5), (28, 31), (19, 35)], 11.2),
        ([(24, 36.5), (29, 33), (29, 24), (41, 18.5), (53, 41.5), (31, 52)], 11.8),
        ([(-17, -4), (-17, -10), (-14, -10), (-11.5, -15), (-5, -8), (-8, -3)], 12)]
    p = [P(r(base), 0, 9.5), hall]
    p += [P(r(g), 0 if i < 5 else 9.5, z) for i, (g, z) in enumerate(boxes)]
    p += [
        P(r([(-10, 1), (-2, 3.3), (1, -3), (8, 4.5), (1, 11.5), (-3, 8)]), 3.8, 5),          # canopy
        P(r([(-1.5, 3), (1, -3), (8, 4.5), (3.5, 9)]), 0, 3.8),                             # doors under it
        P(r([(14, 24), (21.5, 17), (27, 23), (15, 25)]), 0, 9.5),
        P(r([(-49.5, -39), (-46.5, -39), (-49, -24), (-50.5, -24)]), 0, 7)]
    o = [(-39, -55.5), (-10.5, -50), (-10.5, -45.5), (-6.5, -44), (-9, -31), (15, -31.5), (33, 1.5), (36, 1.5), (55.5, 43), (29.5, 54), (24, 36.5), (19, 35),
         (14, 24), (1, 11.5), (-10, 1), (-23, -2), (-46, -10), (-46.5, -14.5), (-52, -16)]
    return {'o': [r(o)], 'p': p, 'v': 20, 'g': [
        '##.........',
        '####.......',
        '#####......',
        '#####......',
        '###########',
        '#.....#.#.#',
        '###########',
        '#...#.#####',
        '#...#.#####',
        '###########']}
