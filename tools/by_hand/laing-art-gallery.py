"""Laing Art Gallery, Newcastle upon Tyne: the stone gallery of 1903-4 by Cackett and Burns Dick, with its domed tower on the corner of
Higham Place, and the later south extension with the round glass entrance. The whole building is the gallery's.

Measured: every height and the plan, from the Environment Agency's open 1 m lidar (first return), counted from the paving
at the south entrance (42.05 m above sea). OpenStreetMap's outline (way 145633689) is not followed: it stops about 3 m short
of the Higham Place front, cuts the tower and squares off the entrance; the survey fits its western and northern sides and the
houses across the street to within about 2 m and is used where it stands, moved half a metre.
Seen in photographs: the south and west sides, the tower and the Higham Place front.
Estimated: where the square tower ends and the lantern begins (22 m, from the survey's edges and one photograph), and
the lantern's solid form (it is an open ring of columns).
The brick range that touches the back of the gallery on the north is inside OpenStreetMap's outline, but no source says that it is
the gallery's, so it is left out. Plant, columns and the carved frieze are left out.
`along` runs at 85.6 degrees (east), `out` at 175.6 degrees (south, towards the entrance).
"""
import math


def draw(h):
    s = h.site(85.6, 54.975014, -1.609476)
    P = h.part
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': P(s.box(a0, a1, o0, o1), b, t, r, k)

    def ridge(a0, a1, o0, o1, eave, top, way):
        q = B(a0, a1, o0, o1, 0, top, round(top - eave, 2), 'gabled')
        q[5] = 85.6 if way == 'a' else 175.6     # the way the roof falls, square to its ridge
        return q

    def octagon(a, o, r):
        c = r / math.cos(math.radians(22.5))
        return s.ring([(a + c * math.cos(math.radians(22.5 + 45 * i)), o + c * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)])
    p = [
        # the four gallery ranges round the flat middle roof
        ridge(-6.6, 3, -5.4, 19, 14.2, 16.9, 'a'),
        ridge(13.6, 23.4, 0, 24.4, 15.2, 17.8, 'a'),
        ridge(-2, 23.4, -7.6, 0.8, 14.5, 17, 'o'),
        ridge(-6.6, 14, 17.2, 25.6, 14.5, 17, 'o'),
        B(2.6, 14, 0, 18, 0, 15),
        # the two end bays of the Higham Place front, and the plainer wing to the north
        B(21.8, 25, 16.4, 24.4, 0, 17.5),
        B(21.8, 24.6, -8.4, -1.8, 0, 17.1),
        B(12.4, 22.6, -15.8, -7.6, 0, 15),
        # the corner tower, its lantern and dome
        B(14.6, 22.8, 24.4, 31.8, 0, 22),
        P(octagon(18.8, 28.1, 3.6), 22, 28.8),
        P(s.circle(18.8, 28.1, 2.8, 24), 28.8, 32.4, 3.6, 'dome'),
        # the south extension: the stone block, its lower west part, the round stone wall and the glass entrance
        B(1, 12.6, 25.6, 35.4, 0, 14.4),
        B(12.6, 14.6, 25.6, 32, 0, 11.5),
        B(-4.6, 1, 25.6, 32.4, 0, 12),
        P(s.circle(6.2, 33.8, 3.6, 32), 0, 14.4),
        P(s.circle(6.2, 35.3, 4.3, 32), 0, 7.2),
    ]
    outer = [(-6.6, -5.4), (-2, -5.4), (-2, -7.6), (12.4, -7.6), (12.4, -15.8), (22.6, -15.8), (22.6, -8.4), (24.6, -8.4), (24.6, -1.8), (23.4, -1.8),
             (23.4, 16.4), (25, 16.4), (25, 24.4), (22.8, 24.4), (22.8, 31.8), (14.6, 31.8), (14.6, 32), (12.6, 32), (12.6, 35.4), (10.5, 35.4),
             (9.9, 37.4), (8.4, 39), (6.2, 39.6), (4, 39), (2.5, 37.4), (1.9, 35.4), (1, 35.4), (1, 32.4), (-4.6, 32.4), (-4.6, 25.6), (-6.6, 25.6)]
    return {'o': [s.ring(outer)], 'p': p, 'v': 12,
            'g': ['........#..',
                  '.......###.',
                  '.......#.#.',
                  '.......###.',
                  '......#####',
                  '......#####',
                  '.#########.',
                  '#######.##.',
                  '#..###..##.',
                  '#..###..##.',
                  '#..#.#..##.']}
