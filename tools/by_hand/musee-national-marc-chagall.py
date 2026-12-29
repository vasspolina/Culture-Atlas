"""Musée national Marc Chagall, Nice: one long stone storey in a garden, by André Hermant, opened in 1973.

The entrance range has a concrete parapet that runs in shallow folds. At its west end stands the taller office block with a
stair tower, at its east end the many-sided auditorium; behind, the hall of the Biblical Message goes south with saw-toothed
walls, and a small hexagonal room hangs off its side.

Measured: the outline from OpenStreetMap; every height from IGN's open lidar models (LiDAR HD, surface and terrain, half-metre
cells), above the garden in front of the entrance. The ground falls about 4 m to the south and east, which the map's flat
ground cannot show. Seen in photographs: the garden front and the west block (marcchagall.com, French Ministry of Culture),
the whole from above on IGN's aerial photograph. Architect and dates: Ministry of Culture. Estimated: the depth of the roof
folds, half a metre as the lidar has it, drawn as plain ridges. The open-air theatre to the north-east and the pool are left out.

`along` runs along the garden front to the east-south-east; `out` runs away from the garden, to the south-south-west.
"""


def draw(h):
    s = h.site(110.7, 43.709114, 7.269389)
    part = h.part

    def fold(a0, a1, o0, o1):
        q = part(s.box(a0, a1, o0, o1), 0, 5.2, 0.7, 'gabled')
        q[5] = 110.7    # the ridge runs back from the front
        return q

    p = []
    # The entrance range: folded roofs either side of a flat spine.
    for i in range(7):
        p.append(fold(-20 + 6 * i, -14 + 6 * i, -13.9, -8.7))
    p.append(part(s.box(22, 25, -13.9, -8.7), 0, 5.0))
    p.append(part(s.box(-20, 25, -8.7, -6), 0, 5.5))
    for a0 in (4, 10, 16):
        p.append(fold(a0, a0 + 6, -6, -2))
    p.append(part(s.box(22, 25, -6, -2), 0, 5.0))
    p.append(part(s.box(-20, -11.4, -6, 0.6), 0, 5.2))
    # The west block and its tower.
    west = [(-21.6, -18.5), (-29.9, -18.6), (-29.9, -11.2), (-31.5, -10.5), (-30.6, -9), (-30.4, 0.8), (-27.6, 0.8), (-26.4, 2.9),
            (-22.8, 0.7), (-20, 0.6), (-20, -13.9), (-21.6, -13.9)]
    p.append(part(s.ring(west), 0, 6.5))
    p.append(part(s.box(-26, -19.8, -11.4, -4.4), 6.5, 8.8))
    # The hall of the Biblical Message, its lanterns, the hexagonal room and the link to it.
    hall = [(-11.4, -5.5), (-11.4, 0.6), (-9, 4.8), (-12.3, 6.8), (-11, 8.7), (-13.3, 10.4), (-13.3, 17.6), (-9.4, 24.3), (-8.1, 22.6),
            (1.7, 22.6), (0.5, 20.6), (2.9, 16.6), (0.5, 12.4), (2.6, 9), (0, 4.9), (2.7, 0.5), (1.1, -2), (3.4, -5.5)]
    solid = [(-11.4, -5.5), (-11.4, 0.6), (-9, 4.8), (-12.3, 6.8), (-11, 8.7), (-10, 10.4), (-10, 23.3), (-9.4, 24.3)] + hall[8:]
    p.append(part(s.ring(solid), 0, 6.7))
    for o0, o1 in ((-0.8, 2.6), (7.2, 10.8), (14.6, 18.6)):
        for a0, a1 in ((-8.6, -5.6), (-2.6, 0.4)):
            p.append(part(s.box(a0, a1, o0, o1), 6.7, 7.2))
    p.append(part(s.ring([(-15.4, 10.2), (-10, 10.2), (-10, 23.3), (-14.8, 15.1)]), 0, 5.5))
    hexa = [(-21.9, 9.7), (-17.2, 9.7), (-14.8, 13.9), (-17.2, 18.1), (-22, 18.1), (-24.6, 13.9)]
    p.append(part(s.ring(hexa), 0, 6.9, 0.3, 'pyramidal'))
    # The auditorium under a very low peak.
    aud = [(25, -13.9), (40.3, -14.1), (41.9, -15.6), (46.2, -8.1), (47.8, -7.6), (45.9, -4.2), (41.5, 3.1), (41.9, 4.5), (28.6, 4.6), (25.1, -2.1)]
    p.append(part(s.ring(aud), 0, 7.6, 0.8, 'pyramidal'))

    outline = s.ring([(-21.6, -13.9), (-21.6, -18.5), (-29.9, -18.6), (-29.9, -11.2), (-31.5, -10.5), (-30.6, -9), (-30.4, 0.8), (-27.6, 0.8),
                      (-26.4, 2.9), (-22.8, 0.7), (-11.4, 0.6), (-9, 4.8), (-12.3, 6.8), (-11, 8.7), (-13.3, 10.2), (-17.2, 9.7), (-21.9, 9.7),
                      (-24.6, 13.9), (-22, 18.1), (-17.2, 18.1), (-15.4, 15.1), (-14.8, 15.1)] + hall[7:-1] + [(25.1, -2.1), (28.6, 4.6),
                      (41.9, 4.5), (41.5, 3.1), (45.9, -4.2), (47.8, -7.6), (46.2, -8.1), (41.9, -15.6), (40.3, -14.1)])
    # Its mark: the low front with its folded parapet, the tower behind at the right.
    mark = ['........##.',
            '........###',
            '.#...#..###',
            '###.###.###',
            '###########',
            '#.#.....#.#',
            '#.#.#.#.#.#',
            '###########']
    # From the garden, towards the entrance.
    return {'o': [outline], 'p': p, 'v': 201, 'g': mark}
