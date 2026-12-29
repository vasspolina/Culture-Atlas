"""Sheldon Museum of Art, 451 North 12th Street, Lincoln, Nebraska, by Philip Johnson (architect from OpenStreetMap).

One pale stone box on a low plinth. Its glazed hall runs right through the middle: on the long east and west sides it opens
behind three tall round-headed arches, with a broad flight of steps to 12th Street on the east.

Measured, from the USGS laser scan of 2016 (USGS_LPC_NE_Eastern_UA_2016_LAS_2018), in metres above the pavement at the foot
of the east steps (the ground on the other three sides lies 1.1 m higher): every wall line, the roof 12.2, plinth and hall
floor 1.8, the landing of the steps 1.1, and the depth of the two porches (the laser passed through their openings: about
1.8 m on the east, 4 m on the west). Taken from a straight-on photograph: the crown of the arches (10.7), the piers.
OpenStreetMap's outline (way 70870938) lies 1.5 m too far west; the scan was followed.
Left out: the blind arches and ribs of the walls, handrails, the garden walls and the sculpture.
Seen: east and south sides in photographs, the west side only in the scan and from the air.

`along` runs east to 12th Street (bearing 90), `out` runs south.
"""


def draw(h):
    s = h.site(90, 40.817547, -96.704469)
    part, box = h.part, s.box
    n, f = -8.2, 7.5     # the two ends of the three arches
    w = (f - n) / 3
    p = [
        part(box(-15.1, 18.5, -24.6, 23.8), 0, 1.8),       # plinth
        part(s.ring([(-14.7, -24.2), (18.1, -24.2), (18.1, n), (16.3, n), (16.3, f), (18.1, f), (18.1, 23.4), (-14.7, 23.4),
                     (-14.7, f), (-10.7, f), (-10.7, n), (-14.7, n)]), 1.8, 10.7),
        part(box(-14.7, 18.1, -24.2, 23.4), 10.7, 12.2),   # the wall over the arches, and the roof
    ]
    for a0, a1 in ((16.3, 18.1), (-14.7, -10.7)):
        for i in range(4):
            o = n + i * w
            lo, hi = (o - .45 if i else o), (o + .45 if i < 3 else o)
            if 0 < i < 3:
                p.append(part(box(a0, a1, lo, hi), 1.8, 10.7))
            # The shoulders of the arches, in two steps.
            for z, d in ((8.9, .4), (9.8, 1.1)):
                if i < 3:
                    p.append(part(box(a0, a1, hi, hi + d), z, 10.7 if d > 1 else 9.8))
                if i:
                    p.append(part(box(a0, a1, lo - d, lo), z, 10.7 if d > 1 else 9.8))
    # The steps to 12th Street, and the low ones on the west.
    for a, z in ((25.4, .4), (24.2, .75), (23, 1.1), (20, 1.45)):
        p.append(part(box(18.5, a, -8.7, 8), 0, z))
    p.append(part(box(-18.3, -15.1, -8.7, 8), 0, 1.45))
    outline = s.ring([(-15.1, -24.6), (18.5, -24.6), (18.5, -8.7), (25.4, -8.7), (25.4, 8), (18.5, 8), (18.5, 23.8), (-15.1, 23.8),
                      (-15.1, 8), (-18.3, 8), (-18.3, -8.7), (-15.1, -8.7)])
    # The east front: three arches in a plain wall, steps below.
    mark = ['###########',
            '###########',
            '###.#.#.###',
            '##..#.#..##',
            '##..#.#..##',
            '##..#.#..##',
            '##..#.#..##',
            '###########',
            '..#######..',
            '.#########.']
    return {'o': [outline], 'p': p, 'v': 300, 'g': mark}
