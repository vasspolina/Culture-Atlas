"""Museo Villa dei Cedri, Bellinzona: a three-storey villa under a hipped tile roof, with a belvedere tower at its north end and a lower
front of three parts beneath it (a corner loggia, a gabled middle, a wing with a roof terrace), a columned carriage porch on the west side and a
glazed room with a terrace on the south.

Measured: plan and every roof height, from swisstopo's lidar surface (2020) less its terrain model, above the drive (235.0 m above sea):
main eaves 13.1 m, ridge 16.6; tower eaves 18.9, top 20.3; front eaves 11 to 12, gable 13.3; roof terrace 11.6; porch and south terrace 4.1.
OpenStreetMap's outline is up to two metres off and leaves out the porch and the south room; it is not used. Photographs from the air (north-east and
east), of the north front, the porch and the south side show the same forms.
Estimated from photographs: how far the walls stand inside the eaves (the tower's most, 1 m), parapet heights, the porch's columns.
Left out: chimneys, balconies, the pergola on the roof terrace, the arches of the loggia (drawn as solid wall), the neighbouring house.

`along` runs north-north-east (bearing 17.3), towards the entrance front, `out` east-south-east, towards the vineyard.
"""
import math

B = 17.3


def draw(h):
    s = h.site(B, 46.184605, 9.020465)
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

    def hip(b, r0, r1, low, high):
        """Four slopes from the eaves box `b` to the ridge r0-r1; the ridge may run either way."""
        b = box(*b)
        if r0[1] == r1[1]:
            t = [r0, r1, r1, r0]
        else:
            t = [r0, r0, r1, r1]
        for i, d in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))):
            j = (i + 1) % 4
            plane([b[i], b[j], t[j]] + ([t[i]] if t[i] != t[j] else []), low, high, *d)

    # main house
    wall(box(-11.9, 5, -8.9, 5.9), 12.9)
    wall(box(-12.6, 5.6, -9.6, 6.6), 13.1, 12.9)
    hip((-12.6, 5.6, -9.6, 6.6), (-4.7, -1.5), (-2.3, -1.5), 13.1, 16.6)
    # tower
    wall(box(4.7, 8.4, -4.4, 2.4), 18.7)
    wall(box(3.7, 9.4, -5.4, 3.4), 18.9, 18.7)
    hip((3.7, 9.4, -5.4, 3.4), (6.55, -2.5), (6.55, .5), 18.9, 20.3)
    # north front: corner loggia
    wall(box(5, 13, -8.9, -4), 10.8)
    wall(box(5, 13.5, -9.5, -4), 11, 10.8)
    plane([(5, -9.5), (13.5, -9.5), (9.5, -5), (5, -5)], 11, 12, 0, -1)
    plane([(13.5, -9.5), (13.5, -4), (9.5, -4), (9.5, -5)], 11, 12, 1, 0)
    # its gabled middle
    wall(box(5, 13.3, -4, 1.7), 11.9)
    for o, d in ((-4.5, -1), (2.1, 1)):
        plane([(5, o), (13.9, o), (13.9, -1.2), (5, -1.2)][::-d], 11.9, 13.3, 0, d)
    # its east wing: roof terrace and a strip of tiles
    wall(box(5, 9.4, 2.4, 11), 11.6)
    wall(box(5, 5.3, 5.9, 11), 12.5, 11.6)
    wall(box(5, 9.4, 10.7, 11), 12.5, 11.6)
    wall(box(9.2, 13, 1.7, 11), 10.8)
    wall(box(9.2, 13.5, 1.7, 11.5), 11, 10.8)
    plane([(13.5, 1.7), (13.5, 11.5), (9.4, 7.8), (9.4, 1.7)], 11, 12.1, 1, 0)
    plane([(13.5, 11.5), (9.4, 11.5), (9.4, 7.8)], 11, 12.1, 0, 1)
    # the porch
    wall(box(4.6, 13, -13.2, -8.9), 4.1, 3.4)
    wall(box(4.6, 13, -13.2, -12.9), 4.9, 4.1)
    wall(box(12.7, 13, -12.9, -8.9), 4.9, 4.1)
    wall(box(4.6, 4.9, -12.9, -8.9), 4.9, 4.1)
    for a in (5, 7.5, 10.1, 12.6):
        p.append(h.part(s.circle(a, -12.8, .3, 8), 0, 3.4))
    # the south room and its terrace
    wall(box(-15.6, -11.9, -1.2, 5.8), 4.1)
    wall(box(-15.6, -15.3, -1.2, 5.8), 4.9, 4.1)
    wall(box(-15.3, -11.9, -1.2, -.9), 4.9, 4.1)
    wall(box(-15.3, -11.9, 5.5, 5.8), 4.9, 4.1)
    o = [(-11.9, -8.9), (4.6, -8.9), (4.6, -13.2), (13, -13.2), (13, -4), (13.3, -4), (13.3, 1.7), (13, 1.7), (13, 11), (5, 11), (5, 5.9),
         (-11.9, 5.9), (-11.9, 5.8), (-15.6, 5.8), (-15.6, -1.2), (-11.9, -1.2)]
    return {'o': [s.ring(o)], 'p': p, 'v': 160,
            'g': ['...#####...',
                  '...#.#.#...',
                  '...#.#.#...',
                  '...#####...',
                  '....###....',
                  '..#######..',
                  '###########',
                  '#.#.#.##.##',
                  '#.#.#.##.##',
                  '###########',
                  '#.#.#.##.##']}
