"""Dwor Karwacjanow (the Karwacjan Manor), ul. Wroblewskiego 10A, Gorlice: the art gallery of the Museum of the Karwacjan
and Gladysz Manors. A fifteenth-century defensive tower house of the town's founders, destroyed in 1915 and rebuilt to
the design of Krzysztof Filar, completed in 1992 (In Your Pocket).

A white block of two tall storeys on the edge of a bank, under a "broken" Polish roof: a low skirt of tiles, a recessed
timber band, and a steep hipped roof above it, its slopes steeper towards the ridge. Along the north side runs a low
annex with the same roof in small. The chimneys, the window frames and the monument in front are left out.

Sources: OpenStreetMap way 283396853 for the walls (surveyed; it agrees with the lidar within about half a metre; the
Esri aerial leans about 3 m east); the Polish state surface model (0.5 m lidar, geoportal.gov.pl) for every eaves and
ridge; photographs of the front, the north-west corner and the east end on the bank (malopolskidwor.pl,
polskaniezwykla.pl, bankfoto.info).

Measured, above the forecourt at the front (301.0 m above sea): main eaves about 9.6 m, upper eaves about 12.3, ridge 18.0;
annex eaves about 4.2, its upper eaves 5.8, top against the wall 8.2. Estimated from photographs: how far the two bands
stand back (about 1.5 m). The ground falls about 3 m to the east end; the drawing stands on the forecourt's level.

`along` runs east-south-east (bearing 99), from the front into the building; `out` runs south. The front is at -17.5.
"""


def draw(h):
    s = h.site(99, 49.6586, 21.1592)
    part = h.part
    p = [
        # The main block, its skirt roof, the recessed band, the upper roof and its steeper crown.
        part(s.box(-17.5, 3.7, -5.4, 6.2), 0, 9.7),
        part(s.box(-18.0, 4.2, -5.9, 6.7), 9.5, 14.8, 5.3, 'hipped'),
        part(s.box(-16.5, 2.1, -3.9, 4.5), 10.2, 12.4),
        part(s.box(-17.1, 2.7, -4.5, 5.1), 12.3, 17.1, 4.8, 'hipped'),
        part(s.box(-14.1, -0.3, -1.5, 2.1), 15.2, 18.0, 2.8, 'hipped'),
        # The annex on the north side: its roofs are hipped ones whose inner halves lie inside the main block.
        part(s.box(-16.4, 1.9, -9.3, -5.4), 0, 4.3),
        part(s.box(-17.0, 2.5, -9.9, -0.9), 4.2, 7.8, 3.6, 'hipped'),
        part(s.box(-15.3, 1.0, -8.4, -5.4), 4.8, 5.9),
        part(s.box(-15.6, 1.3, -8.7, -2.1), 5.8, 8.2, 2.4, 'hipped'),
    ]
    o = s.ring([(-16.4, -9.3), (-16.4, -5.4), (-17.5, -5.4), (-17.5, 6.2), (3.7, 6.2), (3.7, -5.4), (1.9, -5.4),
                (1.9, -9.3)])
    g = ['......#....',
         '.....###...',
         '....#####..',
         '...#######.',
         '....#.#.#..',
         '...#######.',
         '...#.#.#.#.',
         '.#########.',
         '####.....#.',
         '#..#.###.#.',
         '####.###.#.']
    return {'o': [o], 'p': p, 'v': 99, 'g': g}
