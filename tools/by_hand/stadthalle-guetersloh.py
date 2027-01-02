"""Stadthalle Guetersloh, Friedrichstrasse 10, Guetersloh, North Rhine-Westphalia.

The city's concert and congress hall, a many-cornered building of the 1970s. Hartig Meyer Woempner won the competition for a
new front in 2017 and wrapped it in white aluminium, finished in 2022 (the architects' page). Flat-roofed blocks of
different heights step up to the big hall, whose top leans inwards on all sides; the small hall is the block at the south
end, with the low restaurant under a wide roof, a terrace and broad steps between it and the east entrance.

Sources: North Rhine-Westphalia's state aerial, which shows the new white edges, and its 0.5 m surface heights, which
agree with them: every outline and height. OpenStreetMap way 265949074 (named, number 10) gives the outer walls. Photographs of the
finished building: the city's press pages (two from the east), the architects' site (the east entrance),
architektur-bildarchiv.de (south and west sides); the competition's four elevations.
Measured, above the forecourt at the east entrance (75.6 m above sea): big hall 14.3; stage and side blocks 12.1 to 12.9;
small hall 10.6; middle block over the restaurant 10.4; foyer 8.1, its edge 9; entrance wing 6.6 behind a front wall
9 to 10.2 high; restaurant roof 5.8; terrace 1.2. The square to the west lies 2.3 m lower than the east forecourt,
so the west side is really that much taller than drawn, and its low glass entrance roof is left out.
Estimated: the restaurant's glass walls under the roof, the column at its corner, the half step of the terrace.
Left out: the recessed balcony over the east entrance and other recesses in the front, upright fins, ramps, planters, solar panels.

`along` runs north, `out` east, from 51.90648, 8.37171. The view is from the east.
"""
import math

Z = 2.3     # the forecourt's height in the heights read, which start at 73.34 m above sea


def draw(h):
    s = h.site(0, 51.90648, 8.37171)
    p = []

    def block(ring, top, base=0):
        p.append(h.part(s.ring(ring), base, round(top - Z, 1)))

    def wall(a, b, h0, h1, inside, base, thick=.9):
        """A wall from a to b, h0 high at a and h1 at b, `thick` metres towards the point `inside`."""
        ring = s.front(a, b, inside)
        long = ring.long
        q = h.part(ring(0, long, -thick, 0), base, round(max(h0, h1) - Z, 1), round(abs(h1 - h0), 1), 'skillion' if h0 != h1 else '')
        if h0 != h1:
            c, d = (a, b) if h1 < h0 else (b, a)
            q[5] = round(math.degrees(math.atan2(d[1] - c[1], d[0] - c[0])) % 360, 1)
        p.append(q)

    # the big hall: a flat top inside a belt that leans out to its foot
    foot = [(-10.5, -23.3), (2, -26), (16, -28.7), (18.3, -32), (20.6, -32), (27, -27.3), (25.6, -23), (30, -14.8), (31.8, 0),
            (27, 7.8), (15, 10), (9.5, 6.8), (.4, 8.5), (-14, -.5), (-15, -14.5)]
    top = [(-9, -21.3), (2.5, -23.6), (17.3, -26.8), (19.6, -29.6), (19.8, -29.6), (25.4, -26), (23.4, -22.5), (25, -15), (28.4, -.5),
           (25, 4.7), (16, 6.3), (10.3, 3), (1, 4.7), (-11.5, -3), (-13, -14.2)]
    low = [13.9, 13.9, 14, 14.6, 14.6, 14.6, 14.6, 11.5, 11.2, 10.5, 10.5, 10.5, 11.5, 15, 15]
    block(top, 16.6)
    for i in range(len(foot)):
        j = (i + 1) % len(foot)
        q = s.slope([foot[i], foot[j]], [top[i], top[j]], round(low[i] - Z, 1), 14.3)
        q[1] = 0
        p.append(q)
    # north-west: the stage block, with the sloping edge of its roof to the north-east, and the low block before it
    block([(2, -33.6), (20.6, -37.7), (37.5, -26.9), (39.1, -19.4), (30.2, -17.4), (25.6, -23), (16, -24), (2, -23)], 14.6)
    q = s.slope([(39.7, -16.8), (30.8, -14.8)], [(39.1, -19.4), (30.2, -17.4)], 9.8, 12.3)
    q[1] = 0
    p.append(q)
    block([(3.3, -35.1), (9.1, -44.7), (14.4, -45.9), (15.5, -41), (20.6, -37.7), (2, -33.6)], 7.5)
    # west: the strip of offices
    block([(-15.6, -31), (3.3, -35.1), (2, -28), (-15, -28)], 3.5)
    block([(-9.5, -31.2), (2, -33.6), (2, -28), (-9.3, -28)], 11.7)
    block([(-18, -28.6), (-9.5, -30.2), (-9.3, -28.2), (2, -30.3), (2, -23), (-9, -21.5), (-13, -14.5), (-15.5, -17.8)], 14.4)
    block([(-20.6, -30), (-15.6, -31), (-15, -29.3), (-18, -28.6), (-15.5, -17.8), (-19, -17.8)], 11.8)
    block([(-27.3, -24.7), (-24.5, -29.1), (-20.6, -30), (-19, -17.8), (-21, -18)], 8.2)
    block([(-22.8, -14.2), (-15, -16), (-12, -7), (-20.8, -5.3)], 15.2)
    # the small hall, its lower front and the brick stair block beside it
    hall = [(-47.3, -14.1), (-44.2, -18.8), (-37.9, -20.3), (-35.8, -23.3), (-27.3, -24.7), (-21, -20.8), (-20.8, -17.8), (-15, -16),
            (-14, -.5), (-23.3, 1), (-26, 1.5), (-28.3, 3.3), (-45.6, -7.3)]
    block(hall, 12.9)
    block([(-45.6, -7.3), (-45.2, -4.2), (-30.7, 5), (-30.5, 6.2), (-28.3, 3.3)], 7.9)
    block([(-44.8, -22.6), (-40.4, -23.6), (-39.8, -19.8), (-44.2, -18.8)], 7.9)
    # the middle block behind the restaurant
    block([(-23.3, 1), (-14, -.5), (-12, 8.3), (-15.3, 13.6), (-16.1, 14.4), (-20.5, 11)], 12.7)
    # the restaurant: glass walls under a wide roof, one column at its corner
    block([(-28.3, 3.3), (-23.3, 1), (-20.5, 11), (-18.8, 12.6), (-24.3, 13.7), (-29.6, 10.3), (-30.5, 6.2)], 5.9, 1.2)
    p.append(h.part(s.ring([(-28.3, 3.3), (-23.3, 1), (-20.5, 11), (-16.1, 14.4), (-28.1, 17), (-30.5, 6.2)]), 3.6, 5.8))
    p.append(h.part(s.circle(-26.9, 15.7, .45, 10), 1.2, 3.6))
    # the foyer and the strip round the east of the big hall, with their raised edge
    block([(-14, -.5), (-12, 8.3), (-16.1, 14.4), (-10.4, 18.1), (-5.9, 17.1), (-1, 20.2), (0, 24.8), (24, 19.7), (34.8, 3),
           (33.7, -2), (30.8, -14.8), (25, -12), (20, 0)], 10.4)
    mid = (8, 12)
    for a, b, x, y in (((-16.1, 14.4), (-10.4, 18.1), 12.3, 11.3), ((-10.4, 18.1), (-5.9, 17.1), 11.3, 11.3),
                       ((-5.9, 17.1), (-1, 20.2), 11.3, 11.3), ((-1, 20.2), (0, 24.8), 11.3, 11.3),
                       ((24, 19.7), (34.8, 3), 11.3, 11.3), ((34.8, 3), (30.8, -14.8), 11.3, 11.3)):
        wall(a, b, x, y, mid, 8.1)
    # the east entrance wing: a low roof behind a high front wall
    block([(0, 24.8), (11.4, 32.1), (26.2, 28.8), (24, 19.7)], 8.9)
    mid = (14, 25)
    wall((0, 24.8), (11.4, 32.1), 11.3, 12.5, mid, 6.6)
    wall((11.4, 32.1), (26.2, 28.8), 12.5, 12.5, mid, 6.6)
    wall((26.2, 28.8), (24, 19.7), 12.5, 11, mid, 6.6)
    # the terrace and its steps
    p.append(h.part(s.ring([(-45.2, -4.2), (-47, .5), (-37.5, 13), (-27, 30.2), (-8, 27.2), (0, 24.8), (-1, 20.2), (-16, 12), (-28, 2)]), 0, .6))
    p.append(h.part(s.ring([(-45.2, -4.2), (-43.8, .6), (-35, 11.5), (-25.3, 28), (-9, 25.3), (-9.6, 17.9), (-16, 12), (-28, 2)]), 0, 1.2))
    o = [(-45.2, -4.2), (-47, .5), (-37.5, 13), (-27, 30.2), (-8, 27.2), (0, 24.8), (11.4, 32.1), (26.2, 28.8), (24, 19.7), (34.8, 3),
         (30.8, -14.8), (39.7, -16.8), (37.5, -26.9), (20.6, -37.7), (15.5, -41), (14.4, -45.9), (9.1, -44.7), (3.3, -35.1), (-15.6, -31),
         (-24.5, -29.1), (-27.3, -24.7), (-35.8, -23.3), (-37.9, -20.3), (-39.8, -19.8), (-40.4, -23.6), (-44.8, -22.6), (-44.2, -18.8),
         (-47.3, -14.1)]
    return {'o': [s.ring(o)], 'p': p, 'v': 270, 'g': [
        '...#####...',
        '..#######..',
        '####..#####',
        '#######.###',
        '#..########',
        '########..#',
        '#.#.###.#.#']}
