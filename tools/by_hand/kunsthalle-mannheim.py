"""Kunsthalle Mannheim, Friedrichsplatz 4: the Jugendstil building by Hermann Billing (1907, red sandstone, built for
the city's 300th anniversary) and the new building by gmp von Gerkan, Marg und Partner (Nikolaus Goetze; handed over
December 2017, opened 1 June 2018; the "Hector-Bau", in place of the 1983 Mitzlaff building).

The two stand back to back. The Billing building is T-shaped: a long front of two gallery wings with low glass roofs
either side of a square domed tower, the entrance pavilion before it (two pylons carrying figures, the concave
"MCMVII" front, lions on the stair cheeks) facing south-west; the stem of the T, the Athenetrakt, runs north-east and
meets the new building, which faces the Friedrichsplatz and the Wasserturm. The new building is a "city in the city":
exhibition cubes of different heights round a top-lit atrium, all inside one thin steel frame hung with bronze-coloured
metal mesh, with glass between the cubes.

Sources: OpenStreetMap (outline of the Billing building, way 309691731, and of the Hector-Bau, way 410945494, both
square and from the state survey; parts for the Athenetrakt, the tower, the portal and the lion plinths), Esri aerial
imagery (the atrium's pyramidal glass roof, the lower band along the south-west side of the new building, the glass
roofs of the wings), photographs on Wikimedia Commons ("KUNSTHALLE MANNHEIM.jpg", "Kunsthalle Mannheim 22/29/40.jpg",
"20180925Kunsthalle Mannheim1-3.jpg", "Kunsthalle Mannheim 01.JPG", "Kunsthalle Mannheim Altbau.jpg") and German
Wikipedia, gmp's and Heinze's project pages.

Published: the atrium 22 m high and 700 m2; the glass where the new building meets the Athenetrakt 21 m high and 30 m
wide; OpenStreetMap's 21 m for the new building and 14 m for the Athenetrakt. Estimated from the photographs: the
Billing wings' cornice at 13 m with glass hipped roofs to 16 m, the portal at 20 m, the tower's cornice at 22.5 m and
its low curved roof to 26 m (OpenStreetMap's 26 m); in the new building, the front cube in the middle of the
Friedrichsplatz front at 14 m with glass set back above it, the lower band to the south-west at 14 m, the cubes and
the frame at 21 m, the atrium roof rising to 23 m.

`along` runs east-south-east (bearing 120.7), with both long fronts; `out` runs south-south-west, from the
Friedrichsplatz front of the new building (out = -32.6) to the Billing front (out = 49.3, the portal to 54.8). The
origin is the pin, which stands inside the new building. The Athenetrakt and the tower sit at along -21.6 to -6.6.
"""


def draw(h):
    s = h.site(120.7)
    P = h.part
    p = []

    # ---- Billing building (1907) ----
    p.append(P(s.box(-50.3, -21.6, 33.6, 49.3), 0, 16, 3, 'hipped'))      # west wing, glass roof
    p.append(P(s.box(-6.6, 21.9, 33.7, 49.3), 0, 16, 3, 'hipped'))        # east wing, glass roof
    p.append(P(s.box(-50.3, -42.0, 49.2, 51.4), 0, 13))                   # end projections on the front
    p.append(P(s.box(13.7, 21.9, 49.3, 51.4), 0, 13))
    p.append(P(s.box(-21.6, -6.6, 33.7, 49.2), 0, 26, 3.5, 'dome'))       # the domed tower
    portal = s.ring([(-14.0, 52.3), (-15.6, 52.6), (-17.1, 53.5), (-18.1, 54.7), (-21.6, 54.7), (-21.6, 49.2),
                     (-6.6, 49.3), (-6.6, 54.8), (-9.9, 54.8), (-11.0, 53.4), (-12.4, 52.6)])
    p.append(P(portal, 0, 20))                                            # entrance pavilion, concave front
    p.append(P(s.box(-21.6, -18.3, 49.2, 55.0), 20, 21.5))                # pylon heads with the figures
    p.append(P(s.box(-9.9, -6.6, 49.2, 55.0), 20, 21.5))
    p.append(P(s.box(-9.9, -8.3, 54.8, 60.6), 0, 4))                      # lion plinths on the stair cheeks
    p.append(P(s.box(-19.7, -18.1, 54.7, 60.6), 0, 4))
    p.append(P(s.box(-21.5, -6.6, 13.8, 33.7), 0, 14))                    # Athenetrakt

    # ---- new building, gmp (2017) ----
    # Friedrichsplatz front, west to east: a full-height cube, the recessed entrance hall, a lower cube with glass
    # above it, the "K" cube at the east corner.
    p.append(P(s.box(-52.7, -30.6, -32.6, -12.0), 0, 21))
    p.append(P(s.box(-30.6, -20.7, -25.0, -12.0), 0, 21))
    p.append(P(s.box(-20.7, 2.0, -32.6, -12.0), 0, 14))
    p.append(P(s.box(-20.7, 2.0, -25.0, -12.0), 14, 21))
    p.append(P(s.box(2.0, 24.4, -32.6, -10.0), 0, 21))
    # west side, with its two shallow recesses
    p.append(P(s.ring([(-52.7, -12.0), (-46.0, -12.0), (-46.0, 12.0), (-52.6, 12.0), (-52.6, 5.9), (-50.3, 5.9),
                       (-50.3, 2.6), (-52.7, 2.6)]), 0, 21))
    # east side, with its two shallow recesses
    p.append(P(s.ring([(18.0, -10.0), (24.4, -10.0), (24.4, -0.7), (22.1, -0.7), (22.1, 2.7), (24.5, 2.7),
                       (24.5, 12.0), (18.0, 12.0)]), 0, 21))
    p.append(P(s.box(22.2, 24.4, -17.2, -13.8), 0, 21))                   # fills the east recess by the front cube
    p.append(P(s.box(-52.7, -50.4, -17.3, -13.8), 0, 21))                 # and the west one
    # the body round the atrium, and the atrium's glass roof
    p.append(P(s.box(-46.0, 18.0, -12.0, 12.0), 0, 21))
    p.append(P(s.box(-30.0, -8.0, -22.0, 0.0), 21, 23, 2, 'pyramidal'))
    # lower band along the south-west side, meeting the Athenetrakt
    p.append(P(s.box(-52.7, -27.3, 12.0, 18.0), 0, 14))
    p.append(P(s.box(-27.3, -0.8, 12.0, 13.8), 0, 14))
    p.append(P(s.box(-0.8, 24.5, 12.0, 18.1), 0, 14))

    billing = s.ring([(-6.6, 13.9), (-6.6, 33.7), (21.9, 33.7), (21.9, 51.4), (13.7, 51.4), (13.7, 49.3),
                      (-6.6, 49.3), (-6.6, 54.8), (-9.9, 54.8), (-11.0, 53.4), (-12.4, 52.6), (-14.0, 52.3),
                      (-15.6, 52.6), (-17.1, 53.5), (-18.1, 54.7), (-21.6, 54.7), (-21.6, 49.2), (-42.0, 49.2),
                      (-42.0, 51.4), (-50.3, 51.4), (-50.3, 33.6), (-21.6, 33.7), (-21.5, 13.8)])
    hector = s.ring([(-30.6, -32.5), (-52.7, -32.6), (-52.8, -17.3), (-50.4, -17.3), (-50.4, -13.8), (-52.6, -13.8),
                     (-52.7, 2.6), (-50.3, 2.6), (-50.3, 5.9), (-52.6, 5.9), (-52.7, 17.9), (-27.3, 18.0),
                     (-27.3, 13.8), (-0.8, 13.9), (-0.8, 18.0), (24.5, 18.1), (24.5, 2.7), (22.1, 2.7), (22.1, -0.7),
                     (24.4, -0.7), (24.4, -13.8), (22.2, -13.8), (22.2, -17.2), (24.3, -17.2), (24.4, -32.6),
                     (-20.6, -32.7), (-20.7, -25.0), (-30.6, -25.0)])

    # The Billing front faces south-west: the camera looks north-east at the portal, the new building rising behind.
    g = ['....###....',
         '...#####...',
         '...#####...',
         '.#.#...#.#.',
         '.##.....##.',
         '.##.###.##.',
         '###.#.#.###',
         '###.#.#.###',
         '#####.#####',
         '###########',
         '###########']
    return {'o': [billing, hector], 'p': p, 'v': 30.7, 'g': g}
