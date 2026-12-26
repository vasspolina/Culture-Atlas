"""Museu de Belles Arts de València: the former college of San Pío V on the bank of the Turia, with the blue-tiled dome of
its church, two towers on the river front, and the new galleries behind.

The city's heritage sheet (valencia.es, 5.01 Museo de Bellas Artes) names Gómez Ferrer and Portaceli for the
enlargements made since 1990. The plan is OpenStreetMap's outline and parts; the dome, the skylight roofs and the big
top-lit hall were placed from Esri's aerial photograph. No height is published in what I read: all are estimates scaled
from the width of the towers (8 m) and of the dome in photographs from the river, the Trinitat bridge and the Vivers
garden (Wikimedia Commons). The backs of the new galleries were seen only from above, so their heights are guesses. A
small arcaded lookout on the old roofs is left out: its place could not be fixed.
`along` runs with the river front from west to east (bearing 118), `out` runs towards the river.
"""


def draw(h):
    s = h.site(118, 39.4792, -0.3710)
    b, part = s.box, h.part

    def octagon(r):
        k = r * 0.4142
        return s.ring([(-2.8 + x, 9.4 + y) for x, y in ((-r, -k), (-k, -r), (k, -r), (r, -k), (r, k), (k, r), (-k, r), (-r, k))])

    p = [
        # The church: the tiled octagon, the drum, the blue dome and its lantern.
        part(octagon(13.6), 0, 13.0, 2.4, 'hipped'),
        part(octagon(9.2), 11.0, 16.0),
        part(octagon(9.8), 16.0, 25.0, 9.0, 'dome'),
        part(octagon(2.2), 24.6, 31.4),
        part(octagon(2.6), 31.4, 34.0, 2.6, 'dome'),
        part(octagon(0.3), 34.0, 38.0),
        # Its stone front, with the curved gable, between the dome and the west tower.
        part(b(-7.6, 2.6, 20.5, 24.0), 0, 10.6),
        part(b(-5.8, 0.8, 22.4, 24.0), 10.6, 13.0),
        part(b(-3.8, -1.2, 22.4, 24.0), 13.0, 14.8),
        # The two towers: cornice and parapet.
        part(b(2.8, 10.9, 23.2, 31.2), 0, 19.6),
        part(b(2.2, 11.5, 22.6, 31.8), 19.6, 20.3),
        part(b(3.2, 10.5, 23.6, 30.8), 20.3, 21.8),
        part(b(37.3, 45.0, 24.7, 32.8), 0, 19.6),
        part(b(36.7, 45.6, 24.1, 33.4), 19.6, 20.3),
        part(b(37.7, 44.6, 25.1, 32.4), 20.3, 21.8),
        # The river front between them, then the wings round the palm court.
        part(b(10.9, 37.3, 27.6, 31.4), 0, 11.8),
        part(b(10.9, 37.3, 30.8, 31.4), 11.8, 13.0),
        part(b(10.4, 37.6, 20.4, 28.0), 0, 13.6, 2.0, 'gabled'),
        part(b(10.4, 15.3, -2.0, 24.0), 0, 13.4, 1.6, 'gabled'),
        part(b(33.2, 45.0, -15.8, 24.7), 0, 14.4, 2.6, 'gabled'),
        part(b(10.8, 38.4, -9.6, 2.4), 0, 14.4, 2.6, 'gabled'),
        # The old front range along the road, west of the church.
        part(s.ring([(-43.4, 17.7), (-39.8, 7.7), (-22.6, 12.3), (-14.0, 15.4), (-8.3, 22.6), (-10.1, 27.3), (-17.1, 25.3)]), 0, 9.6, 1.6, 'hipped'),
        # The small court of the enlargement, with its red terrace.
        part(b(3.0, 14.5, -24.0, -4.4), 0, 9.0),
        part(b(24.6, 28.6, -24.0, -9.6), 0, 9.0),
        part(b(14.5, 24.6, -24.0, -19.8), 0, 9.0),
        part(b(14.5, 24.6, -12.7, -9.6), 0, 9.0),
        part(b(28.6, 38.3, -23.8, -9.4), 0, 10.2),
        # The top-lit hall, running back from the church.
        part(b(-7.8, 3.0, -70.2, -4.6), 0, 9.6),
        part(b(-6.8, 2.0, -69.0, -20.0), 9.6, 10.8, 1.2, 'gabled'),
        # The two galleries with blue roofs beside it, their low links and the round end.
        part(b(-26.4, -15.5, -44.8, -3.0), 0, 8.6),
        part(b(-25.8, -16.1, -44.2, -9.0), 8.6, 10.6, 2.0, 'mansard'),
        part(b(-43.0, -32.0, -24.6, -3.2), 0, 8.0),
        part(b(-42.4, -32.6, -24.0, -8.0), 8.0, 10.0, 2.0, 'mansard'),
        part(b(-32.0, -26.4, -16.8, -3.0), 0, 5.6),
        part(b(-43.2, -7.8, -3.2, 3.4), 0, 5.0),
        part(b(-15.5, -7.8, -38.9, -9.4), 0, 5.0),
        part(s.ring([(-43.0, 3.2), (-60.2, 3.0), (-62.0, -1.6), (-62.0, -6.4), (-60.3, -11.0), (-57.3, -14.7), (-53.7, -16.9), (-49.6, -17.9), (-49.2, -11.1), (-43.0, -11.2)]), 0, 5.4),
        # The north galleries: a low block carrying rows of blue hipped skylights.
        part(b(3.0, 44.7, -69.8, -24.0), 0, 7.6),
        part(b(3.1, 44.9, -82.2, -69.8), 0, 7.6),
    ]
    for o in (-68.6, -60.2, -51.8, -43.4, -35.0):
        p.append(part(b(8.6, 20.0, o, o + 7.4), 7.6, 9.8, 2.2, 'mansard'))
    for a, w, rows in ((21.6, 7.6, (-68.6, -51.8, -35.0)), (34.6, 7.4, (-68.6, -51.8, -35.0))):
        for o in rows:
            p.append(part(b(a, a + w, o, o + 7.4), 7.6, 9.8, 2.2, 'mansard'))
    outline = s.ring([(3.0, -82.3), (44.9, -82.1), (44.9, 32.8), (2.8, 31.2), (2.6, 24.0), (-8.3, 23.6), (-10.1, 27.3), (-17.1, 25.3),
                      (-43.4, 17.7), (-39.8, 7.7), (-22.6, 12.3), (-23.0, 3.7), (-60.2, 3.0), (-62.2, -4.2), (-60.3, -11.0), (-55.4, -16.1),
                      (-49.6, -17.9), (-49.2, -11.1), (-43.0, -11.2), (-42.9, -24.7), (-32.0, -24.6), (-32.0, -19.2), (-26.5, -19.2),
                      (-26.3, -44.9), (-15.4, -44.8), (-15.5, -39.0), (-7.8, -38.9), (-7.6, -70.2), (3.0, -70.2)])
    # The dome and its lantern beside the two towers.
    mark = ['..#........',
            '..#........',
            '.###.......',
            '#####.##.##',
            '#####.##.##',
            '.###..##.##',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 28, 'g': mark}
