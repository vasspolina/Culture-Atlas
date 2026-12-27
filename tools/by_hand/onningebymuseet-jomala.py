"""Önningebymuseet, Jomala, Åland: the red timber and rubble-stone barn of the Jonesas farm, with a gabled front in the
middle of its long north side. The museum of the Önningeby artists' colony, founded in 1992.

Sources: photographs of the front (the museum's own, Visit Åland, Eckerö Linjen), an Esri satellite picture and
OpenStreetMap's outline (36.5 by 10 m). The satellite picture shows the gable and the lane on the north side and the pale
roof of the stone end to the east, as in the photographs.
Measured: the plan, the stone end (10.7 m) and the gable's place and width. Estimated, from the door and windows: eaves
3.3 m, ridge 6.8 m, gable 7.4 m.

`along` runs up the front (bearing 78.5) from the north-west corner, `out` runs back from the lane into the building.
"""


def draw(h):
    s = h.site(78.5, 60.118123 + 18.7 / 111320, 20.006512 - 10.7 / 55460.0)
    P, b = h.part, s.box
    p = [
        # red timber barn and the stone end
        P(b(0, 25.8, 0, 10), 0, 6.8, 3.5, 'gabled'),
        P(b(25.8, 36.5, 0.15, 9.85), 0, 6.7, 3.5, 'gabled'),
        # the gabled front, its ridge running back to the main ridge
        P(b(9.5, 16.9, -0.7, 5.6), 0, 7.4, 2.7, 'gabled'),
        # chimney on it, roof light
        P(b(11.0, 11.6, 3.2, 3.8), 6.0, 8.0),
        # door with its white frame, doorstep, attic window, small windows
        P(b(12.1, 14.3, -0.95, -0.7), 0.3, 3.1), P(b(11.2, 15.2, -2.2, -0.7), 0, 0.35),
        P(b(12.7, 13.7, -0.9, -0.7), 4.4, 5.9),
        P(b(10.3, 11.0, -0.85, -0.7), 1.9, 2.6), P(b(15.4, 16.1, -0.85, -0.7), 1.9, 2.6),
        P(b(2.6, 3.5, -0.15, 0), 1.4, 2.5), P(b(5.4, 6.3, -0.15, 0), 1.4, 2.5),
        # the wooden landing at the back
        P(b(10.6, 14.4, 10, 17), 0, 0.5),
    ]
    p[2][6] = 1     # the ridge runs front to back
    o = [s.ring([(0, 0), (9.5, 0), (9.5, -0.7), (16.9, -0.7), (16.9, 0), (36.5, 0), (36.5, 10), (0, 10)])]
    g = ['.....#.....',
         '....###....',
         '...##.##...',
         '###########',
         '###########',
         '###########',
         '#.###.###.#',
         '#.###.###.#',
         '#####.#####']
    return {'o': o, 'p': p, 'v': 150, 'g': g}
