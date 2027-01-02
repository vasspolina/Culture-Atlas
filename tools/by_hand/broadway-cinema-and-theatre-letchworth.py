"""Broadway Cinema and Theatre, Eastcheap, Letchworth Garden City: brick cinema with a faceted corner front.

Outline: OpenStreetMap way 135859246. Heights: Environment Agency 1 m lidar, laid on the outline with a shift of 1.4 m,
all measured from the pavement at the corner entrance: front block 13.6 m, auditorium ridge 17.4 m, back block 8.8 m,
low strip at the far end 3.6 m. The street falls about 1.2 m towards the far end; the drawing has level ground.
Checked on photographs of the corner, both street sides and the aerial. The raised white crown over the front, the lit
canopy with the film titles, window frames and roof plant are left out.
`along` runs east-north-east along the south street side, `out` runs south-south-east.
"""


def draw(h):
    s, p = h.site(81.5, 51.97726, -0.22862), h.part
    up = s.slope
    plan = [(-23.1, -2), (-23, 5.8), (-17.6, 10.5), (-10.5, 10.5), (-9.6, 9.3), (7, 8.8), (7.8, 9.6), (19, 9.6), (19, 3.6),
            (30.8, 3.6), (31.4, -15.1), (-9.9, -15.1)]
    parts = [
        p(s.ring([(-23.1, -2), (-23, 5.8), (-18.4, 9.8), (-12.5, 9.8), (-12.5, -10.5), (-14.6, -10.5)]), 0, 13.6),   # corner front
        p(s.ring([(-14.6, -10.5), (-12.5, -10.5), (-12.5, -12.6)]), 0, 13),
        p(s.ring([(-18.4, 9.8), (-17.6, 10.5), (-10.5, 10.5), (-10.5, 9.8)]), 0, 13),
        p(s.ring([(-12.5, -12.6), (-9.9, -15.1), (19.3, -15.1), (19.3, 9.6), (7.8, 9.6), (7, 8.8), (-9.6, 9.3), (-12.5, 9.8)]), 0, 11.6),
        p(s.ring([(-12.5, -12.6), (-10.3, -14.7), (-3.8, -14.7), (-3.8, -8.5), (-12.5, -8.5)]), 11.6, 14.4),         # raised flanks
        p(s.box(-12.5, -3.8, 3, 9.2), 11.6, 14.4),
        p(s.ring([(-3.8, 8.2), (7.2, 8.2), (7.8, 9.6), (7, 8.8), (-3.8, 9.1)]), 11.6, 12.9),                         # south wall
        up([(-12.5, -14.7), (19.3, -14.7)], [(-12.5, -3), (8.7, -3)], 11.6, 17.4),                                 # main roof
        up([(-12.5, 8.7), (19.3, 8.7)], [(-12.5, -3), (8.7, -3)], 11.6, 17.4),
        up([(19.3, -14.7), (19.3, 8.7)], [(8.7, -3.3), (8.7, -2.7)], 11.6, 17.4),
        up([(-15.3, -6), (-15.3, 0)], [(-12.5, -4.5), (-12.5, -1.5)], 13.6, 16.6),
        p(s.box(19.3, 26.2, -15.1, 3.6), 0, 8.8),
        p(s.box(20, 24, -13.5, -9), 8.8, 10.9),
        p(s.ring([(26.2, -15.1), (31.4, -15.1), (30.8, 3.6), (26.2, 3.6)]), 0, 3.6),
    ]
    return {'o': [s.ring(plan)], 'p': parts, 'v': 62,
            'g': ['...#####...',
                  '.#########.',
                  '###########',
                  '##.##.##.##',
                  '##.##.##.##',
                  '##.##.##.##',
                  '###########',
                  '##..#.#..##',
                  '##..#.#..##']}
