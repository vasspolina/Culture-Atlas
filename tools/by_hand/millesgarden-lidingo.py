"""Millesgarden, Lidingo: the sculptor's house and studio (Karl M. Bengtson, 1908, enlarged later with Evert Milles), the
art hall by Johan Celsing (1999), Anne's House, and the figures on tall columns over the lower terrace.

Plan: OpenStreetMap's outlines. The roofs' lines and the columns' places are read off an aerial view, the columns' heights
off their shadows in it. No published heights were found: all are estimates from photographs of the house from the
south-west and of the art hall's corner. Left out: the villa with the cafe by the road, the pergolas and low sculptures.
`along` runs north and `out` east from the terrace, turned 6.5 degrees for the house and 40 for the art hall.
"""


def draw(h):
    lat, lon = 59.3586, 18.1214
    g, s, k = h.site(0, lat, lon), h.site(6.5, lat, lon), h.site(40, lat, lon)
    b, part = s.box, h.part
    p = [
        # The house: a steep gable to the south, and the studio tower at the back of its ridge.
        part(b(69.2, 84.0, -54.3, -41.1), 0, 10.4, 5.6, 'gabled'),
        part(b(76.6, 81.8, -50.2, -45.0), 0, 13.4),
        part(b(76.2, 82.2, -50.6, -44.6), 13.4, 15.6, 2.2, 'pyramidal'),
        # The great studio with its arched windows, and the gallery wing on the west.
        part(b(75.6, 90.5, -65.5, -44.5), 0, 9.4, 4.4, 'gabled'),
        part(b(53.9, 85.1, -78.0, -69.0), 0, 7.2, 3.0, 'hipped'),
        part(b(76.4, 85.1, -73.5, -65.5), 0, 7.0, 2.8, 'gabled'),
        # The low ranges round the eastern court.
        part(b(85.0, 94.8, -45.0, -38.6), 0, 5.0, 2.0, 'gabled'),
        part(b(89.8, 95.2, -40.0, -26.6), 0, 5.0, 2.0, 'gabled'),
        part(s.ring([(95.2, -26.3), (78.5, -15.3), (75.3, -19.5), (89.8, -27.8)]), 0, 5.0, 2.0, 'gabled'),
        # Anne's House.
        part(g.ring([(21.9, 60.4), (39.3, 42.3), (45.5, 48.3), (28.1, 66.4)]), 0, 4.7, 1.6, 'gabled'),
        # The art hall: walls, then the broad thin roof that reaches out over the columns on the terrace.
        part(k.ring([(11.2, 37.6), (63.2, 37.6), (63.2, 50.0), (56.4, 50.0), (56.4, 54.6), (30.3, 54.6), (30.3, 50.0), (11.2, 50.0)]), 0, 4.3),
        part(k.ring([(8.0, 33.0), (44.7, 33.0), (44.7, 36.6), (63.8, 36.6), (63.8, 50.2), (8.0, 50.2)]), 4.3, 5.0),
    ]
    # Its rooflights stand in a row of boxes across the roof.
    for i in range(12):
        p.append(part(k.box(12.0 + 4.3 * i, 13.7 + 4.3 * i, 38.0, 49.6), 5.0, 6.3))
    for i in range(8):
        p.append(part(k.circle(11.0 + 5.4 * i, 33.9, 0.35, 8), 0, 3.4))
    # The bronze figures on their columns: foot east and north of the terrace's middle, height.
    for e, n, t in ((20.8, -19.2, 12.6), (-10.6, 2.8, 8.8), (-13.2, 12.5, 6.4), (-5.1, 11.5, 6.0), (-19.4, 8.8, 7.6),
                    (-22.2, 16.9, 5.4), (-2.5, 2.2, 5.0), (5.5, 4.0, 4.4), (-30.8, 17.6, 4.6)):
        p.append(part(g.circle(n, e, 0.45, 8), 0, round(t * 0.7, 1)))
        p.append(part(g.box(n - 0.3, n + 0.3, e - 0.75, e + 0.75), round(t * 0.7, 1), t))
    house = s.ring([(53.7, -69.0), (53.7, -78.2), (85.2, -78.0), (85.2, -65.5), (90.5, -65.5), (90.8, -45.1), (94.8, -45.0), (95.2, -26.3),
                    (78.5, -15.3), (75.3, -19.5), (89.8, -27.8), (89.8, -38.6), (85.0, -38.6), (84.0, -41.1), (69.2, -41.1),
                    (69.2, -54.3), (75.6, -54.3), (75.6, -65.5), (76.2, -69.0)])
    hall = k.ring([(8.0, 33.0), (44.7, 33.0), (44.7, 36.6), (63.8, 36.6), (63.8, 50.2), (56.4, 50.2), (56.4, 54.6), (30.3, 54.6), (30.3, 50.2), (8.0, 50.2)])
    # A winged bronze leaping from the top of its column.
    mark = ['##.......#.',
            '.##....###.',
            '..########.',
            '...#####...',
            '....###....',
            '...##......',
            '..####.....',
            '...##......',
            '...##......',
            '...##......',
            '..####.....']
    return {'o': [house, hall, p[9][0][0]], 'p': p, 'v': 25, 'g': mark}
