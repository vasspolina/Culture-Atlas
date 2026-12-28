"""DuSable Black History Museum and Education Center, 740 East 56th Place, Washington Park, Chicago.

The former South Park administration building by Burnham and Company (Encyclopedia of Chicago), a long low stone house whose
gabled hall comes forward over a deep arched porch, with the Harold Washington Wing of 1993 behind it on the south-east.

Measured, from the USGS laser scan of 2017 (USGS_LPC_IL_4County_Cook_2017_LAS_2019), in metres above the paved court in front of
the north steps (the ground behind the house lies 1.1 lower): hall ridge 11 and eaves 8.3, its rear part 8.3 and 6.1, wings 9.8,
end pavilions 8.1, outer wings 8.4, all their eaves near 6; the 1993 block 9.9 on the east and 7.3 to 8.5 in the middle, its
eight-sided skylight 11.2; the landing 1.5 and the lower one 0.6. Estimated from photographs: the arch (3.8 m wide, crown 7.5)
and the depth of the porch. OpenStreetMap's outline (way 33769411) stops 5 m short on the west: the aerial shows that end
as long as the east one, and it is drawn so; the rest follows the map (the scan lies 1.5 m further east).
Left out: ventilators, roof machines and solar panels, carving, lamps, ramps. The Roundhouse to the south is another building.
Seen: the north front and one wall of the 1993 wing in photographs; the rest from the air and in the scan.

`along` runs east (bearing 90) from 1.5 m west of the hall's middle, `out` runs south.
"""


def draw(h):
    s = h.site(90, 41.792097, -87.607318)
    part, box, ring = h.part, s.box, s.ring
    C = 1.5                          # the middle of the front
    F, D = -6.3, 1.8                 # hall front, depth of the porch
    p = [
        # The hall: walls, the arch cut into the front, and the roof reaching out over it.
        part(box(C - 5.6, C + 5.6, F + D, 11.3), 0, 8.3),
        part(box(C - 5.6, C - 1.9, F, F + D), 0, 8.3),
        part(box(C + 1.9, C + 5.6, F, F + D), 0, 8.3),
        part(box(C - 1.9, C + 1.9, F, F + D), 7.5, 8.3),
        part(box(C - 1.9, C + 1.9, F, F + D), 0, 1.5),
        part(box(C - 6.7, C + 6.7, -7.1, 11.6), 8.3, 11, 2.7, 'gabled'),
        part(box(C - 5.9, C + 6.3, 11.3, 27), 0, 8.3, 2.2, 'gabled'),
    ]
    for lo, w in ((5.6, .25), (6.2, .6), (6.8, 1.15)):      # the shoulders of the arch
        hi = {5.6: 6.2, 6.2: 6.8, 6.8: 7.5}[lo]
        p.append(part(box(C - 1.9, C - 1.9 + w, F, F + D), lo, hi))
        p.append(part(box(C + 1.9 - w, C + 1.9, F, F + D), lo, hi))
    for e in (-1, 1):
        def b(a0, a1, o0, o1):
            x, y = C + e * a0, C + e * a1
            return box(min(x, y), max(x, y), o0, o1)
        p += [
            part(b(5.6, 23.3, -5, 8.6), 0, 9.8, 3.7, 'hipped'),       # wing
            part(b(16.9, 24, -7, 14), 0, 8.1, 2, 'hipped'),           # end pavilion
            part(b(20, 38.6, -3.9, 6.9), 0, 8.4, 2.7, 'hipped'),      # outer wing
        ]
    p += [
        # Between the old house and the new wing.
        part(box(-8, -4, 17.8, 25.6), 0, 6.6),
        part(box(7.6, 11.2, 18.8, 25.6), 0, 5.3),
        part(box(3, 7.6, 20.6, 26.4), 0, 9.1),
        # The Harold Washington Wing.
        part(box(19.9, 39.9, 18, 52.6), 0, 9.9),
        part(box(20, 39.9, 52.6, 57.3), 0, 8.2),
        part(box(7.6, 19.9, 27, 50), 0, 7.3),
        part(box(7.6, 19.9, 50, 53.9), 0, 8.5),
        part(ring([(-3.6, 27), (7.6, 27), (7.6, 55.4), (-.5, 55.9), (-2.2, 55.2), (-3.9, 53.6), (-4.5, 51.8), (-4.5, 43), (-3.6, 43)]),
             0, 8.2),
    ]
    p.append(part(s.circle(1.5, 48.4, 4.4, 8), 8.2, 11.2, 1.9, 'pyramidal'))
    # The steps to the front court, in two flights.
    for a, o0, o1, z in ((7.6, -15.6, -15.2, .3), (7.6, -15.2, -11.4, .6), (6.2, -11.4, -10.9, .9), (6.2, -10.9, -10.4, 1.2), (6.2, -10.4, F, 1.5)):
        p.append(part(box(C - a, C + a, o0, o1), 0, z))
    west, east = C - 38.6, C + 38.6
    outline = ring([(west, -3.9), (C - 24, -3.9), (C - 24, -7), (C - 16.9, -7), (C - 16.9, -5), (C - 6.7, -5), (C - 6.7, -7.1),
                    (C + 6.7, -7.1), (C + 6.7, -5), (C + 16.9, -5), (C + 16.9, -7), (C + 24, -7), (C + 24, -3.9), (east, -3.9),
                    (east, 6.9), (C + 24, 6.9), (C + 24, 14), (C + 16.9, 14), (C + 16.9, 8.6), (7.8, 8.6), (7.8, 18.8), (11.2, 18.8),
                    (11.2, 25.6), (7.8, 25.6), (7.8, 27), (19.9, 27), (19.9, 18), (39.9, 18), (39.9, 57.3), (20, 57.3), (20, 53.9),
                    (7.6, 53.9), (7.6, 55.4), (-.5, 55.9), (-2.2, 55.2), (-3.9, 53.6), (-4.5, 51.8), (-4.5, 43), (-3.6, 43),
                    (-3.6, 25.6), (-8, 25.6), (-8, 17.8), (-4.4, 17.8), (-4.4, 8.6), (C - 16.9, 8.6), (C - 16.9, 14), (C - 24, 14),
                    (C - 24, 6.9), (west, 6.9)])
    # The gabled front with its arch, low wings either side.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '.#########.',
            '..###.###..',
            '###.....###',
            '###.....###',
            '###.....###',
            '###.....###',
            '..#######..',
            '.#########.']
    return {'o': [outline], 'p': p, 'v': 155, 'g': mark}
