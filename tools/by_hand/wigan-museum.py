"""Wigan Museum (until lately the Museum of Wigan Life), Library Street, Wigan: the town's first public library, by
Alfred Waterhouse, opened 1878. The museum and its own local studies library fill the building.

Measured: every ridge, eaves and parapet height, from the Environment Agency's open 1 m lidar (first return), counted
from the pavement at the corner (36.8 m above sea; Library Street rises about 0.5 m along the front) and shifted 2.5 m
west onto the OpenStreetMap outline (way 1552375476). The survey and the photographs show a second wing projecting to
Library Street at the Rodney Street corner, which that outline misses.
Seen in photographs: the Rodney Street front with its two gables, the Library Street side, the north-west end and an
oblique view from above. Estimated: eaves of the small gables and dormers, the lean-to porch. The tall chimney is left out.
`along` runs at 313 degrees (north-west along Library Street, away from Rodney Street), `out` at 43 degrees (towards
Library Street).
"""


def draw(h):
    s = h.site(313, 53.54415, -2.62974)
    P = h.part
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': P(s.box(a0, a1, o0, o1), b, t, r, k)

    def ridge(a0, a1, o0, o1, eave, top, way, base=0):
        q = B(a0, a1, o0, o1, base, top, round(top - eave, 2), 'gabled')
        q[5] = 43 if way == 'a' else 313     # the way the roof falls, square to its ridge
        return q
    p = [
        # the Rodney Street wing and the two gables in its roof
        ridge(-20.3, -13.7, -8.8, 5.6, 11.2, 16.3, 'o'),
        ridge(-20.3, -17, -5.9, -3.1, 12.6, 15.2, 'a', 11.2),
        ridge(-20.3, -17, 0.4, 3.2, 12.6, 15.2, 'a', 11.2),
        # the long middle range, ending in a gable to the north-west, with a lower strip behind
        ridge(-13.7, 11.7, -7.2, 3.6, 11.3, 16.3, 'a'),
        B(-13.7, 11.7, -8.6, -7.2, 0, 11.9),
        # the cross wing to Library Street
        ridge(4.7, 11.7, -2.4, 6.9, 11.3, 16.1, 'o'),
        # the one-storey block at the end, with a hipped roof
        B(11.7, 19.4, -7.6, 4.2, 0, 6.6),
        B(12, 18.4, -6.6, 3.6, 6.6, 8.4, 1.8, 'hipped'),
    ]
    # the lean-to porch in the corner
    q = B(11.7, 13.5, 4.2, 6.9, 0, 4.6, 1.4, 'skillion')
    q[5] = 313
    p.append(q)
    # four dormers with pointed roofs
    for a in (-11.4, -6.9, -2.2, 2.2):
        p.append(B(a - 0.9, a + 0.9, -0.4, 2.2, 11.3, 15.3, 1.6, 'pyramidal'))
    outer = [(-20.3, -8.8), (-13.7, -8.8), (-13.7, -8.6), (11.7, -8.6), (11.7, -7.6), (19.4, -7.6), (19.4, 4.2), (13.5, 4.2),
             (13.5, 6.9), (4.7, 6.9), (4.7, 3.6), (-13.7, 3.6), (-13.7, 5.6), (-20.3, 5.6)]
    return {'o': [s.ring(outer)], 'p': p, 'v': 268,
            'g': ['...........',
                  '..#.....#..',
                  '.###...###.',
                  '.#########.',
                  '###########',
                  '#.#.#.##.##',
                  '###########',
                  '##.##.##.##',
                  '##.########']}
