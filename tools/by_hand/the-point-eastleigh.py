"""The Point, Eastleigh: the former town hall, built 1899 to designs by Mitchell, Son and Gutteridge, with the
Carnegie library of 1935 by F. G. Lee beside it; made into an arts centre from 1994 by Burrell Foley Fischer, who
joined the two with a glazed atrium in 2009.

To the road stands a two-storey brick front, its end bays brought forward under hipped roofs, a small clock turret on the
ridge. East of it the end of a hall shows a round-headed gable over a glazed entrance with a flat canopy, and a low lodge
beside it. The theatre, with a large pitched roof and cut corners, fills the back on the west; the old library, now the dance
studio, under a pyramid roof and the Creation Space, a plain brick block with a roof light, stand on the east.
Measured: the outline (OpenStreetMap, with the aerial photograph) and all roof levels (Environment Agency 1 m lidar, above
the pavement in front, 16 m above sea): theatre ridge 13.5 m, front ridges 9.9 over eaves of 7.6, hall 8.9, dance studio 10.9,
Creation Space 7.5 and 10.9 at its roof light.
Seen: the whole front from the south-east (Alamy and a street view), the entrance, the east side from the park (two dates), the
library's front. Read off these photographs: the width of the round gable, the clock turret (13 m), the lodge, the canopy's posts.
Estimated: the lodge's depth. The west and north sides are known from above only. Left out: chimneys, windows, the stone
hood of the middle door, finials, the plant enclosure on the Creation Space's roof.

`along` runs east with the front and `out` south towards Leigh Road, in metres.
"""


def draw(h):
    s = h.site(101, 50.97013, -1.35571)
    part = h.part

    def poly(pts, base, top, roof=0, shape=''):
        return part(s.ring(pts), base, top, roof, shape)

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        return part(s.box(a0, a1, o0, o1), base, top, roof, shape)

    def turned(q, falls):                                   # the way the roof falls
        q[5] = falls
        return q

    E = 101
    EAVES, FRONT, PAV = 7.6, 36.7, 37.8
    p = [
        # The theatre: walls with cut northern corners, its roof, the lower strips round it.
        poly([(-19.6, 21.3), (-19.6, -1.5), (-17.2, -6.0), (-14.7, -7.6), (-4.4, -7.6), (-4.4, 21.3)], 0, 8.2),
        box(-19.6, -4.4, -3.0, 21.3, 8.2, 13.5, 5.3, 'hipped'),
        poly([(-18.2, -3.0), (-16.0, -6.0), (-5.0, -6.0), (-4.6, -3.0)], 8.2, 9.6),
        box(-20.8, -19.6, 1.3, 24.2, 0, 4.2), box(-19.6, -15.6, 21.3, 26.7, 0, 4.2),
        box(-14.0, -3.5, -11.4, -7.6, 0, 4.2),
        poly([(-4.4, -7.4), (3.4, -7.3), (4.4, -6.2), (4.4, 16.0), (-.6, 16.0), (-.6, 25.5), (-4.4, 25.5)], 0, 7.6),
        box(-.6, 4.4, 16.0, 26.0, 0, 3.9),
        # Between theatre and front range.
        box(-15.6, -4.4, 21.3, 25.5, 0, 8.5),
        turned(box(-15.4, -10.2, 24.0, 32.0, 0, 9.7, 2.3, 'gabled'), E),
        turned(box(-6.8, -2.0, 24.0, 32.0, 0, 9.7, 2.3, 'gabled'), E),
        box(-10.4, 4.4, 26.0, 31.0, 0, 7.3),
        box(4.2, 10.2, 12.2, 17.6, 0, 11.0),
        turned(box(4.2, 10.6, 17.6, 32.0, 0, 9.6, 1.7, 'gabled'), E),
        # The front range, its pavilions and the lower west wing.
        box(-16.8, 10.4, 30.5, FRONT, 0, EAVES),
        box(-16.8, 10.4, 30.2, FRONT + .5, EAVES, 9.9, 2.3, 'hipped'),
        box(-16.8, -11.2, 30.5, PAV, 0, EAVES),
        box(-17.2, -10.8, 30.2, PAV + .5, EAVES, 9.9, 2.3, 'hipped'),
        box(4.8, 10.4, 30.5, PAV, 0, EAVES),
        box(4.4, 10.8, 30.2, PAV + .5, EAVES, 9.9, 2.3, 'hipped'),
        box(-25.2, -16.8, 26.9, 33.4, 0, 9.8, 2.4, 'hipped'),
        # The clock turret on the ridge.
        box(-3.9, -2.7, 33.1, 34.3, 9.4, 11.8), box(-4.0, -2.6, 33.0, 34.4, 11.8, 13.0, 1.2, 'pyramidal'),
        # The hall with its round gable, the aisle, the lodge at the aisle's end, the block with a zinc roof behind.
        turned(box(10.4, 19.6, 18.6, 34.6, 0, 8.9, 3.9, 'gabled'), E),
        turned(box(11.6, 17.6, 34.4, 35.0, 0, 9.4, 3, 'round'), E),
        turned(box(19.6, 22.8, 18.6, 33.0, 0, 5.0, 2.1, 'skillion'), E),
        box(19.6, 23.1, 33.0, 35.9, 0, 4.3, 1.3, 'hipped'),
        box(10.6, 23.2, 11.0, 18.6, 0, 8.2, 3.8, 'pyramidal'),
        # The glazed entrance, its canopy and two round posts.
        box(10.8, 18.2, 35.0, 37.2, 0, 3.1), box(10.8, 18.9, 35.0, 39.0, 3.1, 3.5),
    ]
    p += [part(s.circle(a, 38.5, .13, 8), 0, 3.1) for a in (15.6, 18.2)]
    # The atrium, the low link and the dance studio.
    p += [
        poly([(4.4, 3.5), (22.7, 3.3), (23.1, 11.0), (4.4, 11.0)], 0, 4.0),
        poly([(11.4, 2.7), (10.6, -2.0), (12.6, -2.2), (11.4, -11.5), (13.2, -11.9), (12.8, -13.7), (27.4, -15.9),
              (28.4, -9.0), (18.0, -7.6), (17.0, 3.3)], 0, 4.2),
        poly([(16.6, -6.2), (27.0, -7.8), (28.3, 1.4), (26.6, 2.9), (18.0, 3.9)], 0, 7.9),
        poly([(16.4, -6.4), (27.2, -8.0), (28.6, 2.0), (17.8, 3.9)], 7.9, 10.9, 3.0, 'pyramidal'),
    ]
    # The Creation Space and the lower curved wall on the north.
    p += [
        poly([(9.7, -22.1), (9.3, -26.4), (27.9, -28.6), (29.2, -16.2), (11.0, -13.5)], 0, 7.5),
        poly([(14.6, -24.4), (25.2, -25.8), (26.4, -17.0), (15.8, -15.5)], 7.5, 10.9, 3.4, 'pyramidal'),
        poly([(7.4, -21.8), (7.1, -24.1), (7.8, -25.2), (10.8, -27.6), (13.9, -29.0), (17.6, -30.3), (21.8, -31.6),
              (22.2, -27.8), (9.7, -22.1)], 0, 6.8),
        poly([(21.8, -31.6), (25.5, -32.8), (26.0, -28.4), (22.2, -27.8)], 0, 4),
    ]
    mark = ['...........',
            '.......###.',
            '......#####',
            '##..#######',
            '#######.###',
            '###########',
            '#.#.###.###',
            '###########',
            '#.#.#######',
            '#######.#.#',
            '#######.#.#']
    outline = [(-20.8, 24.2), (-20.8, 1.3), (-19.4, -1.5), (-17.0, -6.0), (-14.5, -8.5), (-14.0, -11.4), (-3.5, -11.4),
               (-3.5, -7.8), (3.4, -7.6), (4.4, -6.5), (4.4, 3.5), (11.4, 2.7), (10.6, -2.0), (12.6, -2.2), (11.4, -11.5),
               (9.7, -22.1), (7.4, -21.8), (7.1, -24.1), (10.8, -27.6), (17.6, -30.3), (25.5, -32.8), (26.0, -28.4),
               (28.3, -28.7), (29.6, -16.2), (27.6, -15.9), (28.8, 1.8), (26.6, 2.9), (22.7, 3.3), (23.1, 35.9),
               (18.9, 35.9), (18.9, 39.0), (10.8, 39.0), (10.8, 38.3), (-17.2, 38.3), (-17.2, 33.4), (-25.2, 33.4),
               (-25.2, 26.9), (-20.8, 26.9)]
    # From Leigh Road, a little from the east.
    return {'o': [s.ring(outline)], 'p': p, 'v': 345, 'g': mark}
