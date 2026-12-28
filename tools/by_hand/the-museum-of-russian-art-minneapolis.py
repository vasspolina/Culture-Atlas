"""The Museum of Russian Art, 5500 Stevens Avenue, Minneapolis: a church building in the Spanish mission style.

The nave has a stepped and curved gable to Stevens Avenue, an open bell tower and a small porch beside it; an older wing with
a tiled roof runs north behind a raised forecourt, and a plain square tower of red tile stands in the corner between them.

Measured, from the USGS laser scan of 2022 (MN_CentralMissRiver_4_B22), in metres above the street corner (Stevens Avenue
before the front lies .6 m up, the forecourt 1.1): every wall line (within .3 m) and every height: nave eaves 9.7, ridge
12.1; front gable 12.9; bell tower 17.6; red tower 14.1; north wing eaves 8.7, ridge 11; aisles 6.1 to 6.9; porch 6 and 6.4.
From photographs: the steps in the outline of the bell tower and its opening.
OpenStreetMap (way 83576376) leaves out both towers, the porch and the south-west corner.
Left out: buttresses, the carved window frame, posters, railings, the lettered garden wall, chimney and roof machines.
Seen: north, east and north-east sides in photographs, the south and west sides only in the scan and from the air.

`along` runs east to Stevens Avenue (bearing 90), `out` runs south.
"""


def draw(h):
    s = h.site(90, 44.90345, -93.27595)
    part, box, ring = h.part, s.box, s.ring

    def slope(r, base, top, roof, down):
        return [[r], base, top, roof, 'skillion', down, 1]

    p = [
        # The forecourt and its steps.
        part(ring([(-4.2, -11), (-.5, -11), (-.5, -13.2), (17.5, -10.4), (17.5, 3.4), (-4.2, 3.4)]), 0, 1.1),
        part(box(17.5, 18.9, -10.4, -6), 0, .8),
        # The north wing: its roof slopes, hipped to the street, and its south slope.
        slope(ring([(-16.6, -18.4), (-10.8, -12.4), (-10.8, 11), (-16.6, 11)]), 0, 11, 2.3, 270),
        slope(ring([(-4, -16.6), (-10.8, -12.4), (-10.8, 11), (-4, 11)]), 0, 11, 2.5, 90),
        slope(ring([(-16.6, -18.4), (-4, -16.6), (-10.8, -12.4)]), 0, 11, 2.4, 8),
        slope(box(-16.6, -6.7, 11, 15.5), 0, 10.7, 1.8, 180),
        # The low corner behind, with its parapet.
        part(box(-16.6, -6.7, 15.5, 22.9), 0, 6.4),
        part(box(-16.6, -6.7, 15.5, 16.2), 6.4, 9.5),
        part(box(-16.6, -16, 16.2, 22.4), 6.4, 8.8),
        part(box(-16.6, -6.7, 21.7, 22.4), 6.4, 8.8),
        # The cross gable, the nave, its aisles.
        [[box(-6.7, .4, 2.4, 19.4)], 0, 10.6, 1.4, 'gabled', None, 0],
        [[box(-6.7, 17, 5.7, 16.3)], 0, 12.1, 2.4, 'gabled', None, 0],
        slope(box(.4, 17, 4.7, 5.7), 0, 6.9, .5, 0),
        slope(box(9.9, 17.8, 3.4, 4.5), 0, 6.6, .5, 0),
        slope(box(.4, 14, 16.3, 17.6), 0, 7, .6, 180),
        slope(box(14, 17.7, 16.3, 19.3), 0, 7, .9, 180),
    ]
    # The front gable in steps, down to its low shoulders.
    for o0, o1, z in ((4.5, 5.7, 6.9), (5.7, 16.3, 10.3), (7.3, 14.9, 11.1), (8.3, 13.9, 11.9), (9.9, 12.3, 12.9)):
        low = {6.9: 0, 10.3: 0, 11.1: 10.3, 11.9: 11.1, 12.9: 11.9}[z]
        p.append(part(box(17, 18, o0, o1), low, z))
    # The bell tower, open under its round top.
    o0, o1 = 4.8, 7.3
    p += [part(box(10.2, 14.8, o0, o1), 0, 10.8)]
    for a0, a1, b, t in ((10.2, 11.85, 10.8, 12.9), (13.15, 14.8, 10.8, 12.9), (10.6, 11.85, 12.9, 13.6), (13.15, 14.4, 12.9, 13.6),
                         (10.85, 11.85, 13.6, 14.6), (13.15, 14.15, 13.6, 14.6), (10.85, 14.15, 14.6, 16),
                         (11.2, 13.8, 16, 16.8), (11.8, 13.2, 16.8, 17.6)):
        p.append(part(box(a0, a1, o0, o1), b, t))
    p += [
        # The porch, with its raised front.
        [[box(13.8, 18.2, .4, 3.4)], 0, 6, .9, 'gabled', None, 1],
        part(box(13.8, 18.2, -.1, .5), 0, 5.7),
        part(box(14.8, 17.2, -.1, .5), 5.7, 6.4),
        # The red tower.
        part(box(-3.8, .2, -2.4, 2.4), 0, 14.1),
    ]
    outline = ring([(-16.6, -18.4), (-4, -16.6), (-4, -11), (-.5, -11), (-.5, -13.2), (17.5, -10.4), (18.9, -10.4), (18.9, -6), (17.5, -6),
                    (17.5, -.1), (18.2, -.1), (18.2, 3.4), (18, 4.5), (18, 16.3), (17.7, 19.3), (14, 19.3), (14, 17.6), (.4, 17.6),
                    (.4, 19.4), (-6.7, 19.4), (-6.7, 22.9), (-16.6, 22.9)])
    # From the north-east: the stepped gable, the bell tower, the square tower.
    mark = ['.....#.....',
            '....###....',
            '....#.#....',
            '.#..#.#.###',
            '###.###.###',
            '#######.###',
            '###########',
            '#.#########',
            '#.###.#####',
            '#.###.#####']
    return {'o': [outline], 'p': p, 'v': 225, 'g': mark}
