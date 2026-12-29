"""National Museum of Resistance and Human Rights, Place de la Résistance, Esch-sur-Alzette: opened in 1956 to a design by Nicolas
Schmit-Noesen, renovated and extended by Jim Clemes Associates and open again in 2024 (paperjam.lu; mnr.lu).

A pale stone memorial at the back of a court: a row of tall square pillars under a flat roof on the square, a second, deeper
roof on two rows of pillars, then the museum's front with its two rows of small square windows and its high bronze door. Low
flat roofs run back from it to the new building on rue de l'Alzette, a narrow dark brick house whose front is a stack of
boxes parted by a crooked glass crack.

The two office wings either side of the court carry the ends of the pillared roofs. Nothing read says that they are the museum's, so
they are left out.

Sources: three photographs of the square front and two of the street front (mnr.lu; paperjam.lu), Luxembourg's lidar survey
of 2024 (surface less terrain, 0.5 m) and OpenStreetMap's outlines. Measured: every roof and its edges. Estimated from the photographs: the
pillars' places and width, the depth of the roof beams, the brick screens beside the front, the boxes of the street front.

Frame: h.site(64, 49.4924, 5.976): `along` runs east-north-east to the square, `out` south-south-east to rue de l'Alzette.
Zero is the floor of the court, about half a metre above the square.
"""


def draw(h):
    s = h.site(64, 49.4924, 5.976)
    P, box = h.part, s.box
    p = [
        # the pillared roof on the square
        P(box(9.4, 13.3, -13.0, 10.0), 11.8, 13.3),
        # the second roof, over the way in
        P(box(-7.0, -.4, -13.0, 10.0), 11.8, 13.2),
    ]
    for o in (-8.2, -3.7, .8, 5.3):
        p.append(P(box(11.0, 11.8, o - .4, o + .4), 0, 11.8))
    for o in (-9.0, -4.0, 1.0, 6.0):
        for a in (-1.6, -6.2):
            p.append(P(box(a - .35, a + .35, o - .35, o + .35), 0, 11.8))
    p += [
        # the front: the wall, the door's recess, the wall over it, the oversailing roof
        P(box(-13.8, -7.4, -10.6, -2.6), 0, 9.2),
        P(box(-13.8, -8.2, -2.6, -.4), 0, 4.6),
        P(box(-13.8, -7.4, -2.6, -.4), 4.6, 9.2),
        P(box(-13.8, -7.4, -.4, 7.6), 0, 9.2),
        P(box(-14.2, -6.9, -11.5, 8.4), 9.2, 9.6),
        # the brick screens either side
        P(box(-8.2, -7.8, -13.0, -10.6), 0, 7),
        P(box(-8.2, -7.8, 7.6, 10.0), 0, 7),
        # the hall behind and the new rooms that join it to the street
        P(box(-30.6, -14.2, -9.3, 4.2), 0, 7.8),
        P(box(-37.4, -30.6, -9.3, 12.0), 0, 7.7),
    ]
    # the new house on the street
    b = P(box(-37.4, -30.4, 12.0, 22.9), 0, 18.8, 2.5, 'gabled')
    b[5] = 154
    p.append(b)
    p.append(P(box(-37.3, -30.4, 22.9, 23.5), 0, 14.2))
    for a, f, z0, z1 in ((-35.4, 24.4, 11.8, 16.3), (-35.1, 24.0, 10.1, 11.8), (-34.6, 24.7, 5.7, 10.1), (-35.1, 24.1, 2.2, 5.7),
                         (-33.6, 24.4, 0, 2.2)):
        p.append(P(s.ring([(-37.4, 22.9), (a + .5, 22.9), (a, f), (-37.4, f - .3)]), z0, z1))
    for a, f, z0, z1 in ((-34.9, 24.2, 12.1, 14.6), (-33.7, 24.5, 8.9, 12.1), (-32.8, 24.0, 6.8, 8.9), (-33.7, 24.4, 4.8, 6.8),
                         (-34.5, 24.6, 2.6, 4.8)):
        p.append(P(s.ring([(a, 22.9), (-30.4, 22.9), (-30.4, f - .2), (a, f)]), z0, z1))
    o = [box(9.4, 13.3, -13.0, 10.0),
         s.ring([(-37.4, -9.3), (-14.2, -9.3), (-14.2, -11.5), (-7.8, -11.5), (-7.8, -13.0), (-.4, -13.0), (-.4, 10.0), (-7.8, 10.0), (-7.8, 8.4),
                 (-14.2, 8.4), (-14.2, 4.2), (-30.6, 4.2), (-30.4, 12.0), (-30.4, 24.3), (-37.4, 24.3)])]
    mark = ['###########',
            '#..#...#..#',
            '#..#...#..#',
            '#..#####..#',
            '#..#.#.#..#',
            '#..##.##..#',
            '#..##.##..#']
    return {'o': o, 'p': p, 'v': 275, 'g': mark}
