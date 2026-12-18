"""Weltmuseum Wien, in the Corps de Logis of the Neue Burg, Hofburg, Vienna (planned by Carl Hasenauer from 1866,
revised by Gottfried Semper from 1869; built 1902 to 1907, interior finished 1923; the museum here since 1928).

OpenStreetMap outlines the Corps de Logis well (relation "Weltmuseum" / "Corps de Logis": the square block with its
light wells, the porch on Heldenplatz, and at its north-east end the first stretch of the Neue Burg's curved range),
but stands it all on one block 35.5 m high. Here the outline is kept and the block rebuilt from photographs: the
Heldenplatz front head-on (Wikimedia Commons, "Weltmuseum Wien.jpg" and "Weltmuseum, Wien 1.jpg") and from above
(the Burghauptmannschaft's balloon photograph of the Corps de Logis, 2006). The front is 67 m long between two corner
pavilions with pediments, the middle recessed behind a balustrade, a one-storey porch of three arches before it;
behind the balustrade a tall dark roof with a raised glazed middle (over the Lichthof) and a small pyramidal lantern.
Measured from the outline: front 67 m, depth 61 m, pavilions 14 m wide and 4 m forward, porch 17 by 6.6 m.
Measured from the head-on photographs at the front's 67 m: balustrade 26.3 m, pavilion cornice 27 m, pediments 30 m,
porch 9 m (OpenStreetMap also gives 9). OpenStreetMap's 35.5 m (roof) and 41 m (lantern) set the roof heights.
Estimated: the roof's shape and the size of the glazed middle and lantern (balloon photo only); the pavilion at the
Burggarten corner (no photograph of that side seen), drawn at the cornice; the curved range of the Neue Burg at 25 m, flat (its roof left off).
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
    p = []
    # The square block, to the top of the balustrade.
    p.append(part(s.box(-43.2, 23.5, -38.3, 23.0), 0, 26.3))
    # The two pavilions of the Heldenplatz front, 4 m forward, each under a pediment whose roof runs back.
    for a0, a1 in ((-42.9, -28.9), (10.3, 24.2)):
        p.append(part(s.box(a0, a1, -42.2, -22.0), 0, 27.0))
        p.append(part(s.box(a0, a1, -42.2, -22.0), 27.0, 30.0, 3.0, 'gabled'))
    # The pavilion at the corner of the Burgring and the Burggarten, 4 m forward on the garden side.
    p.append(part(s.box(-43.0, -28.8, 8.0, 27.0), 0, 27.0))
    # The porch of three arches before the entrance.
    p.append(part(s.box(-17.8, -0.7, -45.0, -38.3), 0, 9.0))
    # The roof behind the balustrade, its raised glazed middle over the Lichthof, and the lantern.
    p.append(part(s.box(-41.5, 22.0, -36.5, 21.5), 26.3, 33.5, 7.2, 'mansard'))
    p.append(part(s.box(-21.0, 2.5, -18.0, 6.0), 33.5, 36.5, 3.0, 'hipped'))
    p.append(part(s.box(-12.8, -5.8, -9.5, -2.5), 36.5, 41.0, 2.5, 'pyramidal'))
    # The first stretch of the Neue Burg's curved range, where it meets the Corps de Logis.
    wing = s.ring([(23.5, -42.2), (24.2, -42.2), (24.5, -26.8), (30.5, -27.3), (38.2, -18.9), (43.7, -14.1),
                   (49.5, -10.0), (57.6, -5.2), (56.7, 10.8), (45.4, 3.6), (23.1, -13.7)])
    p.append(part(wing, 0, 25.0))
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
