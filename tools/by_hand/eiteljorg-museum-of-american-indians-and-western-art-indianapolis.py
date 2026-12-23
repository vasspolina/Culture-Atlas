"""Eiteljorg Museum of American Indians and Western Art, 500 West Washington Street, White River State Park,
Indianapolis. Jonathan Hess (Browning Day Mullins Dierdorf) designed it after travelling the Southwest with the founder
Harrison Eiteljorg. It opened in 1989. Hess also designed the Mel and Joan Perelman Wing (June 2005), the north end
toward the Central Canal. The walls are honey-coloured Minnesota dolomite in plain stepped blocks, like a pueblo,
over a base of plum-coloured sandstone. The main front faces south across a lawn toward Washington Street. The
portico and The Greeter stand at the entrance. A low round drum of red sandstone sits in front of the west half, and
a timber pergola runs west from it. Behind the south block, the north wing holds a large round hall under a radial
skylight. The ground falls toward the canal on the north and west.

Sources: OpenStreetMap way 113050097 "Eiteljorg Museum" (one outline, no heights). It matches the Esri World Imagery
aerial within about 1 m and is used as `o` and for the plan of the main parts. The aerial gives the round hall's
skylight (about 22 m across), the low strips along the south front, the drum and pergola in front of it, and two
small pieces west of the north wing at the canal entrance (a dark canopy roof and a small block). Photographs seen:
the south front from the south-south-east (Commons, "Eiteljorg Museum of American Indians and Western Art 2024 jeh")
and from the south-east (architectureindiana.com set, 2016), the entrance with The Greeter, the drum close up (Commons,
Aiko Vanhulsen 2015), and the Washington Street sign wall. The museum's own building sheet gives the materials and
the 2005 wing.
Published: none of the heights. Estimated from the photographs, scaled by the south front's mapped width of 57 m:
the tallest block with the window over the entrance at about 15 m, the block west of it at about 12 m, the
westernmost strip at about 10.5 m, the east blocks at about 13 m, the low block with the sign at about 6.5 m. Also
estimated: the drum at about 6 m and the pergola at about 4.5 m. The north wing at about 10 m above the street side
and its round hall's drum at about 12.5 m. Its roof heights are estimated, as no photograph of the canal side was
found. Each height is taken to hold through the whole depth of the block; the aerial shows one flat roof there.

Frame: h.site(90) at the pin, which is on the building: `along` runs east along the south front, `out` runs south,
in metres. The helper `en(e, n)` takes metres east and north of the pin.
"""


def draw(h):
    s = h.site(90)
    P = h.part
    p = []

    def en(e, n):
        return (e, -n)

    def poly(pts):
        return s.ring([en(e, n) for e, n in pts])

    def box(e0, e1, n0, n1):
        return poly([(e0, n0), (e1, n0), (e1, n1), (e0, n1)])

    # The 1989 south block, in the stepped heights of the south front.
    p.append(P(poly([(-25.4, -34.5), (-20.4, -35.0), (-20.4, 9.1), (-24.5, 9.1), (-21.8, -24.9), (-25.9, -24.9)]),
               0, 10.5))                                                         # westernmost strip
    p.append(P(poly([(-20.4, -35.0), (-19.7, -43.9), (-19.5, -46.5), (-2.0, -45.1), (-2.0, 9.0), (-20.4, 9.1)]),
               0, 12))                                                           # block west of the entrance
    p.append(P(poly([(-2.0, -45.1), (3.6, -44.7), (7.9, -44.5), (25.0, -44.0), (25.0, -29.7), (24.0, -8.0),
                     (23.4, 8.0), (-2.0, 9.0)]), 0, 15))                          # the tall block with the window
    p.append(P(poly([(25.0, -37.6), (26.0, -37.6), (30.7, -37.3), (30.6, -28.5), (29.4, -8.2), (24.0, -8.0),
                     (25.0, -29.7)]), 0, 13))                                    # east blocks
    p.append(P(poly([(7.6, -48.7), (31.4, -47.0), (30.7, -37.3), (26.0, -37.6), (25.0, -44.0), (7.9, -44.5)]),
               0, 6.5))                                                          # low block with the sign
    p.append(P(box(-5.0, 4.0, -47.5, -45.0), 0, 5))                              # the portico at the entrance
    p.append(P(box(-6.2, 5.3, -26.5, -16.2), 15, 16.2))                           # skylight on the tall block

    # The red sandstone drum and the pergola running west from it.
    p.append(P(s.circle(*en(-14.9, -55.2), 6.2), 0, 6))
    p.append(P(s.circle(*en(-14.9, -55.2), 2.2, n=4), 6, 7.2, 1.2, 'pyramidal'))
    p.append(P(box(-37.2, -21.0, -48.3, -42.6), 3.7, 4.5))
    for e in (-36, -31.5, -27, -22.5):
        for n in (-47.6, -43.3):
            p.append(P(box(e, e + 0.8, n, n + 0.8), 0, 3.7))

    # The north wing (2005) and its round hall under the radial skylight.
    p.append(P(poly([(-5.7, 8.6), (23.4, 8.0), (23.4, 14.8), (18.4, 14.8), (18.4, 34.3), (29.6, 34.3), (29.6, 52.8),
                     (0.2, 52.1), (0.3, 54.4), (-6.1, 54.0), (-5.8, 40.3), (-11.6, 39.6), (-12.1, 34.3),
                     (-6.2, 34.3)]), 0, 10))
    p.append(P(poly([(23.4, 8.0), (30.2, 8.4), (29.6, 34.3), (18.4, 34.3), (18.4, 14.8), (23.4, 14.8)]), 0, 8))
    p.append(P(s.circle(*en(9.6, 25.7), 11.2), 0, 12.5))
    p.append(P(s.circle(*en(9.6, 25.7), 10.5), 12.5, 14.5, 2, 'dome'))

    # At the canal entrance, west of the north wing: the canopy and a small block.
    p.append(P(box(-15.4, -9.2, 44.2, 56.1), 4.5, 6))
    p.append(P(box(-15.4, -14.6, 44.2, 45.0), 0, 4.5))
    p.append(P(box(-15.4, -14.6, 55.3, 56.1), 0, 4.5))
    p.append(P(box(-13.7, -6.9, 35.0, 40.7), 0, 5))

    return {
        'o': h.mapped['o'] if h.mapped else [poly([
            (-11.6, 39.6), (-12.1, 34.3), (-6.2, 34.3), (-5.7, 8.6), (-24.5, 9.1), (-21.8, -24.9), (-25.9, -24.9),
            (-25.4, -34.5), (-20.4, -35.0), (-19.7, -43.9), (-19.5, -46.5), (3.6, -44.7), (7.9, -44.5),
            (7.6, -48.7), (31.4, -47.0), (30.7, -37.3), (26.0, -37.6), (25.0, -29.7), (30.6, -28.5), (29.4, -8.2),
            (24.0, -8.0), (23.4, 8.0), (30.2, 8.4), (29.6, 52.8), (0.2, 52.1), (0.3, 54.4), (-6.1, 54.0),
            (-5.8, 40.3)])],
        'p': p,
        'v': 350,
        'g': [
            '...........',
            '.....####..',
            '.....####..',
            '..#######..',
            '.#########.',
            '.##########',
            '.##########',
            '##..#######',
            '####.##.###',
            '####.##.###',
            '###########',
        ],
    }
