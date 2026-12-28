"""Museo del Risorgimento, Palazzo Moriggia, Via Borgonuovo 23, Milan: the palace Giuseppe Piermarini rebuilt for the
marquis Giovanni Battista Moriggia from 1775.

Four ranges of three storeys round a square court of honour with an arcade, in line with the street door, and a second
court to the south. Under one skin of red tiles.

Measured: the plan, both courts and the eaves (15.5 m on the street, 14.9 m on the garden) from the Lombardy region's town
map, which OpenStreetMap does not have; the stair and lift head between the courts, 18.4 m. The roofs' ridges are read off the
region's aerials of 2015 and 2021, which lean opposite ways.
Estimated: the roofs' rise (about 22 degrees), and the porch of columns with its balcony, scaled from photographs. The
south-west corner's roof has more hips than the plain one drawn.
Left out: the small wings in the garden behind, which no photograph shows, and the court's arcade.

Frame: `along` runs south-south-east (146.7 degrees) down Via Borgonuovo; `out` runs west-south-west, away from the street.
"""


def draw(h):
    b = 146.7
    s = h.site(b, 45.4721, 9.18975)

    def ridge(pts, eaves, rise, way, shape='gabled'):
        return [[s.ring(pts)], eaves - 0.2, eaves + rise, rise, shape, (b + way) % 360, 0]
    p = [
        h.part(s.ring([(-20.4, -12.9), (21.7, -12.8), (21.2, -3.0), (6.5, -3.9), (1.8, -4.6), (-10.2, -5.8), (-20.8, -6.4)]), 0, 15.5),   # street range
        h.part(s.ring([(-20.8, -6.4), (-10.2, -5.8), (-11.4, 4.8), (-22.6, 3.8), (-22.3, 1.0), (-21.2, -1.0)]), 0, 14.9),                # north
        h.part(s.ring([(-22.7, 3.2), (-11.4, 4.8), (0.9, 5.9), (6.2, 6.1), (15.9, 6.9), (15.9, 13.1), (0.4, 13.1), (-23.4, 10.1)]), 0, 14.9),   # garden range
        h.part(s.ring([(1.8, -4.6), (6.5, -3.9), (6.2, 6.1), (0.9, 5.9)]), 0, 15.5),                                                      # between the courts
        h.part(s.ring([(16.6, -3.4), (21.2, -3.0), (20.4, 7.6), (16.2, 7.4)]), 0, 15.5),                                                  # south
        h.part(s.ring([(0.4, 12.6), (19.9, 13.1), (19.6, 21.3), (-0.1, 19.5)]), 0, 14.9),                                                 # south-west corner
        ridge([(-20.6, -13.7), (21.7, -13.6), (21.3, -4.4), (-20.9, -4.9)], 15.5, 1.8, 90),
        ridge([(-20.9, -9.2), (-9.9, -9.2), (-11.2, 8.6), (-22.6, 7.4)], 14.9, 2.1, 0),
        ridge([(-23.2, 3.8), (15.9, 5.9), (15.9, 13.4), (-23.7, 10.8)], 14.9, 1.7, 90),
        ridge([(1.5, -9.2), (6.9, -9.2), (6.4, 9.2), (0.7, 9.2)], 15.5, 1.0, 0),
        [[s.ring([(16.3, -9.0), (21.5, -9.0), (20.4, 7.6), (15.9, 7.4)])], 15.3, 17.2, 1.7, 'skillion', (b + 180) % 360, 0],
        ridge([(-0.4, 12.4), (20.0, 12.9), (19.8, 22.0), (-0.6, 20.3)], 14.9, 1.8, 90, 'hipped'),
        h.part(s.ring([(6.1, -7.6), (10.1, -7.3), (9.7, -3.7), (5.8, -4.0)]), 15.0, 18.4),                                                # stair head
        # the porch over the street door
        h.part(s.box(-8.0, -1.2, -14.2, -12.8), 6.0, 7.2),
        h.part(s.box(-7.6, -6.6, -14.0, -12.8), 0, 6.0),
        h.part(s.box(-2.6, -1.6, -14.0, -12.8), 0, 6.0),
    ]
    o = [s.ring([(-20.4, -12.9), (21.7, -12.8), (20.4, 7.6), (16.2, 7.4), (15.9, 13.0), (19.9, 13.1), (19.6, 21.3), (-0.1, 19.5), (0.4, 13.1),
                 (-23.4, 10.1), (-22.3, 1.0), (-21.2, -1.0), (-20.8, -6.4)]),
         s.ring([(-10.2, -5.8), (1.8, -4.6), (0.9, 5.9), (-11.4, 4.8)]),
         s.ring([(6.5, -3.9), (16.6, -3.4), (15.9, 6.9), (6.2, 6.1)])]
    return {'o': o, 'p': p, 'v': 222, 'g': [
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '#.#.###.#.#',
        '#.#.#.#.#.#',
        '###.#.#.###',
        '###.#.#.###']}
