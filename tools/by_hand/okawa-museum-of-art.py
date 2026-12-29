"""Okawa Museum of Art, on the slope of Mizuyama above Kiryu.

A white building that climbs a wooded hillside in steps: a three-storey block at the foot, a bar across the slope, a link and a
strip of roof, and at the top a wide flat block whose upper storey is all that shows from the road behind it, with the door
under a slanting canopy at its north-east corner and a round screen on the roof.
Outline: the city's PLATEAU model (Kiryu, 2020), which names the building; the division into roofs is from the aerial of the
Geospatial Information Authority. Measured: 18.8 m from the lowest ground to the top (PLATEAU); the ground (the same
authority's lidar): 132.5 m at the foot, 146.6 to 149 m on the road. Estimated: the foot block 10 m (from a photograph, by its
door), the bar 11 m, the link and strip 14.5 m, the round screen 1.5 m above the roof (from a photograph). The heights stand on
the lowest ground, so the hill behind is not shown. Seen: the road side from both ends and the foot from the south-west.
`along` runs east from the pin, `out` runs south.
"""


def draw(h):
    s = h.site(90, 36.41683, 139.334)
    p = []

    def add(pts, base, top):
        p.append(h.part(s.ring(pts), base, top))

    # The wide block at the top; its road front is the north side.
    add([(-23, -16.5), (1.2, -12.6), (4.4, -12.2), (7.6, .7), (7, 1), (8.4, 6.4), (-11.4, 6.4), (-14.2, -4.4), (-21.3, -3.2), (-23.7, -13.6)], 0, 18.8)
    p.append(h.part(s.circle(-17.6, -8, 2.6, 20), 18.8, 20.3))
    # The door's landing and the canopy over it.
    add([(.8, -14.4), (4, -14.1), (4.4, -12.2), (1.2, -12.6)], 0, 15.2)
    add([(-3.2, -15.2), (4, -14.1), (4.4, -12.2), (-2.9, -13.3)], 17.7, 18.2)
    # The lower strip along its south side, and the link down to the bar.
    add([(-11.4, 6.4), (8.4, 6.4), (9.9, 6), (11.7, 13.3), (5.5, 14.9), (5.4, 14.1), (-1.5, 15.8), (-4, 11.5), (-5, 7.6), (-11, 7.6)], 0, 14.5)
    add([(-11, 7.6), (-5, 7.6), (-4, 11.5), (-1.5, 15.8), (-1.4, 16.7), (-4.2, 17.4), (-8.7, 16.3)], 0, 14.5)
    # The bar across the slope and the block at the foot.
    add([(-28.6, 21.3), (-8.7, 16.3), (-4.2, 17.4), (-3, 22.1), (-8.6, 23.7), (-20.5, 27.2), (-26.3, 28.8)], 0, 11)
    add([(-20.5, 27.2), (-8.6, 23.7), (-7.2, 28.2), (-9.3, 28.9), (-6.2, 39), (-15.9, 42.1)], 0, 10)
    o = [(-23, -16.5), (1.2, -12.6), (.8, -14.4), (4, -14.1), (7.6, .7), (7, 1), (8.4, 6.4), (9.9, 6), (11.7, 13.3), (5.5, 14.9), (5.4, 14.1), (-1.5, 15.8),
         (-1.4, 16.7), (-4.2, 17.4), (-3, 22.1), (-8.6, 23.7), (-7.2, 28.2), (-9.3, 28.9), (-6.2, 39), (-15.9, 42.1), (-20.5, 27.2), (-26.3, 28.8),
         (-28.6, 21.3), (-8.7, 16.3), (-14.2, -4.4), (-21.3, -3.2), (-23.7, -13.6)]
    # The steps down the hill, from the east: the block at the foot on the left, the top block on the right.
    mark = ['........##.',
            '......#####',
            '......#####',
            '......#####',
            '....#######',
            '....#######',
            '..#########',
            '###########',
            '###########',
            '###########']
    return {'o': [s.ring(o)], 'p': p, 'v': 315, 'g': mark}
