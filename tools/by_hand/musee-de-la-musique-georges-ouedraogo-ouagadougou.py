"""Musée de la musique Georges Ouédraogo, avenue d'Oubritenga, Ouagadougou.

A cluster of earth-coloured rooms under domes, once the seat of ADAUA, an association for African architecture (atlas
record). From two photographs on Flickr ("Music Museum. Ouagadougou, Burkina Faso" by Emeka B, the front on the avenue;
"Museum of music - under renovation" by Sigma Delta) and a satellite picture of December 2025 (Esri). OpenStreetMap
has only a rough four-sided outline, so each dome was placed from the satellite picture.

The front, from left to right: a wide low dome, a small one, the entrance with the great dome behind it on an upper storey,
a tall round tower-like room, then low round rooms. Measured on the satellite picture: where the domes and walls stand and
how wide they are. Estimated: all heights, from the passer-by and the door in the photograph (low rooms 3 m, upper storey
5.4 m, great dome 7.4 m). The upper storey over the rooms behind the front, and the low roofs along the east and south,
are read from above only. `along` runs north and `out` east from the pin.
"""


def draw(h):
    s = h.site(0, 12.37352778, -1.51683333)
    part = h.part
    ring = lambda *en: s.ring([(n, e) for e, n in en])          # corners as (east, north)
    p = []

    def dome(e, n, r, spring, top):
        p.append(part(s.circle(n, e, r, 24), spring, top, top - spring, 'dome'))

    # Along the avenue: the wide low dome and the small one, with the low rooms that join them.
    p.append(part(s.circle(10.5, 10, 4.2, 28), 0, 3.0))
    dome(10, 10.5, 3.7, 3.0, 4.8)
    p.append(part(s.circle(9.0, 3.2, 2.7, 24), 0, 2.9))
    dome(3.2, 9.0, 2.1, 2.9, 3.9)
    p.append(part(ring((3, 11), (8, 14), (9, 7), (4, 7)), 0, 2.9))
    p.append(part(ring((10.3, 13.5), (13.4, 13), (15, 17), (12.2, 18.2)), 0, 2.8))
    p.append(part(ring((0.5, 7.5), (5.5, 7), (4.5, 3), (0.5, 3)), 0, 3.4))      # the entrance
    # The great dome on its two-storey drum, and the tall round room beside the entrance.
    p.append(part(s.circle(0.8, 6.2, 4.5, 32), 0, 5.6))
    dome(6.2, 0.8, 4.1, 5.6, 7.4)
    p.append(part(s.circle(0.8, -0.9, 3.3, 28), 0, 6.5))
    dome(-0.9, 0.8, 2.6, 6.5, 7.0)
    # The rooms behind, on the upper storey, each under its own shallow dome.
    p.append(part(ring((-3.6, -1), (0, -3), (0, -7), (4.5, -9.6), (10, -9), (11, -5.5), (14.5, -7), (17.5, -6.5), (19, -3.6),
                       (22, -0.6), (19.5, 2), (19, 5), (16.5, 7), (13.6, 5), (10, 2), (2, -1)), 0, 5.2))
    for e, n, r in ((16.5, 3.9, 2.3), (12.9, -0.4, 2.0), (18.8, -1.0, 2.0), (15.0, -4.8, 2.1), (2.6, -5.8, 2.1), (7.8, -6.6, 2.1)):
        dome(e, n, r, 5.2, 6.1)
    # Low flat roofs stepping down along the east and south sides.
    p.append(part(ring((19.3, 7.6), (21, 7), (23.5, 3), (25, 0), (26.2, -4), (23.5, -8.6), (9.5, -11.6), (10.5, -8), (18, -6), (22.3, -0.8), (19.3, 3)), 0, 3.0))
    p.append(part(s.circle(-11.0, 7.0, 1.8, 20), 0, 2.8))
    # The low group to the south-west, round its own small domes.
    p.append(part(ring((-15.8, -4), (-11.6, -0.6), (-6, -0.8), (-5.2, -3), (-6.2, -8), (-6.6, -13.6), (-10, -15.2), (-17.5, -14.6),
                       (-21, -13.8), (-20, -9.4), (-17, -7)), 0, 2.9))
    p.append(part(s.circle(-12.0, -20.0, 1.9, 20), 0, 2.9))
    dome(-20.0, -12.0, 1.4, 2.9, 3.5)
    dome(-12.4, -4.0, 2.2, 2.9, 3.9)
    dome(-7.8, -5.8, 1.6, 2.9, 3.6)
    dome(-14.0, -8.6, 1.3, 2.9, 3.5)
    p.append(part(ring((-1.5, -7.2), (4.2, -11), (1.5, -13.4), (-4.6, -10.6)), 0, 3.4, 0.6, 'hipped'))     # a tiled roof in the court
    outline = ring((-15.8, -4), (-11.6, -0.6), (-6, -0.8), (-4.2, 0.8), (-2.6, 3.7), (0.4, 4.2), (0.6, 9), (3.2, 11.7), (7.5, 14),
                   (10.3, 14.6), (12.2, 18.2), (15, 17), (13.6, 13), (14.2, 10.5), (13, 7.6), (16.5, 7), (19.3, 7.6), (21, 7),
                   (23.5, 3), (25, 0), (26.2, -4), (23.5, -8.6), (9.5, -11.6), (7, -12.8), (4.2, -11), (1.5, -13.4), (-6.6, -13.6),
                   (-10, -15.2), (-17.5, -14.6), (-21.6, -13.2), (-21.9, -11.4), (-20, -9.4), (-17, -7))
    mark = ['...###.....',
            '..#####.###',
            '.######.###',
            '.#.#.#..#.#',
            '.######.###',
            '###..##.###',
            '####.##.###',
            '#.##.##.#.#',
            '#.##..#.###']
    return {'o': [outline], 'p': p, 'v': 150, 'g': mark}
