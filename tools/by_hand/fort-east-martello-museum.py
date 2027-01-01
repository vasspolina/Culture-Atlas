"""Fort East Martello Museum, 3501 South Roosevelt Boulevard, Key West, Florida.

A brick fort the United States Army began in 1862 and never finished or armed: a square citadel tower standing cornerwise
in a court, inside a ring of low vaulted casemates with a long straight front toward the sea road and pointed works at the
corners. The Key West Art and Historical Society has kept its museum in the casemates and the citadel since 1950.
Sources: the 2019 laser survey of the Florida Keys (NOAA, through USGS 3DEP): every height, above the ground at the front
wall (about 0.5 m above sea). OpenStreetMap relation 4759288 (the casemate ring and its court) and way 336594098 (the
citadel), which agree with the survey and the Esri aerial. Photographs of the front with the museum's painted sign, of the
citadel from the court and from the air (Key West Art and Historical Society's own page, Alamy, Tripadvisor, tour pages).
Measured: front range and the two corner works 4.5, the side arms and the round north end about 4, citadel 9.7 to the top
of its parapet.
Left out: the citadel's roof inside its parapet (1 m lower), the ruined arches at the north end, guns, anchors, signs, the
planting in the court.

`along` runs east with the front wall (bearing 90); `out` runs south, toward the road and the sea.
"""


def draw(h):
    s = h.site(90, 24.551944, -81.755)
    p = []

    def poly(pts, top):
        p.append(h.part(s.ring(pts), 0, top))

    # the casemate ring, piece by piece round the court
    poly([(-16, -10.1), (50.8, -11.1), (40.5, -20.8), (19.2, -20.2), (-4.7, -19.5), (-19.6, -16.8)], 4.5)
    poly([(50.8, -11.1), (60.9, -28.6), (52.7, -30.5), (46.1, -32.1), (40.5, -20.8)], 4.5)
    poly([(52.7, -30.5), (54, -35.5), (46.7, -38.7), (36.1, -37.7), (40.5, -33.4), (46.1, -32.1)], 4)
    poly([(46.7, -38.7), (53, -46.5), (41.7, -57.5), (39.2, -55.3), (25.1, -70.1), (22.9, -65.7), (43, -45.6), (36.1, -37.7)], 4)
    poly([(25.1, -70.1), (20.4, -72.2), (14.4, -72.2), (9.4, -70.1), (10, -65), (13.8, -67.5), (18.8, -67.5), (22.9, -65.7)], 4.3)
    poly([(9.4, -70.1), (-5.6, -55), (-7.5, -57.2), (-19.1, -44.3), (-12.9, -37.7), (-2.8, -36.8), (-9.4, -45), (9.3, -64.2), (10, -65)], 4)
    poly([(-12.9, -37.7), (-20.4, -34), (-18.5, -29.9), (-11.3, -30.5), (-6.9, -31.5), (-2.8, -36.8)], 4)
    poly([(-18.5, -29.9), (-25.4, -27.4), (-19.6, -16.8), (-4.7, -19.5), (-8.5, -25.8), (-11.3, -30.5)], 4.5)
    # the citadel, cornerwise in the court
    poly([(4.2, -45), (16.6, -33), (29, -45.9), (16.6, -57.8)], 9.7)
    o = [(50.8, -11.1), (60.9, -28.6), (52.7, -30.5), (54, -35.5), (46.7, -38.7), (53, -46.5), (41.7, -57.5), (39.2, -55.3), (25.1, -70.1),
         (20.4, -72.2), (14.4, -72.2), (9.4, -70.1), (-5.6, -55), (-7.5, -57.2), (-19.1, -44.3), (-12.9, -37.7), (-20.4, -34), (-18.5, -29.9),
         (-25.4, -27.4), (-19.6, -16.8), (-16, -10.1)]
    return {'o': [s.ring(o)], 'p': p, 'v': 0, 'g': [
        '....###....',
        '....###....',
        '....###....',
        '....###....',
        '###########',
        '###########',
        '####...####']}
