"""Museo de Bellas Artes, Seville: the former convent of La Merced Calzada, three cloisters and a church behind the long front on the
Plaza del Museo, whose raised centre holds the stone portal under a curved gable.

The outline and courts are OpenStreetMap's; every roof was placed on the Spanish national aerial photograph (IGN, PNOA),
which shows the nave, the hipped roof over the church's crossing (there is no dome outside), the staircase block, the
galleries with glazed ridges and the flat roofs round the small court. No height is published in the sources used: the
front (12.9 m to the cornice, 15.9 m to the top of the gable) and the chapel wing (11.4 m) were scaled from photographs
on Wikimedia Commons (Fachada Museo.jpg, Capilla del Museo (Sevilla).jpg) and could be a metre or two out; the heights of
the church, the cloisters and the ranges behind are estimates from the storeys seen in cloister photographs and the
length of the shadows. The garden at the south corner is left open.
Points are written (east, north) in metres from the anchor.
"""


def draw(h):
    s = h.site(0, 37.39265415, -6.000126118)
    part = h.part
    r = lambda pts: s.ring([(n, e) for e, n in pts])
    p = [
        # The church of the convent: its nave, the north arm, and the great hipped roof over the crossing.
        part(r([(-40.4, -0.5), (-13.5, 18.1), (-5.6, 5.6), (-33.0, -10.7)]), 0, 17, 4, 'hipped'),
        part(r([(-14.4, 22.7), (-1.6, 32.3), (3.2, 28.6), (-0.9, 16.7), (-10.2, 16.7)]), 0, 13.4),
        part(r([(-13.7, 23.0), (-1.6, 32.0), (1.9, 28.6), (-10.7, 19.3)]), 13.4, 15.6, 2.0, 'gabled'),
        part(r([(-12.1, 18.6), (1.9, 28.6), (13.0, 16.7), (-0.9, 2.6)]), 0, 15.2),
        part(r([(-12.8, 18.6), (1.9, 29.3), (13.8, 16.7), (-0.9, 1.9)]), 15.2, 20, 4.6, 'pyramidal'),
        # The chapel wing on the north corner of the square.
        part(r([(5.1, 41.8), (-1.6, 32.7), (1.4, 29.0), (5.1, 31.1), (13.9, 18.6), (19.0, 18.6), (18.1, 23.7)]), 0, 11.4),
        part(r([(5.3, 41.2), (18.1, 23.5), (13.7, 18.8), (0.0, 33.4)]), 11.4, 13.2, 1.6, 'gabled'),
        # The gallery wing between the chapel and the main front.
        part(r([(13.0, 18.6), (30.9, 31.3), (33.1, 15.8), (4.6, 0.0), (-0.9, 2.6)]), 0, 11.6),
        part(r([(4.2, 8.2), (30.9, 31.0), (32.9, 16.0), (4.8, 0.3)]), 11.6, 14.0, 2.2, 'gabled'),
        # The main front, its long hipped roof, and the raised centre with the stone portal and curved gable.
        part(r([(26.0, 0.9), (35.7, 4.8), (44.1, -35.3), (37.4, -37.0)]), 0, 12.9),
        part(r([(26.0, 1.1), (36.2, 5.2), (44.6, -35.7), (37.2, -37.1)]), 12.9, 15.2, 2.2, 'hipped'),
        part(r([(34.0, 2.6), (36.2, 3.2), (39.4, -11.5), (37.1, -12.1)]), 0, 13.9),
        part(r([(35.8, -1.7), (37.1, -1.4), (38.2, -6.3), (36.9, -6.6)]), 13.9, 15.0),
        part(r([(36.0, -2.7), (37.3, -2.4), (38.0, -5.4), (36.7, -5.7)]), 15.0, 15.9),
        part(r([(37.0, -2.2), (37.7, -2.0), (38.4, -5.8), (37.7, -6.0)]), 0, 9.0),
        # Flat roofs round the little covered court behind the front.
        part(r([(19.0, 5.6), (33.1, 15.8), (35.9, 4.6), (24.6, 0.9)]), 0, 9.6),
        part(r([(24.6, 0.9), (27.1, 0.9), (33.4, -26.5), (29.7, -27.9)]), 0, 9.6),
        part(r([(17.9, -26.5), (29.2, -21.4), (32.5, -25.5), (21.5, -32.0)]), 0, 9.6),
        part(r([(10.7, -17.2), (12.3, -14.9), (24.3, -7.6), (26.5, -9.3), (25.8, -10.7)]), 0, 8.0),
        # The corner pavilion at the south end of the front.
        part(r([(21.2, -33.0), (30.8, -26.2), (38.3, -37.1), (28.3, -42.7)]), 0, 15.4, 3, 'hipped'),
        # The range between the large cloister and the box court.
        part(r([(-7.0, -1.7), (-0.5, 2.6), (13.5, -14.1), (10.7, -17.2), (4.5, -17.9)]), 0, 11.0),
        part(r([(-5.6, -1.5), (0.6, 2.2), (11.7, -16.0), (5.4, -17.1)]), 11.0, 13.0, 1.8, 'gabled'),
        # The other three sides of the large cloister.
        part(r([(-32.9, -12.6), (-5.6, 5.6), (-3.2, 0.9), (-7.0, -1.7), (-24.1, -15.3)]), 0, 10.8),
        part(r([(-32.9, -12.6), (-24.1, -15.3), (-12.5, -31.6), (-14.4, -38.5)]), 0, 12.4, 1.8, 'gabled'),
        part(r([(-14.4, -38.5), (-12.5, -31.6), (4.5, -17.9), (10.7, -17.2), (3.9, -24.3)]), 0, 10.8),
        # The great staircase under its own hipped roof, and the gallery beside it.
        part(r([(3.7, -24.1), (12.1, -17.9), (18.1, -26.7), (7.4, -33.4)]), 0, 16.0, 3, 'hipped'),
        part(r([(-14.4, -38.5), (3.7, -24.3), (7.4, -33.2), (-8.2, -46.4)]), 0, 13.8, 2.4, 'gabled'),
        # The southern cloister.
        part(r([(-4.2, -43.5), (7.4, -33.2), (17.9, -26.7), (16.2, -32.0), (2.2, -43.1)]), 0, 10.4),
        part(r([(16.2, -32.0), (17.9, -26.7), (28.3, -42.5), (23.1, -41.4)]), 0, 10.4),
        part(r([(23.1, -41.4), (28.3, -42.5), (8.4, -56.6), (8.6, -51.3)]), 0, 10.4),
        part(r([(-4.2, -43.5), (2.2, -43.1), (8.6, -51.3), (8.4, -56.6)]), 0, 10.4),
        part(r([(-8.2, -46.4), (-4.2, -43.5), (8.4, -56.6), (4.2, -62.3)]), 0, 12.6, 1.8, 'gabled'),
        # The long south gallery with its glazed roof.
        part(r([(8.4, -56.6), (37.6, -37.1), (41.8, -43.2), (12.5, -64.3)]), 0, 14.0, 2.6, 'hipped'),
    ]
    outline = r([(27.6, -75.7), (23.8, -80.3), (8.9, -59.1), (4.2, -62.3), (-32.9, -12.6), (-31.7, -11.7), (-39.2, -0.1), (-10.9, 19.0),
                 (-13.5, 22.9), (-2.3, 30.3), (-2.8, 30.9), (5.5, 42.7), (18.3, 23.1), (30.9, 31.4), (37.9, -3.7), (45.2, -40.5),
                 (41.0, -41.8), (42.3, -43.8), (18.0, -60.6)])
    # The portal: the curved gable over the niche and the arched door, the wings either side.
    mark = ['.....#.....',
            '....###....',
            '.#.#####.#.',
            '###########',
            '#.###.###.#',
            '#.##...##.#',
            '###########',
            '#.###.###.#',
            '#.##...##.#',
            '####...####']
    return {'o': [outline], 'p': p, 'v': 258, 'g': mark}
