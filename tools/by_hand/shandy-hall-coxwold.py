"""Shandy Hall, Coxwold: Laurence Sterne's house, a low brick and stone house under stone-slate roofs with two gables to the road and
two behind, a brick garden front on the west and a great stone chimney base at the east end; with its old stable block (now the shop) and its stone
granary (now a gallery).

Measured: outlines of the house and stable block from OpenStreetMap (ways 472757284 and 472757253), corrected by a metre or so where a
photograph taken straight down shows the map wrong; every ridge, eaves and wall top from the Environment Agency's open 1 m laser
survey (first return, moved 1 m east and 2 m north). Heights are above the front path (88.3 m above sea level); the yard and the
two buildings behind lie about 1 m lower, so their walls are taller than drawn.
The granary is not on the map: its west end, eaves, ridge and low annexe are measured in the laser survey.
Estimated: the granary's east end (a tree hides it), the foot of the lean-to at the house's north-east corner, and the far end of the
red-roofed back wing, also under a tree.
Left out: brick chimneys, the small porch behind, hedges and garden walls.

`along` runs beside the road towards the east (bearing 110.5), `out` runs south, towards the road, metres from h.site's point.
"""


def draw(h):
    s = h.site(110.5, 54.188646, -1.187448)
    part, box = h.part, s.box
    EAST, SOUTH, WEST, NORTH = 110.5, 200.5, 290.5, 20.5

    def roof(a0, a1, o0, o1, eave, top, shape, falls):
        q = part(box(a0, a1, o0, o1), eave, top, round(top - eave, 2), shape)
        q[5] = falls
        return q

    def range_(a0, a1, o0, o1, eave, top, falls):
        return [part(box(a0, a1, o0, o1), 0, eave), roof(a0, a1, o0, o1, eave, top, 'gabled', falls)]
    p = [
        part(box(-9, 4.6, -1, 2.5), 0, 3.5), roof(-9, 4.6, -1, 2.5, 3.5, 6.3, 'skillion', SOUTH),     # main range along the road
        part(box(-9, 4.6, -7.2, -1), 0, 1.7), roof(-9, 4.6, -7.2, -1, 1.7, 6.3, 'skillion', NORTH),   # its long back slope
    ]
    p += range_(-13, -8.9, -5.3, 2.8, 4.3, 6.3, EAST)                         # west cross wing, gable to the road
    p += range_(-1, 4.5, -1, 2.9, 3.9, 6.2, EAST)                             # east gable to the road
    p += range_(-5.9, -.7, -7.4, -1, 3.9, 6.2, EAST) + range_(-.7, 4.5, -7.4, -1, 3.9, 6.2, EAST)     # two gables behind
    p += [
        part(box(-15.3, -14.9, -5.3, 4.8), 0, 6.3),                           # garden front: a tall wall, the roof falling behind it
        part(box(-14.9, -13, -5.3, 4.8), 0, 4.3), roof(-14.9, -13, -5.3, 4.8, 4.3, 5.4, 'skillion', EAST),
        part(box(4.6, 6.2, -3.6, -.5), 0, 5.6),                               # stone chimney base
        part(box(4.6, 6, -7, -3.6), 0, 2.2), roof(4.6, 6, -7, -3.6, 2.2, 3.6, 'skillion', EAST),
    ]
    p += range_(-15.1, -9, -12.7, -5.3, 1.7, 3.8, EAST)                       # red-roofed back wing
    p += range_(-11.2, -5.3, -29.2, -15.9, 1.5, 3.5, EAST)                    # stable block
    p += range_(5.8, 18, -22.8, -16.6, 3.6, 5.7, SOUTH)                       # granary and its annexe
    p.append(part(box(6.5, 12.6, -26.5, -22.8), 0, 1.5))
    house = s.ring([(-15.3, -5.3), (-15.1, -5.3), (-15.1, -12.7), (-9, -12.7), (-9, -7.2), (-5.9, -7.2), (-5.9, -7.4), (4.5, -7.4), (4.6, -7), (6, -7), (6, -3.6),
                    (6.2, -3.6), (6.2, -.5), (4.6, -.5), (4.5, 2.9), (-1, 2.9), (-1, 2.5), (-8.9, 2.5), (-8.9, 2.8), (-13, 2.8), (-13, 4.8), (-15.3, 4.8)])
    granary = s.ring([(5.8, -22.8), (6.5, -22.8), (6.5, -26.5), (12.6, -26.5), (12.6, -22.8), (18, -22.8), (18, -16.6), (5.8, -16.6)])
    # The road front: the two gables, the long roof between them and the great chimney at the end.
    mark = ['.........#.',
            '.........#.',
            '.#.....#.##',
            '###...#####',
            '###########',
            '###########',
            '#.#.#.#.###',
            '###########',
            '#.#.#.#.###']
    return {'o': [house, box(-11.2, -5.3, -29.2, -15.9), granary], 'p': p, 'v': 335, 'g': mark}
