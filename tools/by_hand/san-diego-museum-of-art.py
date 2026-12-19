"""San Diego Museum of Art, 1450 El Prado, Balboa Park (William Templeton Johnson and Robert W. Snyder, 1926; west wing
and May S. Marcy Sculpture Court, Mosher & Drew, 1966; east wing 1974).

The 1926 building faces south across the Plaza de Panama: a long range under a red-tiled hipped roof, crossed in the
middle by a second tiled range that runs back to the north, with the plateresque frontispiece (after the University of
Salamanca) standing proud of the facade and above the eaves. The 1966 west wing and the 1974 east wing are flat-roofed.
Sources: OpenStreetMap's outline of the museum (relation 12647887, "The San Diego Museum of Art"), which matches Esri
aerial imagery closely and is kept as the outline; that imagery for the plan of the roofs (the tiled cross, the flat
wings, the coffered roof round the sculpture court and the open court in it, where the Panama 66 restaurant is); and
the frontal views on Wikimedia Commons ("Plaza de Panama and San Diego Museum of Art.jpg", "San Diego Museum of Art
01.jpg", "Front facade - San Diego Museum of Art - DSC06791.JPG"). Heights are estimated from those views, scaled by
the frontispiece's mapped width (15.2 m): eaves about 13.5 m above the plaza, ridge about 16 m, the frontispiece's
cornice about 15.5 m and its crowning shield about 18 m. The wings' heights (9 m, a taller block at 11 m, the
sculpture court's roof at 6 m) are estimates: no photograph seen shows them clearly. Plans to replace the 1966 west
wing (Foster + Partners) had not broken ground when this was drawn, so it stands as built.
The frame is plain east and north of the pin, in metres (the facade runs due east-west): `x` east, `y` north; the
facade is at y = -11.3, the frontispiece's face at y = -14.4.
"""


def draw(h):
    s = h.site(90)                    # along = east, out = south
    part = h.part

    def box(x0, x1, y0, y1):
        return s.box(x0, x1, -y1, -y0)

    p = []
    # The 1926 building: the long front range and the range that crosses it, both under hipped tiled roofs.
    p.append(part(box(-32.2, 31.8, -11.3, 3.5), 0, 16.0, 2.5, 'hipped'))
    p.append(part(box(-10.0, 10.5, -11.3, 20.0), 0, 16.0, 2.5, 'hipped'))
    # The frontispiece, proud of the facade and above the eaves; its cresting and the crowning shield.
    p.append(part(box(-7.6, 7.6, -14.4, -8.0), 0, 15.5))
    p.append(part(box(-7.0, 7.0, -13.8, -10.0), 15.5, 16.8))
    p.append(part(box(-2.0, 2.0, -12.8, -11.2), 16.8, 18.0))
    # Flat-roofed blocks in the angles behind the front range.
    p.append(part(box(-32.2, -10.0, 3.5, 20.0), 0, 9.0))
    p.append(part(box(10.5, 31.5, 3.5, 20.0), 0, 9.0))
    # The east wing (1974), set back from the facade, with a low block at its south end.
    p.append(part(box(31.5, 48.4, -1.0, 35.9), 0, 9.0))
    p.append(part(box(31.8, 48.4, -5.6, -1.0), 0, 5.0))
    # The west wing (1966): the block joining the old building, the galleries along the plaza, and a taller block.
    p.append(part(box(-36.5, -32.2, -8.2, 20.0), 0, 9.0))
    p.append(part(box(-56.0, -36.5, -10.4, 20.0), 0, 9.0))
    p.append(part(box(-80.4, -36.4, -33.6, -10.4), 0, 9.0))
    p.append(part(box(-80.4, -47.0, -33.0, -16.6), 9.0, 11.0))
    # The May S. Marcy Sculpture Court: a coffered roof on four sides of an open court.
    p.append(part(box(-80.4, -36.4, -61.0, -49.5), 0, 6.0))
    p.append(part(box(-80.4, -36.4, -38.0, -33.6), 0, 6.0))
    p.append(part(box(-80.4, -70.0, -49.5, -38.0), 0, 6.0))
    p.append(part(box(-46.8, -36.4, -49.5, -38.0), 0, 6.0))
    # The ground the museum covers, as OpenStreetMap outlines it (x east, y north of the pin, metres).
    outline = [(-80.3, -60.9), (-80.4, -10.4), (-55.9, -10.4), (-56.0, 19.9), (31.5, 20.2), (31.5, 35.8), (48.3, 35.9),
               (48.5, -5.6), (31.8, -5.7), (31.8, -11.1), (7.6, -11.2), (7.6, -14.4), (-7.6, -14.4), (-7.6, -11.3),
               (-32.2, -11.4), (-32.2, -8.2), (-36.5, -8.2), (-36.4, -60.8)]
    o = [s.at(x, -y) for x, y in outline]
    # Its mark: the facade from the plaza, the frontispiece and its shield rising above the tiled roof.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '.#########.',
            '###########',
            '#..#...#..#',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '#..#...#..#',
            '###########']
    # Seen from the Plaza de Panama: the camera looks north at the facade.
    return {'o': [o + [o[0]]], 'p': p, 'v': 0, 'g': mark}
