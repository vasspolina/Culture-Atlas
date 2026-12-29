"""Ferens Art Gallery, Queen Victoria Square, Hull: the stone gallery opened in 1927, with the top-lit galleries and
glazed octagon behind its front, and the later extension along the water with two octagonal copper-roofed pavilions.
The whole building is the gallery's (with its own cafe and shop).

Measured: all heights, from the Environment Agency's open 1 m lidar (first return), counted from the pavement at the
entrance (4.2 m above sea), and the plan of the roofs, from the same survey moved 2.7 m north onto the OpenStreetMap
outline (way 133901130) and checked on the aerial. The mapped front line is that of the steps; the wall stands 2 m behind.
Two slated ranges flank the galleries. OpenStreetMap gives the western one to the Punch Hotel next door; from above it
is the twin of the eastern one and opens into the same extension, so it is drawn here.
Seen in photographs: the north front, and the whole roof from above on two sides. Estimated: the height of the opening
(8 m), the depth of the recess behind the columns, the plinth. The chimney, the balustrade openings and the cornice are left out.
`along` runs at 93.5 degrees (east along the front), `out` at 183.5 degrees (south, away from the square).
"""
import math


def draw(h):
    s = h.site(93.5, 53.74322, -0.339378)
    P = h.part
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': P(s.box(a0, a1, o0, o1), b, t, r, k)

    def fall(q, bearing):     # the way the roof falls, square to its ridge
        q[5] = bearing
        return q

    def octagon(a, o, ra, ro):
        t = [math.radians(22.5 + 45 * i) for i in range(8)]
        c = math.cos(math.radians(22.5))
        return [(a + ra / c * math.cos(x), o + ro / c * math.sin(x)) for x in t]
    p = [
        # the front block: two solid ends, the opening with two columns between them, the parapet across
        B(-2.6, 2.7, -26.2, -12.5, 0, 11.0),
        B(10.6, 15.9, -26.2, -12.5, 0, 11.0),
        B(2.7, 10.6, -23.6, -12.5, 0, 11.0),
        B(2.7, 10.6, -26.2, -23.6, 8.0, 11.0),
        P(s.circle(4.8, -25.6, 0.45, 12), 0.6, 8.0),
        P(s.circle(8.5, -25.6, 0.45, 12), 0.6, 8.0),
        B(2.7, 10.6, -26.2, -23.6, 0, 0.6),
        B(2.7, 10.6, -27.4, -26.2, 0, 0.3),
        B(-2.6, 2.0, -27.6, -26.2, 0, 0.9),
        B(11.3, 15.9, -27.6, -26.2, 0, 0.9),
        B(-1.2, 14.5, -23.4, -15, 11.0, 12.1, 1.1, 'hipped'),
        # the lower blank wings of the front
        B(-12.8, -2.6, -24.8, -14.4, 0, 8.2),
        B(15.9, 25.6, -24.8, -14.4, 0, 8.2),
        # the body behind, and the octagon with its glazed roof
        B(-3.5, 15.4, -12.5, 8, 0, 7.4),
        P(s.ring(octagon(6.2, -8, 7.3, 5.6)), 7.4, 13.3, 3.3, 'pyramidal'),
        fall(B(-3.5, 15.4, 0.4, 6.6, 7.4, 9.6, 1.4, 'gabled'), 183.5),
        # the copper-roofed passage of the extension, the pavilions and the brick range between them
        fall(B(-20.4, 36.4, 8, 14, 0, 7.8, 1.2, 'skillion'), 183.5),
        P(s.ring(octagon(-12.6, 16.2, 7.6, 7.8)), 0, 8.5, 2.5, 'pyramidal'),
        P(s.ring(octagon(24.6, 16.4, 7.6, 7.9)), 0, 8.7, 2.7, 'pyramidal'),
        fall(B(31, 36.4, 14, 18.6, 0, 6.6, 1.8, 'skillion'), 183.5),
        B(-6, 18, 14, 20, 0, 5.9),
        B(-0.4, 13, 20, 25.7, 0, 5.7),
        # the slated ranges on both sides
        fall(B(-24.3, -12.2, -10, 8, 0, 8.7, 2.5, 'gabled'), 93.5),
        fall(B(25.6, 36.4, -10.3, 8, 0, 8.8, 2.5, 'gabled'), 93.5),
    ]
    # the side galleries: a ridge from front to back, hipped at the front end
    for a0, a1 in ((-12.2, -3.5), (15.4, 24.6)):
        p.append(fall(B(a0, a1, -9.8, 8, 0, 9.6, 1.6, 'gabled'), 93.5))
        p.append(B(a0, a1, -14.4, 0, 0, 9.6, 1.6, 'hipped'))
    outer = [(-24.3, -10), (-12.8, -10), (-12.8, -24.8), (-2.6, -24.8), (-2.6, -27.6), (15.9, -27.6), (15.9, -24.8), (25.6, -24.8),
             (25.6, -10.3), (36.4, -10.3), (36.4, 18.6), (32.2, 19.6), (27.9, 24.3), (21.3, 24.3), (17.4, 20), (13, 20), (13, 25.7),
             (-0.4, 25.7), (-0.4, 20), (-5.5, 20), (-9.5, 24), (-15.7, 24), (-20.2, 19.4), (-20.4, 8), (-24.3, 8)]
    return {'o': [s.ring(outer)], 'p': p, 'v': 183,
            'g': ['...........',
                  '....###....',
                  '..#######..',
                  '..#######..',
                  '..##.#.##..',
                  '####.#.####',
                  '####.#.####',
                  '####.#.####',
                  '####.#.####',
                  '..#######..']}
