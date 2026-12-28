"""Kasama Nichido Museum of Art, three buildings on a wooded hillside in Kasama.

By the road stands the exhibition hall: a long blank stone bar, and in front of it a low canopy, a sloping glazed hall and a dark
wedge of a tower with a gridded lantern hung on its side. A path through a bamboo garden leads to the other two, side by side on
the slope behind: the French hall, a long bar under a roof that floats on slanting struts at its upper end, with a glass box on
its side, and the Japanese hall, a tall white block over a pillared ground floor. The museum's own signboard names all three.
Plan: OpenStreetMap for the exhibition hall; the two others, which it does not map, are off the aerial of the Geospatial Information
Authority, so good to about 1 m. No height is published: estimated off photographs, bar 9 m, tower 15 m, canopy 4.3 m, French
hall 8 m at its lower end, Japanese hall 12 m. Each stands on its own lowest ground (the hillside rises about 5 m along the French
hall). Seen: the entrance side of each; their backs only from above. Left out: the sculptures, the gallery across the car park.
`along` runs south-east (bearing 146) down the exhibition hall, `out` south-west; the two halls behind have a frame at bearing 38.
"""


def draw(h):
    s = h.site(146, 36.3845, 140.25833)
    t = h.site(38, 36.38339, 140.25766)
    p = []

    def add(f, pts, top, base=0, roof=0, falls=None):
        q = h.part(f.ring(pts), base, top, roof, 'skillion' if roof else '')
        if roof:
            q[5] = falls
        p.append(q)

    # The exhibition hall: the stone bar.
    bar = [(-28, 0), (28.2, .4), (28.1, 8), (-28, 7.4)]
    add(s, bar, 9)
    # The canopy and the wall that closes the forecourt.
    canopy = [(-15.2, -20.9), (1.6, -14.6), (-.6, -8.8), (-6, -7), (-11.8, -6), (-16.4, -9.2)]
    add(s, canopy, 4.3, 3.3)
    add(s, [(-11, -19.3), (1.6, -14.6), (-.6, -8.8), (-6, -7), (-9.5, -9)], 3.3)
    add(s, [(-15.9, -14.5), (-13.6, -13.8), (-14.2, -9.2), (-16.4, -9.2)], 3.3)
    add(s, [(-21.5, -23.3), (-15.2, -20.9), (-11, -19.3), (-11.3, -18.6), (-21.8, -22.5)], 5.2)
    # The glazed hall between it and the bar.
    hall = [(-11.8, -6), (-6, -7), (-.6, -8.8), (4.1, -6.9), (8.3, -3.5), (9.2, .2), (-15.5, 0)]
    add(s, hall, 6.8, 0, 1, 146)
    # The white block, the wedge, the lantern.
    add(s, [(-8.5, -11.5), (-1, -9), (-1.8, -5.5), (-9, -7.5)], 8.6)
    add(s, [(-8.6, -6.6), (-1.6, -1.6), (-.2, -3.6), (-3, -5.6)], 15)
    add(s, [(-9.6, -10), (-6.2, -8.6), (-7.3, -5.7), (-10.7, -7.1)], 12.2, 8.6)
    # The French hall: the lower bar, the upper end under its floating roof, the glass box.
    add(t, [(-39, -2), (-5, -8), (-4.4, -4), (-9.5, 3.6), (-37.2, 7.8)], 8)
    add(t, [(-4.4, -4.6), (9, -6), (9.4, -.6), (-9.5, 3.6)], 8.4)
    add(t, [(-9.5, -4.2), (14.6, -6.2), (15.1, -1.2), (-9.5, 4.4)], 10.6, 10)
    add(t, [(-6, -5.4), (13.2, -7), (13.3, -6.2), (-6, -4.6)], 10)
    add(t, [(-20, 5.2), (-5, 2.6), (-4.2, 5.4), (-19.4, 8.4)], 7, 3.6)
    # The Japanese hall.
    add(t, [(-21, 16), (-3, 12.6), (-.6, 28.4), (-20.4, 30)], 12)
    add(t, [(-1.6, 23.6), (2, 23.2), (2, 29.8), (-9, 31), (-9.4, 28.8), (-.6, 28.4)], 8)
    o = [s.ring([(-28, 0), (-15.5, 0), (-11.8, -6), (-16.4, -9.2), (-15.2, -20.9), (1.6, -14.6), (-.6, -8.8), (4.1, -6.9), (8.3, -3.5), (9.2, .2), (28.2, .4), (28.1, 8), (-28, 7.4)]),
         t.ring([(-39, -2), (-5, -8), (14.6, -6.2), (15.1, -1.2), (-4.2, 5.4), (-19.4, 8.4), (-37.2, 7.8)]),
         t.ring([(-21, 16), (-3, 12.6), (-1.6, 23.6), (2, 23.2), (2, 29.8), (-9, 31), (-20.4, 30)])]
    # The forecourt: the canopy, the lantern on the wedge, the glazed hall, the stone bar.
    mark = ['.....#.....',
            '...#.##....',
            '...#.##...#',
            '...#.##..##',
            '..##.##.###',
            '..#####.###',
            '#######.###',
            '......#.###',
            '#.###.#.###',
            '#.###.#.###']
    return {'o': o, 'p': p, 'v': 135, 'g': mark}
