"""Sculpture at Schoenthal, Langenbruck: the former monastery of Schoenthal, whose Romanesque church holds the exhibitions of the sculpture park round
it. The church is one steep-roofed block, its bare stone gable to the west; a lower wing runs south from its corner, with a cross gable to the
road; a small tiled house leans on its south side.

Measured: plan and every roof height, from swisstopo's lidar surface (2023) less its terrain model, above the ground at the church door (734.8 m above
sea): church ridge 13.9 m, eaves 7.1 and 7.3; west wing ridge 9.4, eaves 5.4 and 4.9; its cross gable 8; small house 5.9; bell turret 15.8.
OpenStreetMap's outline agrees to about half a metre. Photographs of the west front, the air view and the south side show the same roofs.
Estimated: how far the walls stand inside the eaves, the turret's width, the lean-to by the road. The ground falls about a metre to the south.
Left out: chimneys, the pergola, the sculptures, and the farm buildings south and west (nos. 159, 162 and 163).

`along` runs east with the church (bearing 90.3), `out` south, towards the yard.
"""
import math

B = 90.3


def draw(h):
    s = h.site(B, 47.35957, 7.77337)
    p = []

    def box(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]

    def wall(ring, top, base=0):
        p.append(h.part(s.ring(ring), base, top))

    def plane(ring, low, high, a, o):
        """A roof slope from `low` up to `high`, falling towards (a, o)."""
        q = h.part(s.ring(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)

    # the church
    wall(box(-7.6, 15.6, -16.2, -1.6), 7.1)
    plane(box(-7.8, 15.9, -16.7, -9.4), 7.1, 13.9, 0, -1)
    plane(box(-7.8, 15.9, -9.4, -3), 8.6, 13.9, 0, 1)
    wall(box(-7.6, 15.6, -9.4, -3), 8.6, 7.1)
    plane(box(-7.8, 15.9, -3, -.9), 7.3, 8.6, 0, 1)
    # its long dormer and bell turret
    plane(box(9, 14.4, -6.6, -2.7), 10.6, 12, 0, 1)
    wall(box(9, 14.4, -5.2, -2.7), 10.6, 8.4)
    wall(box(-7, -5.8, -10, -8.8), 14.9, 13)
    p.append(h.part(s.ring(box(-7.2, -5.6, -10.2, -8.6)), 14.9, 15.8, .9, 'pyramidal'))
    # the west wing
    wall([(-15.7, -4.1), (-7.6, -4.1), (-5.3, -1.6), (-5.7, 18.4), (-16.2, 18.4)], 4.9)
    wall([(-15.7, -4.1), (-11.3, -4.1), (-11.6, 18.4), (-16.2, 18.4)], 5.3, 4.9)
    plane([(-16, -4.3), (-11.3, -4.3), (-11.6, 18.7), (-16.6, 18.7)], 5.3, 9.4, -1, 0)
    plane([(-11.3, -4.3), (-7.6, -4.3), (-4.6, -.9), (-5.2, 18.7), (-11.6, 18.7)], 4.7, 9.4, 1, 0)
    # its cross gable and the lean-to
    wall(box(-18.7, -13, 4.1, 10.3), 5.3)
    plane(box(-19, -13, 3.7, 7.3), 5.2, 8, 0, -1)
    plane(box(-19, -13, 7.3, 10.7), 5.2, 8, 0, 1)
    plane(box(-19.9, -16.2, 10.7, 13.7), 2, 3, -1, 0)
    wall(box(-19.6, -16.2, 10.7, 13.5), 2)
    # the small house on the south side
    wall(box(-1.7, 6.6, -1.6, 4), 2.6)
    q = h.part(s.ring(box(-2.2, 7.1, -5, 4.6)), 2.6, 5.9, 3.3, 'half-hipped')
    q[5] = B
    p.append(q)
    o = [(-7.6, -16.2), (15.6, -16.2), (15.6, -1.6), (6.6, -1.6), (6.6, 4), (-1.7, 4), (-1.7, -1.6), (-5.3, -1.6), (-5.7, 18.4), (-16.2, 18.4), (-16.1, 13.5),
         (-19.6, 13.5), (-19.6, 10.7), (-18.7, 10.3), (-18.7, 4.1), (-15.9, 4.1), (-15.7, -4.1), (-7.6, -4.1)]
    return {'o': [s.ring(o)], 'p': p, 'v': 125,
            'g': ['.....#.....',
                  '.....#.....',
                  '....###....',
                  '...#####...',
                  '..#######..',
                  '.####.####.',
                  '.###...###.',
                  '.####.####.',
                  '.#########.',
                  '.##.#.#.##.',
                  '.####.####.']}
