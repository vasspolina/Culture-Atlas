"""Mudam, Musée d'Art Moderne Grand-Duc Jean, 3 Park Dräi Eechelen, Kirchberg (I. M. Pei, 1999-2006; opened 1 July 2006).

Pei set the museum on the old walls of Fort Thüngen, so its plan is the fort's spearhead: a stone body of Magny Doré
limestone with a glass-roofed Grand Hall in the middle, a gallery wing to the northwest with a curved glass winter
garden in front of it, a gallery wing to the east, a long glass-roofed hall that runs south to the point, and a small
octagonal pavilion on the fort's bastion, reached by a glass bridge.

Sources: OpenStreetMap's outline of the museum (way 9042342, with the entrance canopy, way 824216711), which sits on
the building in Esri's aerial view; that aerial view for the places of the hall, the wings and the lanterns; Wikimedia
Commons photographs from the fort's towers looking northeast ("Drei Eicheln mit Mudammuseum.jpg", "Luxembourg, Dräi
Eechelen (05).jpg"), from the moat ("Mudam by IM Pei Luxembourg City Luxembourg.jpg"), from the Alzette valley
("MUDAM - LUXEMBOURG MODERN ART MUSEUM.jpg") and of the entrance on the north side ("MudAM.JPG").
Published: the Grand Hall's height, 33 m (to the top of its lantern). Estimated from the photographs: the stone body at
12 to 15 m, the hall's glass walls to 19 m, its pyramid to 28 m, the lantern 4.5 m square from 24 m, the winter
garden's curved glass rising from 5 to 12.5 m, the pavilion's walls 8 m and its glass pyramid to 13 m.
`e` and `n` are metres east and north of the pin (the site's frame runs east; `out` runs south).
"""


def draw(h):
    s = h.site(90)
    part = h.part

    def P(pts):
        return s.ring([(e, -n) for e, n in pts])

    def sq(e, n, half):
        return P([(e - half, n - half), (e + half, n - half), (e + half, n + half), (e - half, n + half)])

    p = []
    # The northwest gallery wing, with sawtooth skylights (drawn flat), against the fort's northwest wall.
    p.append(part(P([(-50.4, 19.0), (-50.2, 31.7), (-38.0, 32.0), (-29.2, 41.5), (-13.0, 41.7), (-13.0, 22.0),
                     (-27.7, 17.7)]), 0, 13.0))
    # The winter garden: curved glass leaning on the wing, low at its curved south edge, in four steps.
    south = [(-59.8, 9.2), (-52.3, 7.1), (-44.7, 6.3), (-37.0, 6.8), (-29.1, 8.9)]
    for lift, base, top in ((0.0, 0, 5.0), (3.5, 5.0, 8.5), (6.5, 8.5, 11.0), (9.0, 11.0, 12.5)):
        edge = [(e + lift * 0.9 if i == 0 else e, n + lift) for i, (e, n) in enumerate(south)]
        p.append(part(P(edge + [(-28.0, 18.0), (-50.4, 19.0)]), base, top))
    # The entrance block to the northeast, the tallest stone volume; its corner is the open porch under the canopy.
    p.append(part(P([(-13.0, 41.7), (1.0, 41.8), (10.3, 32.6), (19.6, 23.5), (14.0, 23.5), (14.0, 18.0), (-5.0, -1.0),
                     (-6.5, 0.0), (-6.5, 13.9), (-17.1, 25.0), (-13.0, 28.0)]), 0, 15.0))
    p.append(part(P([(1.0, 41.8), (19.4, 41.9), (19.6, 23.5), (10.3, 32.6)]), 9.5, 15.0))
    # The small glass lantern on the entrance block.
    p.append(part(sq(-0.7, 24.0, 1.8), 15.0, 20.0, 1.5, 'pyramidal'))
    # The east gallery wing, skylit, and the low terrace along its east wall.
    p.append(part(P([(-5.0, -1.0), (14.0, 18.0), (14.0, -13.2), (1.7, -27.0), (-5.0, -20.0)]), 0, 12.0))
    p.append(part(P([(14.0, 23.5), (19.6, 23.5), (20.1, -6.4), (14.0, -13.2)]), 0, 6.0))
    # The long glass-roofed hall running south to the spearhead's point.
    p.append(part(P([(-12.5, -7.6), (-5.0, -3.0), (-5.0, -20.0), (-1.2, -30.4), (-10.7, -39.5), (-11.7, -38.9)]),
                  0, 12.0, 4.0, 'gabled'))
    # The glass bridge and the octagonal pavilion with its glass pyramid.
    p.append(part(P([(1.7, -27.0), (11.2, -36.5), (8.0, -39.6), (-1.2, -30.4)]), 0, 5.0))
    p.append(part(P([(11.2, -36.5), (19.4, -36.6), (22.5, -39.5), (22.6, -47.7), (19.6, -51.1), (12.0, -51.0),
                     (8.1, -47.7), (8.0, -39.6)]), 0, 13.0, 5.0, 'pyramidal'))
    # The Grand Hall: a square set corner to the north, glass walls to 19 m and a glass pyramid to 28 m ...
    hall = [(-17.1, 25.0), (-6.5, 13.9), (-17.6, 3.3), (-28.2, 14.4)]
    p.append(part(P(hall), 0, 19.0))
    p.append(part(P(hall), 19.0, 28.0, 9.0, 'pyramidal'))
    # ... the lower glass front to the southwest, with hipped slopes, that faces the fort ...
    p.append(part(P([(-17.6, 3.3), (-6.5, 6.0), (-6.5, -1.6), (-13.2, -8.4), (-22.4, -3.1), (-29.7, 9.0),
                     (-28.2, 14.4)]), 0, 20.0, 6.0, 'hipped'))
    # ... and the square lantern on the pyramid's top, to 33 m.
    p.append(part(sq(-17.35, 14.15, 2.25), 24.0, 33.0, 1.0, 'pyramidal'))
    # The ground the museum covers, as OpenStreetMap outlines it, with the entrance canopy's corner.
    o = P([(19.4, 41.9), (19.6, 23.5), (20.1, -6.4), (1.7, -27.0), (11.2, -36.5), (19.4, -36.6), (22.5, -39.5),
           (22.6, -47.7), (19.6, -51.1), (12.0, -51.0), (8.1, -47.7), (8.0, -39.6), (-1.2, -30.4), (-10.7, -39.5),
           (-11.7, -38.9), (-12.5, -7.6), (-29.1, 8.9), (-37.0, 6.8), (-44.7, 6.3), (-52.3, 7.1), (-59.8, 9.2),
           (-50.4, 19.0), (-50.2, 31.7), (-38.0, 32.0), (-29.2, 41.5), (1.0, 41.8)])
    # Its mark: the Grand Hall's glass pyramid and square lantern rising over the low stone walls.
    mark = ['.....#.....',
            '....###....',
            '....###....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '###########']
    # Seen as from Fort Thüngen's towers: the camera looks northeast at the glass hall over the winter garden.
    return {'o': [o], 'p': p, 'v': 45, 'g': mark}
