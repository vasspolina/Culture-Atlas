"""Azerbaijan National Carpet Museum, Seaside Boulevard, Baku (Franz Janz, opened 2014): a carpet being unrolled.

Position and plan: OpenStreetMap way 253082269, checked against the satellite view (Esri World Imagery), which shows the
roll 120 m long and about 21 m across, a patterned roof strip on the north-west (the unrolled carpet over the entrance)
and a second one on the ground at the north-east. Photographs seen (Wikimedia Commons): "Carpet Museum Looks Like A
Carpet (221090067).jpeg" and "Sabayil ... panoramio (27).jpg" from the north-west, "... panoramio (107).jpg" from the
north looking to the sea, "... panoramio (145).jpg" from the north-east.

Measured on the map: the length and width of the roll and both strips. No published height was found. Estimated from
people and doors in the photographs: the roll 21 m thick, from 4 to 25 m; the entrance strip rising from 5.5 m at the
avenue end to 10.5 m at its tip; the glass hall below the roll; the ramp at the north-east, up to 3.5 m.

`along` runs east-south-east (bearing 99.5) down the roll from its avenue end to its sea end; `out` runs
south-south-west, so the entrance side is at negative out.
"""
import math


def draw(h):
    s = h.site(99.5, 40.3597783, 49.8348287)    # the roll's south-west corner
    part = h.part
    p = []
    # The roll: a cylinder lying on its side, in slices; its foot lies on the glass hall.
    r, mid, axis, n = 10.5, -9.7, 14.5, 14
    for i in range(n):
        z0, z1 = -r + 2 * r * i / n, -r + 2 * r * (i + 1) / n
        z = (z0 + z1) / 2
        w = math.sqrt(r * r - z * z)
        p.append(part(s.box(-1, 120, mid - w, mid + w), round(axis + z0, 2), round(axis + z1, 2)))
    # The glass hall under it, on a basement storey.
    p.append(part(s.box(1.5, 117, -20, -3), 0, 8.0))
    # The entrance wing: a low block, its glass, and the unrolled strip above, rising away from the avenue.
    p.append(part(s.box(0, 33, -37.5, -20), 0, 4.2))
    for i in range(6):
        a0, top = -1.5 + 6.2 * i, 5.5 + 1.0 * i
        if top - 1.2 > 4.4:
            p.append(part(s.box(a0, a0 + 6.2, -35, -20), 4.2, top - 1.2))
        p.append(part(s.box(a0, a0 + 6.2, -40.4, -19), top - 1.2, top))
    # The terrace with the pools and the glazed restaurant along the roll.
    p.append(part(s.box(35.7, 101, -30, -20), 0, 3.0))
    p.append(part(s.box(76, 112, -24, -18), 3.0, 7.0))
    # The second strip, coming down to the lawn at the sea end.
    for i in range(4):
        p.append(part(s.box(101, 120.2, -47.8 + 7 * i, -47.8 + 7 * (i + 1)), 0, 1.4 + 0.7 * i))
    mark = ['.....#####.',
            '...##.....#',
            '.##..####.#',
            '##..#....##',
            '#..#.#.#.##',
            '#..#..#..##',
            '#..#.#.#.##',
            '##..#....#.',
            '.###.####..',
            '###########']
    o = [s.ring([(-2.6, -40.4), (35.7, -40.4), (35.7, -30), (100.9, -30), (100.9, -47.8), (120.2, -47.8), (120.4, 0.8), (-1, 0.8)])]
    # Seen from the avenue side of the entrance lawn, looking south-east at the open end of the roll.
    return {'o': o, 'p': p, 'v': 142, 'g': mark}
