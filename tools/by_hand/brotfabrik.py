"""Brotfabrik, Caligariplatz 1, Berlin: the arts centre in an old bakery, a yellow two-storey corner house whose blank front to the square ends in one broad
gable with cut corners. The bakery grew from an inn of the 19th century and took about its present form in 1914 (brotfabrik-berlin.de/historie).

Measured: plan, Berlin's LoD2 ground plan, which agrees with the city's 2024 true orthophoto; heights, Berlin's laser surface model (DOM1), above the square
at 51.4 m above the sea: roofs of the two wings 10.5 m, the lower roof between them 7.5, front wall 10.8.
Worked out from frontal photographs (Bing image search thumbnails) against that height: the cut corners start at 7.2 m and take about 3 m of the front on
either side. Seen also from above in the district's aerial photograph (berlin.de).
Estimated: the slope of the roofs towards the middle, to about 1 m.
Left out: the two chimneys, signs, the awning, and the low building on the side street behind (its height and use are not certain).

Frame: h.site(90, 52.5527, 13.4303): `along` runs east, `out` south to the square.
"""
import math


def draw(h):
    s = h.site(90, 52.5527, 13.4303)
    E, R, M = 7.2, 10.5, 7.5            # eaves, roofs of the wings, roof between them

    def slope(pts, lo, hi, falls):
        """A roof that falls towards the bearing given."""
        q = h.part(s.ring(pts), lo, hi, round(hi - lo, 2), 'skillion')
        q[5] = falls
        return q

    plan = [(6.9, 4.8), (16.7, 3.3), (17.4, 6.9), (32.6, 7.5), (30.1, 17.1), (8.7, 16.1)]
    P = [
        h.part(s.ring(plan), 0, E),
        h.part(s.ring([(19.3, 7), (24.6, 7.2), (24.2, 16.4), (19.3, 16.2)]), E, M),
        # west wing
        h.part(s.ring([(9.6, 4.4), (16.7, 3.3), (17.1, 6.9), (17.1, 16.1), (11.9, 15.9)]), E, R),
        slope([(6.9, 4.8), (9.6, 4.4), (11.9, 15.9), (8.7, 15.8)], E, R, 278),
        slope([(17.1, 6.9), (19.3, 7), (19.3, 16.2), (17.1, 16.1)], M, R, 90),
        # east wing
        h.part(s.ring([(26, 7.25), (30.8, 7.45), (28.4, 16.6), (25.7, 16.5)]), E, R),
        slope([(24.6, 7.2), (26, 7.25), (25.7, 16.5), (24.2, 16.4)], M, R, 270),
        slope([(30.8, 7.45), (32.6, 7.5), (30.2, 16.7), (28.4, 16.6)], E, R, 104),
        # the front wall and its cut corners
        h.part(s.ring([(11.9, 15.8), (27.2, 16.5), (27.2, 17), (11.9, 16.25)]), 0, 10.8),
        slope([(8.7, 15.65), (11.9, 15.8), (11.9, 16.25), (8.7, 16.1)], E, 10.8, 272),
        slope([(27.2, 16.5), (30.2, 16.6), (30.1, 17.1), (27.2, 17)], E, 10.8, 92),
    ]
    return {
        'o': [s.ring(plan)],
        'p': P,
        'v': 340,
        'g': ['..#######..',
              '.#########.',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '####.#.####',
              '###########',
              '###.#.#.###',
              '###.#.#.###'],
    }
