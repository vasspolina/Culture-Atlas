"""Palac Lucerna, Prague (built 1907 to 1921, Vaclav Havel builder): one plot running through the block from Vodickova to
Stepanska, with a street house at each end and the halls, the arcade and its light wells between them.

The plan is OpenStreetMap's (from the Czech building register). Heights are measured from the Czech state surveyor's open
surface and terrain models (CUZK, about 0.5 m cells as served), from the street at 198 m above the sea: both street houses
28 to 30 m, hall roof 19.5, middle ranges 17 to 21, the lift and stair tower 34. The fronts are drawn from photographs of both
streets: on Vodickova two shallow bays with a gablet over each and a low curved gable between, on Stepanska a wide low gable.
The width of the bays, how far they stand out (1 m) and the height of the gablets (32.5 m) are estimates.
`along` runs north-east with Vodickova (bearing 36), `out` runs south-east, from Vodickova (-51) to Stepanska (+50).
"""


def draw(h):
    s = h.site(36, 50.08113, 14.42582)
    b, part, ring = s.box, h.part, s.ring

    def front(q0, q1, back, base, top, roof=0, shape=''):
        # A piece of the slanting Stepanska front, between two shares of its length.
        (a0, o0), (a1, o1) = (-13.0, 55.4), (18.1, 47.6)
        x0, y0, x1, y1 = a0 + (a1 - a0) * q0, o0 + (o1 - o0) * q0, a0 + (a1 - a0) * q1, o0 + (o1 - o0) * q1
        return part(ring([(x0, y0), (x1, y1), (x1 - 0.24 * back, y1 - 0.97 * back), (x0 - 0.24 * back, y0 - 0.97 * back)]), base, top, roof, shape)

    def lean(r, base, top, roof, toward):
        q = part(r, base, top, roof, 'skillion')
        q[5] = toward
        return q

    p = [
        # The house on Vodickova: the body, the two bays from the second floor, the middle, the higher roof behind.
        part(ring([(-13.2, -51.0), (20.6, -51.0), (19.7, -30.7), (-12.7, -30.7)]), 0, 28.0),
        part(b(-6.8, 14.2, -51.6, -51.0), 0, 28.0),
        part(b(-6.8, -2.6, -52.2, -51.0), 8.0, 28.0),
        part(b(10.0, 14.2, -52.2, -51.0), 8.0, 28.0),
        part(b(-12.9, 20.0, -46.0, -37.5), 28.0, 30.0),
        part(b(-6.2, -3.2, -51.8, -46.0), 28.0, 32.5, 2.5, 'gabled'),
        part(b(10.6, 13.6, -51.8, -46.0), 28.0, 32.5, 2.5, 'gabled'),
        part(b(-2.6, 10.0, -51.6, -50.0), 28.0, 29.0),
        part(b(-1.0, 8.4, -51.6, -50.0), 29.0, 30.2),
        part(b(1.0, 6.4, -51.6, -50.0), 30.2, 31.0),
        part(b(-13.2, -11.6, -51.0, -46.0), 28.0, 31.0),
        part(b(19.0, 20.6, -51.0, -46.0), 28.0, 31.0),
        part(s.circle(3.8, -34.2, 2.0, 12), 28.0, 31.5),
        # The back court, and the great hall with its roof curving up from it.
        part(ring([(-12.7, -30.7), (19.7, -30.7), (18.1, -30.0), (17.4, -25.0), (-12.6, -25.0)]), 0, 5.0),
        part(b(9.0, 17.6, -30.7, -24.0), 0, 12.5),
        lean(ring([(-13.0, -25.6), (17.2, -25.6), (16.6, -19.0), (-13.3, -19.0)]), 0, 18.0, 6.0, 306),
        part(ring([(-13.3, -19.0), (16.6, -19.0), (14.6, -7.0), (-15.6, -7.0), (-14.0, -11.0)]), 0, 19.5),
        # The ranges round the light wells: lower on the south-west, higher on the north-east, four bridges between.
        part(ring([(-15.8, -7.5), (-7.6, -7.2), (-7.0, 25.0), (-14.8, 25.0), (-15.8, 12.8), (-17.1, 8.6), (-17.1, 3.5)]), 0, 17.6),
        part(ring([(5.5, -7.2), (14.0, -7.2), (15.1, 10.7), (16.0, 26.0), (4.2, 26.0), (4.2, 3.8), (5.5, 3.8)]), 0, 21.3),
        part(b(0.6, 4.2, 3.8, 25.0), 0, 17.2),
        part(b(-7.6, 5.5, -7.2, 3.8), 0, 13.0),
        part(s.circle(-3.6, -0.2, 3.4, 20), 13.0, 15.5, 2.0, 'dome'),
        part(b(-7.0, 0.6, 3.8, 25.0), 0, 9.5),
    ]
    for o in (5.0, 10.0, 15.3, 20.6):
        p.append(part(b(-7.0, 0.6, o - 0.9, o + 0.9), 9.5, 17.2))
    p += [
        # The house on Stepanska: stepping up from the wells to the street, with its tower and its low front gable.
        part(ring([(-14.6, 25.0), (-7.1, 25.0), (-7.1, 34.3), (2.0, 34.3), (2.0, 25.0), (16.2, 26.0), (16.6, 37.0), (-14.2, 37.0)]), 0, 25.3),
        part(b(-7.1, 2.0, 25.0, 34.3), 0, 21.0),
        part(ring([(-14.2, 36.6), (4.0, 36.6), (4.0, 26.5), (16.2, 26.5), (18.1, 47.6), (3.4, 51.3), (-13.0, 55.4), (-13.8, 45.5), (-12.0, 45.0)]), 0, 29.0),
        part(b(7.6, 15.9, 26.6, 31.0), 29.0, 32.4),
        part(b(7.6, 15.9, 31.0, 39.2), 29.0, 34.2),
        front(0.12, 0.30, -0.9, 8.0, 27.0),
        front(0.70, 0.88, -0.9, 8.0, 27.0),
        front(0.30, 0.70, 1.6, 29.0, 30.0),
        front(0.37, 0.63, 1.6, 30.0, 31.0),
    ]
    outline = [ring([(-13.2, -51.3), (20.6, -51.2), (19.7, -30.7), (18.1, -30.7), (15.1, -11.7), (13.9, -6.1), (15.1, 10.7), (16.0, 26.9), (14.5, 26.9), (14.4, 31.3), (16.4, 31.4), (18.1, 47.6),
                     (-13.0, 55.4), (-13.8, 45.5), (-11.8, 45.0), (-12.6, 37.6), (-14.2, 37.5), (-15.9, 8.6), (-17.1, 8.6), (-17.1, 3.5), (-15.8, -7.5), (-14.2, -9.1), (-13.4, -15.2), (-12.3, -39.0)])]
    # The front on Vodickova: a gablet over each bay, the curved gable between, the shop windows and the sign.
    mark = ['..#.....#..',
            '.###.#.###.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#..#...#..#',
            '#..#...#..#']
    return {'o': outline, 'p': p, 'v': 140, 'g': mark}
