"""Scarborough Art Gallery, The Crescent, Scarborough: an Italianate stone villa of 1845 by Richard Hey Sharp, built as
Crescent Villa (Wikipedia), with a lower wing along the road that carries a small open tower.

Measured: eaves, roofs, the wing and the top of the tower, from the Environment Agency's open 1 m lidar (first return),
counted from the road in front (36.7 m above sea); it lies within 0.5 m of the OpenStreetMap outline (way 433985341). That
outline also takes in the garden terrace on the south-east side, which is left out: it is level with the road, and its
wall drops about 3 m to the garden below.
Seen in photographs: the road front from both ends, the wing with its tower, and the garden front from below.
Estimated: the walls set in under the eaves, the bay on the garden side, the parts of the tower below its roof. Chimneys, the
balustrade openings and the balcony are left out.
`along` runs at 132.6 degrees (away from the road, towards the garden), `out` at 222.6 degrees (south-west along the road).
"""


def draw(h):
    s = h.site(132.6, 54.2788, -0.40153)
    P = h.part
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': P(s.box(a0, a1, o0, o1), b, t, r, k)
    p = [
        # the villa: a taller middle, standing forward on both fronts, between two lower sides
        B(-9.2, 7.8, -10.4, -5.2, 0, 8.6),
        B(-9.2, 7.8, 1.4, 6.8, 0, 8.6),
        B(-9.8, 8.4, -5.2, 1.4, 0, 9.8),
        # their low hipped roofs, reaching out over the walls
        B(-9.8, 8.4, -11, -5.2, 8.6, 9.8, 0.8, 'hipped'),
        B(-9.8, 8.4, 1.4, 7.4, 8.6, 9.8, 0.8, 'hipped'),
        B(-10.4, 9, -5.8, 2, 9.8, 11.4, 1.1, 'hipped'),
        # the bay on the garden side
        P(s.ring([(8.4, -4.2), (9.8, -3.1), (9.8, -0.7), (8.4, 0.4)]), 0, 4.6),
        # the wing along the road, drawn to the top of its parapet
        P(s.ring([(-11.2, 6.8), (-4.9, 6.8), (-5.3, 16.4), (-12.1, 15.8)]), 0, 5.0),
        # the tower: a square base, four corner piers and a wide flat roof
        B(-12.5, -10.5, 11.4, 13.4, 0, 6.3),
        B(-12.8, -10.2, 11.1, 13.7, 8.2, 8.8),
    ]
    for a in (-12.4, -11.2):
        for o in (11.5, 12.7):
            p.append(B(a, a + 0.6, o, o + 0.6, 6.3, 8.2))
    outer = [(-9.2, -10.4), (7.8, -10.4), (7.8, -5.2), (8.4, -5.2), (8.4, -4.2), (9.8, -3.1), (9.8, -0.7), (8.4, 0.4), (8.4, 1.4), (7.8, 1.4), (7.8, 6.8),
             (-4.9, 6.8), (-5.3, 16.4), (-12.1, 15.8), (-11.9, 13.4), (-12.5, 13.4), (-12.5, 11.4), (-11.6, 11.4), (-11.2, 6.8), (-9.2, 6.8),
             (-9.2, 1.4), (-9.8, 1.4), (-9.8, -5.2), (-9.2, -5.2)]
    return {'o': [s.ring(outer)], 'p': p, 'v': 110,
            'g': ['..####.....',
                  '########...',
                  '########.##',
                  '#.#..#.#.##',
                  '#.#..#.####',
                  '###########',
                  '########.##',
                  '#.#..#.#.##',
                  '###..######']}
