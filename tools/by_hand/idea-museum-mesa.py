"""i.d.e.a. Museum, 150 West Pepper Place, Mesa, Arizona.

The city's children's art museum (opened in 1987 as the Arizona Museum for Youth) in a former grocery store: a broad brick
hall under a shallow gable, with a painted tower wall at its south-west corner; east of it a long narrow range under a
metal roof that arches along its length and ends toward Pepper Place as a canopy over the entrance; lower flat-roofed
blocks east of that, one turned with the old street line; and a flat-roofed block joined on at the north.
Sources: the 2020 laser survey of Maricopa County (USGS 3DEP, AZ_MaricopaPinal_1_2020): every height and wall line, above
the pavement (378.2 m above sea). OpenStreetMap way 501539303 (the museum's outline, named), Esri aerial. Photographs of
the entrance under the curved blue roof and of the painted tower, both with the museum's sign (Visit Mesa, Phoenix With
Kids, Tripadvisor, Yelp, 12 News).
Measured: hall eaves 6.6 and ridge 9.5; the arched range 8.9 at its ends and 11.7 in the middle; tower wall 12.4; east
blocks 6.8 to 9.4; turned wing 4.2 to 5.7; north block 5.8; lean-to 4.1.
Estimated: where the canopy leaves the wall (4 m from its end) and its underside (7.5).
Unsure: the north block is inside the outline OpenStreetMap gives the museum and joins the hall; no photograph seen shows
its use.
Left out: the canopy's struts, the round block under it, shade sails, murals, roof machinery.

`along` runs east (bearing 90); `out` runs south, toward Pepper Place.
"""


def draw(h):
    s = h.site(90, 33.4166, -111.836)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def poly(pts, top):
        p.append(h.part(s.ring(pts), 0, top))

    # the hall, its lean-to and the tower wall
    q = h.part(s.box(-42, -7.5, -5, 23), 0, 9.5, 2.9, 'gabled')
    q[5] = 180
    p.append(q)
    box(-35, -7.5, 23, 30, 4.1)
    box(-42, -36, 23, 25, 12.4)
    # the range under the arched roof, stepped along its length
    for o0, o1, top in ((-7, -3, 9), (-3, 1, 10.2), (1, 5, 11), (5, 25, 11.7), (25, 29, 10.6), (29, 31, 9.8)):
        box(-7.5, .5, o0, o1, top)
    box(-7.5, .5, 31, 35, 9, 7.5)
    # east blocks
    box(.5, 12.5, -5, 7, 7.2)
    box(.5, 12.5, 7, 19, 8.3)
    box(1, 7, 9, 15, 9.4)
    box(.5, 12.5, 19, 25, 6.8)
    box(.5, 8, 25, 27, 6.8)
    poly([(12.5, 7), (23, 3), (28.5, .5), (28.5, 20.5), (12.5, 24.5)], 5.7)
    poly([(28.5, .5), (32.9, 3.8), (31, 8.9), (32.7, 16.3), (31, 19.6), (28.5, 20.5)], 4.2)
    # north block
    north = [(-17.5, -33.7), (7.7, -40.5), (13, -21), (0, -17.6), (.5, -7), (-10.1, -7), (-11.9, -14.5)]
    poly(north, 5.8)
    o = [(-42, -5), (-10.1, -5), (-10.1, -7), (-11.9, -14.5), (-17.5, -33.7), (7.7, -40.5), (13, -21), (0, -17.6), (.5, -7), (.5, -5),
         (12.5, -5), (12.5, 7), (23, 3), (28.5, .5), (32.9, 3.8), (31, 8.9), (32.7, 16.3), (31, 19.6), (12.5, 24.5), (8, 25), (8, 27),
         (.5, 27), (.5, 35), (-7.5, 35), (-7.5, 30), (-35, 30), (-35, 25), (-42, 25)]
    return {'o': [s.ring(o)], 'p': p, 'v': 0, 'g': [
        '#..........',
        '#.......##.',
        '#......####',
        '#######.###',
        '###########',
        '###########',
        '###########']}
