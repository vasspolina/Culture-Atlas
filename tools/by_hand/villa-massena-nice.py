"""Villa Massena, musee d'art et d'histoire, 65 rue de France, Nice: Victor Massena's winter house of 1898-1901, by Hans-Georg Tersling
with Aaron Messiah, a museum since 1921 (the city of Nice and the regional tourism office).

A three-storey block behind a parapet, with a low tiled roof. The garden front, to the south, steps forward and has a portico in the
middle that swells into a half-round of columns with a terrace on top. A lower wing with a half-round glazed end lies on the
east side; a flat-roofed carriage porch stands before the north door.

Sources: photographs of the garden front (Cote d'Azur tourism, the city of Nice), a street photograph of the west side (Panoramax, 2024), the
outline in OpenStreetMap, IGN's aerial photograph and LiDAR HD. Measured, to about half a metre and above the garden: the plan, parapet
18.9 m, roof 23 m, portico, porch and side wings 7.9 m, east half-round 7.4 m. The ground is about 1.5 m lower along the north and
west walls. Estimated: the columns, the floor of the portico (1.5 m), and the open sides of the north porch, which only the aerial
photograph shows. Left out: the roof lantern and dormers, statues and all carved ornament.

Frame: h.site(90, 43.6952, 7.25894): `along` is east, `out` is south, in metres.
"""
import math


def draw(h):
    s = h.site(90, 43.6952, 7.25894)
    P, b, r = h.part, s.box, s.ring

    def half(a, o, rad, d0, n=16):
        return r([(a + rad * math.cos(math.radians(d0 + 180 * k / n)), o + rad * math.sin(math.radians(d0 + 180 * k / n))) for k in range(n + 1)])
    p = [
        # the block, its southern part, the middle of the garden front, the roof
        P(b(-21.4, 16.6, -15.3, 1.9), 0, 18.9),
        P(b(-17.7, 13.1, 1.9, 9.0), 0, 18.9),
        P(b(-9.4, 3.8, 9.0, 9.7), 0, 19.3),
        P(b(-17.4, 12.8, -14.6, 8.3), 18.4, 23.0, 4.4, 'hipped'),
        # portico: floor, columns, terrace
        P(b(-9.4, 3.8, 9.7, 11.3), 0, 1.5), P(half(-2.8, 11.3, 4.8, 0), 0, 1.5),
        P(b(-9.4, 3.8, 9.7, 11.3), 6.7, 7.9), P(half(-2.8, 11.3, 4.8, 0), 6.7, 7.9),
        P(b(-9.4, -7.6, 9.7, 11.2), 1.5, 6.7), P(b(2.0, 3.8, 9.7, 11.2), 1.5, 6.7),
        # north porch
        P(b(-5.2, 0.9, -22.5, -15.3), 6.7, 7.9),
        # east wing with its half-round, and the two low corners on the south
        P(b(16.6, 19.6, -14.0, 0.9), 0, 8.0),
        P(half(19.6, -3.1, 3.8, -90), 0, 7.4),
        P(b(13.1, 15.6, 1.9, 7.7), 0, 7.9),
        P(b(-20.9, -17.7, 1.9, 7.0), 0, 7.9),
    ]
    p += [P(s.circle(-2.8 + 4.3 * math.cos(math.radians(d)), 11.3 + 4.3 * math.sin(math.radians(d)), .33, 12), 1.5, 6.7) for d in (6, 40, 73, 107, 140, 174)]
    p += [P(b(a, a + .9, c, c + .9), 0, 6.7) for a in (-5.2, 0.0) for c in (-22.5, -16.2)]
    o = [(-21.4, -15.3), (-5.2, -15.3), (-5.2, -22.5), (0.9, -22.5), (0.9, -15.3), (16.6, -15.3), (16.6, -14.0), (19.6, -14.0), (19.6, -6.9),
         (22.3, -5.8), (23.4, -3.1), (22.3, -0.4), (19.6, 0.9), (15.6, 0.9), (15.6, 7.7), (13.1, 7.7), (13.1, 9.0), (3.8, 9.0), (3.8, 11.3),
         (2.0, 11.3), (0.6, 14.7), (-2.8, 16.1), (-6.2, 14.7), (-7.6, 11.3), (-9.4, 11.3), (-9.4, 9.0), (-17.7, 9.0), (-17.7, 7.0), (-20.9, 7.0),
         (-20.9, 1.9), (-21.4, 1.9)]
    return {
        'o': [r(o)],
        'p': p,
        'v': 12,
        # the garden front: three rows of windows, the loggia above and the round portico below
        'g': [
            '###########',
            '#.#.....#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#######.#',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '..#######..',
        ],
    }
