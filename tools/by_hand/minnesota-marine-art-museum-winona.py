"""Minnesota Marine Art Museum, 800 Riverview Drive, Winona, on the bank of the Mississippi.

Low brick galleries behind a shingled "mill" of three storeys that stands at an angle to them, with a second shingled gable
south of it and a long porch between the two.

Measured, from the USGS laser scan of 2021 (MN_SEDriftless_2_2021), in metres above the drive before the porch: every wall
line and every height: galleries 7.0, 6.4, 5.9 and 5.1; mill eaves 8.0, ridge 10.7, its six small roof gables 9.05; south
gable eaves 6.6, ridge 9.75; porch roof from 6.1 down to 3.2; the lean-to on the river side 4.0 to 3.2.
Estimated from photographs: how far the porch is open (3 m) and where its posts stand.
OpenStreetMap (way 381123963) has the plan about right, 1 to 2 m off to the north-west; the scan was followed.
Left out: the roof vents, the chimney, the weathervane, the hoist beam of the mill, lamps and signs.
Seen: east, south-east and north-east sides in photographs, the west and north sides only in the scan and from the air.

`along` runs east (bearing 90), `out` runs south; the mill has its own frame, turned 24 degrees.
"""


def draw(h):
    s = h.site(90, 44.0597, -91.65765)
    m = h.site(66, 44.0597, -91.65765)       # the mill
    part, box, ring = h.part, s.box, s.ring

    def slope(r, base, top, roof, down):
        return [[r], base, top, roof, 'skillion', down, 1]

    p = [
        # The brick galleries, west to east.
        part(box(-33.8, -21.5, -26.7, 16.6), 0, 7),
        part(ring([(-21.5, -24), (-13.7, -24), (-13.7, -26.4), (-8.7, -26.4), (-8.7, -29.8), (8.8, -29.8), (8.8, -12.4), (-.8, -12.4),
                   (-.8, -6.4), (-9.6, -6.4), (-9.6, 16.6), (-21.5, 16.6)]), 0, 6.4),
        part(ring([(-9.6, -6.4), (-.8, -6.4), (-.8, 24.2), (-9.8, 24.2), (-9.8, 22), (-19.9, 22), (-19.9, 16.6), (-9.6, 16.6)]), 0, 5.1),
        part(ring([(-.8, -12.4), (11.7, -12.4), (11.7, -18.9), (24.3, -18.9), (24.3, -4), (29.2, 0), (29.2, 14.6), (15.5, 14.6),
                   (15.5, 39.8), (15.5, 24.1), (-.8, 24.1)]), 0, 6),
        part(box(15.6, 28.7, 24.3, 39.8), 0, 6),
        # The south gable.
        [[box(14.1, 29.1, 14.8, 24.4)], 0, 9.75, 3.1, 'gabled', None, 0],
        # The mill.
        [[m.box(12.2, 34.2, 7.2, 14.2)], 0, 10.7, 2.7, 'gabled', None, 0],
        # The porch: wall behind, sloped roof over it.
        slope(box(29.2, 34.3, -1, 16.6), 0, 6.1, 1.9, 90),
        slope(box(34.3, 37.4, -1, 16.6), 2.75, 4.2, 1, 90),
        [[box(34.3, 37.5, 1.5, 4.5)], 2.75, 4.2, .9, 'gabled', None, 0],
        # The lean-to on the river side, and the small one at the south delivery door.
        slope(box(24.3, 27.5, -18.6, -9.7), 2.7, 4, .8, 90),
        slope(ring([(24.3, -9.7), (30.2, -9.7), (30.2, -6.2), (24.3, -3.6)]), 2.7, 4.1, .95, 0),
        slope(box(-9.8, -.8, 24.2, 26.7), 2.7, 4.1, 1.1, 180),
    ]
    # The mill's small roof gables, three on each side.
    for a in (15.5, 23.5, 31.2):
        for q0, q1 in ((7.15, 9.1), (12.3, 14.25)):
            p.append([[m.box(a - 1.3, a + 1.3, q0, q1)], 6, 9.05, 1.05, 'gabled', None, 1])
    for o in (1.7, 4.3, 7.4, 10.4, 13.4, 16.3):
        p.append(part(box(36.6, 36.9, o - .15, o + .15), 0, 3.1))
    outline = ring([(-33.8, -26.7), (-21.5, -26.7), (-21.5, -24), (-13.7, -24), (-13.7, -26.4), (-8.7, -26.4), (-8.7, -29.8), (8.8, -29.8),
                    (8.8, -12.4), (11.7, -12.4), (11.7, -18.9), (24.3, -18.9), (27.5, -18.6), (27.5, -9.7), (30.2, -9.7), (30.2, -6.2),
                    (34.2, -7.6), (37.4, -.9), (37.4, 16.6), (29.1, 16.6), (29.1, 24.4), (28.7, 39.8), (15.6, 39.8), (15.5, 24.4),
                    (-.8, 24.2), (-.8, 26.7), (-9.8, 26.7), (-9.8, 22), (-19.9, 22), (-19.9, 16.6), (-33.8, 16.6)])
    # From the drive: the mill between the porch and the low galleries.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#.#.#...',
            '...#####...',
            '####.#.####',
            '########..#',
            '#.##.#.####',
            '#.#####.#.#']
    return {'o': [outline], 'p': p, 'v': 250, 'g': mark}
