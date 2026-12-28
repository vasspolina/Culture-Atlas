"""Museu Nacional do Traje, Lumiar, Lisbon: the pink Angeja-Palmela palace, with its arcaded front on a gravel court, a long wing on the
street, and older ranges behind.

Built after the 1755 earthquake and enlarged in the 19th century (OpenStreetMap, from the city's open data). Plan: OpenStreetMap's
outline; the ranges and ridges inside it are read from the aerial (Esri). Heights are estimated from the museum's photograph of the
court front, scaled on its 28 m length: 8 m to the cornice, 11.3 m to the ridge, with the double slope of that roof. The photographs
found show only that front: the street wing is taken at the same height because the two roofs meet level at the corner, and the heights
of the ranges at the back and to the north are guesses. Left out: dormers, balconies, the walls and gates of the court.
`along` runs north-east (bearing 57) with the street wing, `out` runs south-east to the street; the court front faces along.
"""


def draw(h):
    s = h.site(57, 38.775163, -9.164985)

    def roof(a0, a1, o0, o1, base, top, rise, shape='gabled', d=None):
        q = h.part(s.box(a0, a1, o0, o1), base, top, rise, shape)
        q[5] = d
        return q
    p = [h.part(s.box(9, 16.2, -9, 19.5), 0, 4),                                   # court wing: ground floor behind three arches
         h.part(s.box(16.2, 19.4, 13.8, 19.5), 0, 4), h.part(s.box(16.2, 19.4, -9, 2.8), 0, 4),
         h.part(s.box(18.4, 19.4, 9.4, 10.4), 0, 4), h.part(s.box(18.4, 19.4, 6.2, 7.2), 0, 4),
         h.part(s.box(9, 19.4, -9, 19.5), 4, 8),
         roof(18, 19.4, -9, 19.5, 8, 9.5, 1.5, 'skillion', 57), roof(9, 10.4, -9, 19.5, 8, 9.5, 1.5, 'skillion', 237),
         roof(10.4, 18, -9, 19.5, 8, 11.3, 1.8),
         h.part(s.box(-35.6, 9, 9.7, 19.4), 0, 8),                                 # street wing
         roof(-35.6, 9, 18.1, 19.4, 8, 9.5, 1.5, 'skillion', 147), roof(-35.6, 9, 9.7, 11, 8, 9.5, 1.5, 'skillion', 327),
         roof(-35.6, 10.4, 11, 18.1, 8, 11.3, 1.8),
         roof(-22, 9, -.6, 9.7, 0, 10.6, 2.8),                                     # range behind it
         h.part(s.ring([(-47.6, 15.4), (-37.9, 1.7), (-25.8, 9.7), (-32.4, 19)]), 0, 9.8, 2.4, 'hipped'),
         roof(9, 19.4, -24, -9, 0, 10.4, 2.8),                                     # ranges to the north
         h.part(s.ring([(.5, -22.3), (11.7, -37.8), (19.7, -32), (9, -14.6)]), 0, 9.5, 2.5, 'hipped'),
         h.part(s.ring([(19.4, -26.5), (29, -24.7), (29, -20.8), (19.4, -20)]), 0, 5),
         h.part(s.ring([(21.9, -39), (38.4, -41.1), (39, -36.6), (22.4, -34.5)]), 0, 5.5, 1.5, 'gabled'),
         h.part(s.ring([(22.4, -34.5), (28.2, -35.2), (29, -24.7), (23.5, -25.6)]), 0, 5.5, 1.5, 'gabled'),
         h.part(s.ring([(29, -20.8), (44.4, -19), (43.5, -8.1), (29, -8.7)]), 0, 4)]
    o = s.ring([(28.9, -24.7), (29, -20.8), (44.4, -19), (43.5, -8.1), (19.4, -9), (19.4, 19.5), (-32, 19.4), (-35.8, 18.5),
                (-47.6, 15.4), (-37.9, 1.7), (-25.8, 9.7), (-22, 3), (-22, -.6), (9, -.6), (9, -14.6), (.5, -22.3), (11.7, -37.8),
                (19.7, -32), (22.7, -32.4), (21.9, -39), (38.4, -41.1), (39, -36.6), (28.2, -35.2)])
    return {'o': [o], 'p': p, 'v': 272, 'g': [
        '..#######..',
        '.#########.',
        '###########',
        '###########',
        '##.##.##.##',
        '##.##.##.##',
        '###########',
        '###########',
        '#..#...#..#',
        '#..#...#..#']}
