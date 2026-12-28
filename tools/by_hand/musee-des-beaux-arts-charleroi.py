"""Musee des Beaux-Arts, Charleroi: the former stables of the Caporal Tresignies gendarmerie barracks, turned into the city's museum by
Goffart Polome Architectes (ArchDaily project 999123). The great concrete porch on the west gable is theirs.

One brick range 109 m long under a slate roof, with a gabled end wall on the square, two gabled cross bays standing forward on both long
sides and a small gabled dormer at every bay between them.
Plan: the Walloon survey's outline in OpenStreetMap, which the 2024 aerial confirms.
Measured (Wallonia's open lidar surface of 2021-22, less the terrain, from the ground of the square): ridge 17.8 m, eaves about 12.3 m, the end
gable's parapet 18.7 m, cross bays 17 m, dormers 14.6 m, spaced 6.4 m. The street ground at the west gable is 1.5 m higher than the square.
Estimated from a straight-on photograph: the porch, 4 m wide and 8.5 m high, about 1 m deep.
Left out: the chimneys, the stone caps of the gables and the round police tower on the square.
`along` runs east with the long side (bearing 81.2), `out` south towards the square, from 50.412222 N, 4.453083 E.
"""


def draw(h):
    s = h.site(81.2, 50.412222, 4.453083)
    box = lambda a0, a1, o0, o1, base, top, roof=0, shape='': h.part(s.box(a0, a1, o0, o1), base, top, roof, shape)
    p = [box(-35.6, 73.2, -5.9, 7.9, 0, 17.8, 5.5, 'gabled')]
    # The two end walls, standing a little above the roof
    for a0, a1 in ((-35.8, -35), (72.5, 73.3)):
        q = box(a0, a1, -5.9, 7.9, 0, 18.7, 6.2, 'gabled')
        q[6] = 1        # the ridge runs across the thin wall
        p.append(q)
    # The cross bays, through the whole depth, and the dormers between them
    p += [box(-3.7, 3.4, -7.9, 9.9, 0, 17, 4.4, 'gabled'), box(34.1, 41.3, -8.3, 9.7, 0, 17, 4.4, 'gabled')]
    for first in (-32, 6.4, 43.6):
        for i in range(5):
            a = first + 6.35 * i
            p += [box(a - .9, a + .9, -5.9, -2.6, 12, 14.6, 1, 'gabled'), box(a - .9, a + .9, 4.6, 7.9, 12, 14.6, 1, 'gabled')]
    # The concrete porch: sill, two sides and the tall block over the doors
    p += [box(-36.9, -35.8, -1, 3, 0, 1.5), box(-36.9, -35.8, -1, -.5, 1.5, 5), box(-36.9, -35.8, 2.5, 3, 1.5, 5), box(-36.9, -35.8, -1, 3, 5, 10)]

    o = [(-36.9, -1), (-35.8, -1), (-35.8, -5.9), (-3.7, -5.9), (-3.7, -7.9), (3.4, -7.9), (3.4, -5.9), (34.1, -5.9), (34.1, -8.3), (41.3, -8.3), (41.3, -5.9), (73.3, -5.9)]
    o += [(73.3, 7.9), (41.3, 7.9), (41.3, 9.7), (34.1, 9.7), (34.1, 7.9), (3.4, 7.9), (3.4, 9.9), (-3.7, 9.9), (-3.7, 7.9), (-35.8, 7.9), (-35.8, 3), (-36.9, 3)]
    # The west gable, with the tall porch cut in it.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '####...####',
            '####...####',
            '####...####',
            '####...####',
            '####...####']
    return {'o': [s.ring(o)], 'p': p, 'v': 48, 'g': mark}
