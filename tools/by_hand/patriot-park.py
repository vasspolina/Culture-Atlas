"""Patriot Park, Kubinka: its Congress and Exhibition Centre (KVC "Patriot"), the park's central building.

The record is the whole military park (about 5,400 ha). The building that stands for it is the Congress and Exhibition
Centre on the park's main site off the Minsk highway: the Defence Ministry's central exhibition and congress hall of the
record's funding note, built 2015-16 and the venue of the Army forum. It is NOT at the record's pin: the pin
(55.56597, 36.71556, the English Wikipedia coordinate) sits on the older Kubinka tank-museum pavilions, about 7 km to
the west. The centre stands at about 55.5710, 36.8309 (Russian Wikipedia gives 55.5719, 36.8233 for the park).

Sources: OpenStreetMap (ways 446178870-446178876: entrances A, B, C as mapped, the round Congress Centre of 6 levels,
the centre's grounds tagged with patriotp.ru), Esri World Imagery at zoom 17 and 18 (plan of the halls, the central
block, the star-roofed rotunda, the two star tents on the plaza; shadows for heights), expomap.ru (4 exhibition
pavilions, 45,000 m2 closed exhibition space). No ground photograph of the exterior was found on Wikimedia Commons;
everything here is drawn from the aerial view.
Published: 4 pavilions, 6 levels for the Congress Centre (OSM). Estimated: every plan dimension (measured on the
imagery, about 1 m a pixel, shifted about 7 m to agree with OSM), and every height from shadow lengths calibrated on the
6-level rotunda (~29 m) and small kiosks: halls 28 m, central block 30 m with a 36 m core, links 14 m, entrance
pavilions 10 m, tents 12 m.

Frame: origin at the centre of the Congress Centre rotunda; `along` runs 4.5 degrees east of north, with the row of four
halls (A at the north end, D at the south); `out` runs to its right, east-south-east, from the plaza (out < 0, where
the entrances and the rotunda stand) to the halls (out 160 to 265). The halls face the plaza to the west, so the camera
looks east-south-east.
"""


def draw(h):
    s = h.site(4.5, 55.570966, 36.830893)
    P = h.part
    q = lambda pts: s.ring(pts)
    halls = {
        'A': [(352.0, 170.1), (352.9, 267.5), (201.1, 265.9), (199.0, 169.9)],
        'B': [(177.2, 168.9), (180.7, 264.8), (34.2, 262.8), (29.4, 167.0)],
        'C': [(-43.3, 164.6), (-38.9, 263.2), (-182.4, 265.0), (-187.5, 165.1)],
        'D': [(-206.3, 158.5), (-203.0, 261.2), (-357.5, 259.8), (-361.8, 162.6)],
    }
    parts = [P(q(r), 0, 28) for r in halls.values()]
    links = [
        [(201.0, 171.4), (201.0, 261.9), (177.5, 261.9), (177.5, 170.2)],     # between A and B
        [(-187.5, 165.1), (-182.4, 262.0), (-203.5, 261.5), (-206.0, 159.7)], # between C and D
    ]
    parts += [P(q(r), 0, 14) for r in links]
    # central block between B and C, with a taller core
    parts.append(P(q([(30.0, 180.6), (32.1, 253.5), (-42.7, 258.0), (-45.1, 183.7)]), 0, 30))
    parts.append(P(q([(22.8, 186.5), (25.4, 245.2), (-13.1, 246.9), (-15.7, 188.2)]), 0, 36))
    # the Congress Centre rotunda, star-patterned roof inside a parapet ring
    parts.append(P(s.circle(0, 0, 23, 40), 0, 27))
    parts.append(P(s.circle(0, 0, 17, 40), 27, 30, 3, 'cone'))
    # entrance pavilions A, B, C as OpenStreetMap maps them
    entrances = [
        [[36.83096, 55.57345], [36.82986, 55.57333], [36.82995, 55.57306], [36.83105, 55.57318], [36.83096, 55.57345]],
        [[36.82983, 55.57267], [36.82972, 55.57208], [36.83017, 55.57205], [36.83028, 55.57264], [36.82983, 55.57267]],
        [[36.82936, 55.56997], [36.82929, 55.5694], [36.82975, 55.56938], [36.82982, 55.56996], [36.82936, 55.56997]],
    ]
    parts += [P(r, 0, 10) for r in entrances]
    # long white roofed annexes beside entrances B and C
    parts.append(P(q([(110.4, -77.8), (112.7, -48.2), (44.0, -42.8), (41.7, -72.4)]), 0, 8, 3, 'round'))
    parts.append(P(q([(-46.9, -78.9), (-44.6, -50.7), (-107.9, -45.7), (-110.1, -74.0)]), 0, 8, 3, 'round'))
    # the two star tents on the plaza
    parts.append(P(s.circle(198.3, 6.1, 13, 10), 0, 12, 6, 'cone'))
    parts.append(P(s.circle(-187.0, -0.2, 13, 10), 0, 12, 6, 'cone'))

    o = [q(r) for r in halls.values()] + [q(r) for r in links]
    o += [q([(30.0, 180.6), (32.1, 253.5), (-42.7, 258.0), (-45.1, 183.7)]), s.circle(0, 0, 23, 40)] + entrances
    g = [
        '.....#.....',
        '.....#.....',
        '....###....',
        '###########',
        '.#########.',
        '..#######..',
        '...#####...',
        '..###.###..',
        '..##...##..',
        '.##.....##.',
        '...........',
    ]
    return {'o': o, 'p': parts, 'v': 94.5, 'g': g}
