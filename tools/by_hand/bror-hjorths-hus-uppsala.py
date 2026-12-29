"""Bror Hjorths Hus, Norbyvagen 26, Uppsala: the sculptor's own timber house and studio, now a museum of his work.

House and studio by Sten Hummel-Gumaelius, 1943; exhibition and workshop wing by Bengt Lofberg, 1996 (museum's own site).
Heights of the 1943 house are read off the architect's south-west elevation of 1943 (sheet 15, on the museum's site),
scaled at 25 px a metre from two mapped lengths that agree to 2 per cent: studio 5.5 m at the street eaves, 6.9 at the
ridge, 4.9 at the yard eaves; low link 3.1 and 5.6; dwelling 6.2 and 8.0; its bay 3.3. A 2026 street photograph
(Panoramax), its camera solved from the mapped corners, gives the studio's street eaves again as 5.6 m and the 1996 wing
as 3.1 m. No open lidar covers it (Lantmateriet's surface model needs an account).
Plan: OpenStreetMap, set against the satellite picture; the far west corner of the 1996 wing fits the street photograph
less well than the rest. ESTIMATED: that the 1996 wing is one height with a flat roof throughout, and the link's ridge
standing over its middle. The studio's tall chimney and the small yard canopy are left out.
`along` runs roughly with the street (bearing 63.7); `out` runs away from it, down the garden.
"""


def draw(h):
    s = h.site(63.7, 59.849444, 17.620278)
    P = []

    def add(pts, base, top, roof=0, shape='', facing=None):
        q = h.part(s.ring(pts), base, top, roof, shape)
        q[5] = facing
        P.append(q)

    # studio: a low gable across the plot, turned 10 degrees from the rest, steeper on the yard side
    add([(-15.2, 1.7), (-4.4, 3.7), (-5.2, 7.8), (-16, 5.8)], 0, 6.9, 1.4, 'skillion', 344)
    add([(-16, 5.8), (-5.2, 7.8), (-6, 12), (-16.8, 10)], 0, 6.9, 2.0, 'skillion', 164)
    # link and dwelling
    add([(-11.1, 11), (-5.4, 11.8), (-5.6, 19.4), (-11.2, 19.4)], 0, 5.6, 2.5, 'gabled')
    add([(-13.7, 19.4), (-5.7, 19.4), (-5.9, 29.9), (-13.7, 29.9)], 0, 8.0, 1.8, 'gabled')
    add([(-14.8, 19.5), (-13.7, 19.5), (-13.7, 22), (-14.8, 22)], 0, 3.3)
    # the 1996 wing: along the street, then down the west side of the yard
    street = [(-34, -3.5), (-24.2, -5.6), (-16.2, -5.5), (-15.2, 1.7), (-16.1, 4.3), (-23.8, 2.9), (-32.1, 3.6)]
    west = [(-32.1, 3.6), (-23.8, 2.9), (-25.4, 10.8), (-22.3, 11.4), (-22.6, 18.2), (-20.9, 17.9), (-20.6, 21.4),
            (-26.3, 23), (-27.2, 19.4), (-28.4, 19.7)]
    add(street, 0, 3.1)
    add(west, 0, 3.1)

    o = s.ring(street[:4] + [(-4.4, 3.7), (-6, 12), (-5.6, 19.4), (-5.9, 29.9), (-13.7, 29.9), (-13.7, 22), (-14.8, 22),
                             (-14.8, 19.5), (-11.2, 19.4), (-11.1, 11.1), (-16.8, 10)] + street[4:6] + west[2:])
    return {'o': [o], 'p': P, 'v': 154, 'g': [
        '######.....',
        '#######....',
        '#.....#....',
        '#.....#....',
        '#.....#####',
        '#######.###',
        '#######.###']}
