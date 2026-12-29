"""santralistanbul, the Silahtarağa power station turned arts campus: the two mesh-clad boxes of the contemporary arts
museum, the engine houses that are the Energy Museum, and the old boiler houses beside them.

The museum was designed by Nevzat Sayın (NSMH) and Emre Arolat (EAA), 2004 to 2007, on the footprint of two demolished
boiler houses. Sources: the architects' floor plans and sections with their scale bars, their photographs from the west,
south-west and from the air, Esri satellite pictures and OpenStreetMap's outlines.
Measured: the boxes' plan (35.8 by 24.2 m and 39.8 by 19.6 m, 5.4 m apart) and, on the section, set to the plan's length,
their heights (26 and 21.9 m, penthouses 30 and 25.9 m, concrete base 7.3 m) and the engine house (eaves 19.3 m, ridge
24.3 m). OpenStreetMap traced the engine houses from their leaning roofs; they stand about 7 m further west here.
Estimated from the photographs: the boiler houses, the chimneys and the tiled building. The campus's other buildings
(E3, E4, Seyfi Arkan and the workshops) are left out.

`along` runs east (bearing 89.4) and `out` south from a point in the triple-gabled boiler house.
"""


def draw(h):
    s = h.site(89.4, 41.0665, 28.9464)
    P, b = h.part, s.box

    def hall(a0, a1, o0, o1):
        """The engine houses stand 2.4 degrees off the rest."""
        t = lambda a, o: (a + (o + 29) * 0.041, o - (a - a0) * 0.041)
        return s.ring([t(a0, o0), t(a1, o0), t(a1, o1), t(a0, o1)])

    p = [
        # south box: concrete base, mesh volume, the taller roof behind the atrium, penthouse
        P(b(-29.6, -6.2, -64.4, -29.4), 0, 7.3),
        P(b(-30, -24.3, -64.8, -29), 7.3, 26.0),
        P(b(-24.3, -5.8, -64.8, -29), 7.3, 26.6),
        P(b(-19, -10.8, -62.2, -31), 26.6, 30.0),
        # north box
        P(b(-25, -6.2, -109.6, -70.6), 0, 7.3),
        P(b(-25.4, -5.8, -110, -70.2), 7.3, 21.9),
        P(b(-19, -10.8, -105, -74.5), 21.9, 25.9),
        # the bridge between them, the lift tower and the strip behind the south box
        P(b(-23.5, -7.5, -70.2, -64.8), 15.8, 22.6),
        P(b(-5.8, 0.2, -79, -73.5), 0, 21.0),
        P(b(-5.8, 1.2, -64, -29), 0, 13.5),
        # engine houses 1 and 2: the Energy Museum
        P(hall(1.5, 21.7, -51.5, -22), 0, 24.3, 5.0, 'gabled'),
        P(hall(1.5, 25.5, -22, 32), 0, 24.0, 5.4, 'gabled'),
        # boiler houses 1 and 2: three gables side by side
        P(b(-33.7, 1.5, -7.8, 0.5), 0, 17.0, 3.3, 'gabled'),
        P(b(-33.7, 1.5, 0.5, 8.8), 0, 17.0, 3.3, 'gabled'),
        P(b(-33.7, 1.5, 8.8, 17.1), 0, 17.0, 3.3, 'gabled'),
        # the glass hall between the boiler houses
        P(b(-37, 1.5, 17.1, 29.9), 0, 8.0),
        # boiler house 6: a roof rising to the south, then a step
        [[b(-42, 2, 29.9, 44.6)], 0, 21.5, 3.5, 'skillion', 0, 0],
        [[b(-42, 2, 44.6, 52)], 0, 26.0, 1.5, 'skillion', 0, 0],
        # the tiled building behind it
        P(b(0.7, 24.4, 37.6, 50.8), 0, 12.0, 3.2, 'hipped'),
    ]
    # riveted steel chimneys
    for a, o, r, top in ((-32.5, -9.6, 0.9, 20.0), (-16, -9.8, 1.2, 23.0), (-31, 19, 1.0, 21.5), (-17, 19.2, 1.2, 23.0)):
        p.append(P(s.circle(a, o, r, 12), 0, top - 0.8))
        p.append(P(s.circle(a, o, r + 0.5, 12), top - 0.8, top))
    o = [s.ring([(-30, -64.8), (-25.4, -64.8), (-25.4, -110), (-5.8, -110), (-5.8, -79), (0.2, -79), (0.2, -51.5), (20.8, -52.3),
                 (22, -23), (25.8, -23), (28, 31), (24.4, 37.6), (24.4, 50.8), (2, 52), (-42, 52), (-42, 29.9), (-37, 29.9),
                 (-37, 17.1), (-33.7, 17.1), (-33.7, -29), (-30, -29)])]
    g = ['.####......',
         '.####......',
         '######.#...',
         '######.#.#.',
         '######.#.#.',
         '######.#.#.',
         '######.###.',
         '######.####',
         '#.#.##.#.##',
         '#.#.##.#.##',
         '#.#.##.####']
    return {'o': o, 'p': p, 'v': 62, 'g': g}
