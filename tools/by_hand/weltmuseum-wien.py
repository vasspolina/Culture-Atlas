"""Weltmuseum Wien, in the Corps de Logis of the Neue Burg, Hofburg, Vienna (planned by Carl Hasenauer from 1866,
revised by Gottfried Semper from 1869; built 1902 to 1907, interior finished 1923; the museum here since 1928).

OpenStreetMap outlines the Corps de Logis well (relation "Weltmuseum" / "Corps de Logis": the square block with its
light wells, the porch on Heldenplatz, and at its north-east end the first stretch of the Neue Burg's curved range),
but stands it all on one block 35.5 m high. Here the outline is kept and the heights are measured: Austria's open laser
survey (BEV, 1 m surface model), above the pavement of Heldenplatz. Walls to the balustrade 30.3 m; the two long side ranges
under hipped roofs with ridges at 34.8 m; the roofs of the front and back ranges rising inwards to 35.1 m; the glazed
pyramid over the Lichthof from there to 40.5 m; the porch 11 m; the square bay beside the front 30.7 m, its roof 33 m; the
curved range 30.5 m at the eaves and 33.3 m at the ridge. The surface model and basemap.at's aerial give the roof shapes.
Photographs: the Heldenplatz front straight on (the museum's press page), from the south-west beside the Burgtor
(Pexels), and from above over the Burgring (Deutschlandfunk Kultur): a front of 67 m between two corner pavilions 14 m wide
and 4 m forward, each with a pediment, and a porch of three arches. Scaled from the first: the pediments' tips at 34.5 m.
The four small light wells are in the outline only. The curved range is drawn as far as the mapped outline of the first
stretch goes, and the garden wing of the Neue Burg, which the east range runs on into, is not drawn.
`along` runs north-east along the Heldenplatz front, towards the Neue Burg; `out` runs south-east, away from the
square: the front wall stands at out = -38.3, the Burggarten side at out = 23, the Burgring side at along = -43.2.
"""

OUTLINE = [[[16.364425, 48.205278], [16.364559, 48.205165], [16.36438, 48.205146], [16.364001, 48.20513],
            [16.364125, 48.205042], [16.364315, 48.204898], [16.364199, 48.204806], [16.363801, 48.204575],
            [16.36384, 48.204547], [16.363699, 48.204465], [16.36366, 48.204488], [16.36311, 48.2049],
            [16.363112, 48.204906], [16.363081, 48.204928], [16.363223, 48.205011], [16.363256, 48.204985],
            [16.363367, 48.205051], [16.363309, 48.205096], [16.363481, 48.205198], [16.36354, 48.205154],
            [16.363652, 48.20522], [16.363617, 48.205245], [16.363757, 48.205328], [16.363898, 48.205226],
            [16.363954, 48.205265], [16.364107, 48.205255], [16.364206, 48.205255], [16.364301, 48.205262],
            [16.364425, 48.205278]],
           [[16.363446, 48.204917], [16.363414, 48.204898], [16.363448, 48.204873], [16.36348, 48.204892],
            [16.363446, 48.204917]],
           [[16.363621, 48.204737], [16.363609, 48.204721], [16.363685, 48.204662], [16.363707, 48.204675],
            [16.363621, 48.204737]],
           [[16.363982, 48.204869], [16.364002, 48.204851], [16.364062, 48.204885], [16.36404, 48.204902],
            [16.363982, 48.204869]],
           [[16.363777, 48.205131], [16.36376, 48.205121], [16.363806, 48.205087], [16.363822, 48.205097],
            [16.363777, 48.205131]]]


def draw(h):
    s = h.site(48.5, 48.2049, 16.36389)
    part = h.part
    wall = 30.3
    p = []
    # The square block, to the top of the balustrade.
    p.append(part(s.box(-43.2, 23.5, -38.3, 23.0), 0, wall))
    # The two pavilions of the Heldenplatz front, 4 m forward, each with its pediment.
    for a0, a1 in ((-42.9, -28.9), (10.3, 24.2)):
        m = (a0 + a1) / 2
        p.append(part(s.box(a0, a1, -42.2, -38.0), 0, wall + 0.5))
        p.append(s.slope(((a0, -42.2), (a0, -40.6)), ((m, -42.2), (m, -40.6)), wall + 0.5, 34.5))
        p.append(s.slope(((a1, -42.2), (a1, -40.6)), ((m, -42.2), (m, -40.6)), wall + 0.5, 34.5))
    # The pavilion at the corner of the Burgring and the Burggarten, 4 m forward on the garden side.
    p.append(part(s.box(-43.0, -28.8, 22.0, 27.0), 0, wall))
    # The long roofs over the two side ranges, front to back.
    p.append(part(s.box(-42.9, -29.0, -40.6, 26.7), wall, 34.8, 4.5, 'hipped'))
    p.append(part(s.box(10.3, 23.5, -40.6, 23.0), wall, 34.8, 4.5, 'hipped'))
    # Between them: the roofs of the front and back ranges rising inwards, the middle, and the glazed pyramid.
    p.append(s.slope(((-29.0, -37.3), (10.3, -37.3)), ((-29.0, -20.0), (10.3, -20.0)), wall, 35.1))
    p.append(part(s.box(-29.0, 10.3, -20.0, 5.5), wall, 35.1))
    p.append(s.slope(((-29.0, 22.0), (10.3, 22.0)), ((-29.0, 5.5), (10.3, 5.5)), wall, 35.1))
    p.append(part(s.box(-20.0, 1.0, -18.5, 2.5), 35.1, 40.5, 5.4, 'pyramidal'))
    # The porch of three arches before the entrance.
    p.append(part(s.box(-17.8, -0.7, -45.0, -38.3), 0, 11.0))
    # The square bay beside the front, and the first stretch of the Neue Burg's curved range.
    p.append(part(s.box(23.5, 32.0, -37.9, -27.3), 0, 33.0, 2.3, 'pyramidal'))
    outer = [(30.5, -27.3), (38.2, -18.9), (43.7, -14.1), (49.5, -10.0), (57.6, -5.2)]
    inner = [(23.5, -13.4), (33.9, -5.1), (39.6, -0.7), (45.4, 3.6), (56.7, 10.8)]
    p.append(part(s.ring([(23.5, -27.3)] + outer + inner[::-1]), 0, 30.5))
    p.append(s.slope(((23.5, -27.3), outer[0]), (inner[0], (23.6, -13.3)), 30.5, 33.3))
    for n in range(4):
        p.append(s.slope((outer[n], outer[n + 1]), (inner[n], inner[n + 1]), 30.5, 33.3))
    # Its mark: the Heldenplatz front, the two pediments, the balustraded middle and the porch of three arches.
    mark = ['.#.......#.',
            '###.....###',
            '###########',
            '#.##.#.##.#',
            '###########',
            '#.#######.#',
            '###.#.#.###',
            '###.#.#.###',
            '###########']
    # Seen from Heldenplatz, looking south-east at the front.
    return {'o': OUTLINE, 'p': p, 'v': 138, 'g': mark}
