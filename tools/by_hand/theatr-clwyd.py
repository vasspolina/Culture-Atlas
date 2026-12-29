"""Theatr Clwyd, Raikes Lane, Mold: the brick theatre of the 1970s as rebuilt by Haworth Tompkins, finished in 2025.

Sources: the architects' own drawings at a scale (roof plan, section A-A, north elevation; haworthtompkins.com), the
aerial taken after the works, two photographs from the air and three of the front.
Measured: the kept roofs from the Welsh Government's open 1 m lidar, which was flown before the works (shifted 1.5 m
west and 1.5 m north onto the map): fly tower, auditorium, workshops. They agree with the section within 0.3 m.
From the drawings, to about 0.2 m: the new front hall with its canopy, the raised studio roof, the new workshop to the
north, and all positions. The old brick tower at the front is gone, so it is not drawn.
Estimated: the slope of the south-west stair tower and of the north-east wall.
Heights are above the paved square at the front (139.0 m above sea); the ground is about 3.6 m higher at the back.
Left out: roof plant and vents, the balcony on the front, the park walls and the shelter by the road.
`along` runs at 117 degrees, `out` at 207 degrees (towards the front square). X and Y turn the roof plan's own points
into metres.
"""


def draw(h):
    s = h.site(117, 53.1793, -3.1368)
    P = h.part
    X = lambda x: round((x - 661.5) / 6.45 + 27.7, 2)
    Y = lambda y: round((y - 172) / 6.45 - 20, 2)
    B = lambda x0, x1, y0, y1, b, t, r=0, k='': P(s.box(X(x0), X(x1), Y(y0), Y(y1)), b, t, r, k)
    stair = B(239, 269, 430, 460, 0, 11.2, 2.4, 'skillion')
    stair[5] = 207
    ne = B(757, 787, 85, 157, 0, 14.4, 2.9, 'skillion')
    ne[5] = 117
    p = [
        # north side: north-west block and its link, workshops, dressing rooms
        P(s.box(-61.9, -50.4, -28.3, -10.4), 0, 11.3),
        P(s.box(-50.4, -40.5, -16.8, -10.2), 0, 11.3),
        B(221, 440, 155, 245, 0, 11.2),
        B(306, 425, 52, 155, 0, 11.3),
        B(384, 425, 155, 211, 0, 11.3),
        B(425, 530, 101, 133, 0, 14.7),
        B(425, 576, 133, 211, 0, 12.0),
        B(530, 757, 85, 133, 0, 11.2),
        B(576, 750, 119, 157, 0, 14.4),
        ne,
        B(737, 787, 157, 250, 0, 7.6),
        # the main theatre
        B(586, 737, 133, 211, 0, 26.0),                     # fly tower
        B(589, 737, 211, 335, 0, 15.1),                     # auditorium
        B(613, 737, 335, 370, 0, 11.7),
        B(737, 750, 157, 370, 0, 7.8),
        # the studio side
        B(440, 589, 211, 245, 0, 15.9),
        B(556, 589, 245, 370, 0, 15.9),
        B(450, 556, 245, 370, 0, 13.1),
        B(314, 450, 245, 370, 0, 11.2),
        B(221, 314, 245, 370, 0, 11.2),
        B(222, 314, 264, 350, 11.2, 14.1),
        # the long gallery in front, with the stair tower at its west end
        B(239, 750, 370, 406, 0, 11.0),
        B(239, 269, 406, 430, 0, 11.2),
        stair,
        # terrace and the low front wing
        B(269, 346, 406, 432, 0, 7.5),
        B(346, 528, 406, 457, 0, 7.5),
        B(346, 416, 457, 545, 0, 4.1),
        B(416, 516, 457, 531, 0, 6.2),
        # the new front hall: glass and brick under one flat roof that reaches out over tall posts
        B(533, 712, 406, 475, 0, 9.9),
        B(527, 717, 425, 508, 9.9, 10.7),
        B(528, 665, 406, 425, 9.9, 12.8),
    ]
    for m in (2.6, 7.2, 11.8, 16.4, 21.0, 25.6):
        a, o = X(717) - m, Y(499)
        p.append(P(s.box(a - 0.2, a + 0.2, o - 0.2, o + 0.2), 0, 9.9))
    o = [(-61.9, -28.3), (-50.4, -28.3), (-50.4, -16.8), (X(221), -16.8)] + [(X(x), Y(y)) for x, y in (
        (221, 155), (306, 155), (306, 52), (425, 52), (425, 101), (530, 101), (530, 85), (787, 85), (787, 250), (750, 250), (750, 406), (717, 406),
        (717, 508), (527, 508), (527, 457), (516, 457), (516, 531), (416, 531), (416, 545), (346, 545), (346, 432), (269, 432), (269, 460), (239, 460),
        (239, 370), (221, 370))] + [(X(221), -10.2), (-61.9, -10.4)]
    return {'o': [s.ring(o)], 'p': p, 'v': 345,
            'g': ['......####.',
                  '......####.',
                  '......####.',
                  '...#######.',
                  '###########',
                  '.#.#.#.#.##',
                  '.#.#.#.#.##',
                  '.#.#.#.#.##',
                  '.#.#.#.#.##',
                  '###########']}
