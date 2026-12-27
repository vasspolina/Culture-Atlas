"""Museo Casa de Ricardo Rojas, Charcas 2837: the writer's house by Angel Guido (commissioned in 1927), whose street front
repeats that of the Tucuman house where independence was declared, and whose cloistered patio ends in a carved
Andean baroque front.

Sources: city street photographs (parcel 015-117-026), Flickr photographs of the street front and of the patio from two
sides, five dated Esri satellite pictures, the parcel outline (Buenos Aires cadastre) and the city's photogrammetric
survey of building fabric ('tejido urbano': outlines, and storeys counted at 2.8 m). Measured on them: the plot, the
patio, the wings and which of them have two storeys. Estimated from the door and people in the photographs: heights
(street eave 4.1 m, portal 6.2 m, patio front 7.6 m, terrace block 7.4 m).

`along` runs from Charcas into the plot (bearing 45), `out` runs to the right, both in metres from -34.59395, -58.406263,
a point just outside the plot on its right.
"""


def draw(h):
    s = h.site(45, -34.59395, -58.406263)
    b = s.box

    def lean(ring, base, top, roof, deg):
        return [[ring], base, top, roof, 'skillion', deg % 360, 0]
    P = h.part
    F = lambda o: -12.9 + (o + 21.7) * 0.2      # the street line, slightly skew
    p = [
        # street wing: tiled, either side of the portal
        P(s.ring([(F(-21.6), -21.6), (F(-5.8), -5.8), (-4.6, -5.8), (-4.6, -21.6)]), 0, 5.6, 1.5, 'gabled'),
        # the portal: twisted columns on plinths, the arched cornice, the flat attic behind
        P(s.ring([(F(-16.3) - 0.5, -16.3), (F(-11.1) - 0.5, -11.1), (F(-11.1) + 1.5, -11.1), (F(-16.3) + 1.5, -16.3)]), 0, 4.9),
        P(s.ring([(F(-15.9) - 0.3, -15.9), (F(-11.5) - 0.3, -11.5), (F(-11.5) + 1.2, -11.5), (F(-15.9) + 1.2, -15.9)]), 4.9, 6.2),
        P(s.ring([(F(-16.5) - 0.9, -16.5), (F(-15.3) - 0.9, -15.3), (F(-15.3), -15.3), (F(-16.5), -16.5)]), 0, 5.1),
        P(s.ring([(F(-12.1) - 0.9, -12.1), (F(-10.9) - 0.9, -10.9), (F(-10.9), -10.9), (F(-12.1), -12.1)]), 0, 5.1),
        # the two cloister walks, tiled, falling to the patio
        lean(b(-4.6, 6.6, -21.6, -17.2), 0, 5.4, 1.2, 135),
        lean(b(-4.6, 6.6, -8.8, -6), 0, 5.2, 1.0, 315),
        # the main room behind the patio, its long slope to the patio
        lean(b(6.6, 13.4, -21.6, -6.3), 0, 6.6, 2.2, 225),
        lean(b(13.4, 16, -21.6, -6.4), 0, 6.6, 1.2, 45),
        # the carved patio front: base, cornice, curved crest in steps, the two side pinnacles and small windows
        P(b(5.8, 7, -15.3, -10.7), 0, 5.2),
        P(b(6, 7, -15.0, -11.0), 5.2, 6.0), P(b(6, 7, -14.5, -11.5), 6.0, 6.8), P(b(6, 7, -13.8, -12.2), 6.8, 7.5),
        P(b(6, 6.7, -15.3, -14.7), 5.2, 6.9, 0.6, 'pyramidal'), P(b(6, 6.7, -11.3, -10.7), 5.2, 6.9, 0.6, 'pyramidal'),
        P(b(6.2, 6.6, -16.8, -15.7), 1.2, 3.7), P(b(6.2, 6.6, -10.3, -9.2), 1.2, 3.7),
        # the two-storey block behind, under a flat terrace, and its narrow arm along the plot
        P(b(16.3, 26.8, -21.4, -6.4), 0, 7.0),
        P(b(16.3, 26.8, -21.4, -21.1), 7.0, 7.7), P(b(16.3, 26.8, -6.7, -6.4), 7.0, 7.7), P(b(26.5, 26.8, -21.1, -6.7), 7.0, 7.7),
        P(b(26.8, 36.5, -9.6, -6.9), 0, 6.2),
        # one-storey rear pieces round the back garden
        P(b(26.8, 36.3, -21.3, -17), 0, 3.4), P(b(36.5, 42, -9.6, -7.1), 0, 3.4),
        # the quatrefoil fountain
        P(s.circle(1, -13, 1.3, 12), 0, 0.6),
    ]
    o = [s.ring([(F(-21.6), -21.6), (F(-5.8), -5.8), (16, -6.4), (36.5, -6.9), (42, -7.1), (42, -9.6), (26.8, -9.6),
                 (26.8, -17), (36.3, -17), (36.3, -21.3)])]
    g = ['.....#.....',
         '....###....',
         '...#####...',
         '..#######..',
         '..#######..',
         '####...####',
         '####...####',
         '#.##...##.#',
         '#.##...##.#',
         '####...####']
    return {'o': o, 'p': p, 'v': 60, 'g': g}
