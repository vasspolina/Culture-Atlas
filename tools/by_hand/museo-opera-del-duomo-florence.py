"""Museo dell'Opera del Duomo, Piazza del Duomo 9, Florence (workshop and offices of the cathedral works from the 15th
century; the former Teatro degli Intrepidi taken in and the whole remade by Natalini Architetti with Guicciardini and
Magni, opened 2015).

It stands behind the apse of the cathedral, about 150 m from the record's pin. Plan: OpenStreetMap's outline of the museum
(way 456578419); inside it the ranges, the long hall with its glazed ridge, the glass-roofed courts and the skylights are
placed from the straight-down aerial (Esri World Imagery); the strip along the hall's north-west side is an open yard and
is left empty. Heights are estimated: the yellow front, about 13 m to the eaves, from the people in the photograph of it
("Dommuseum Florenz (Museo dell'Opera del Duomo).jpg", Wikimedia Commons); the hall, which holds the full-size model of
the old cathedral front, and the lower ranges by their look in the aerial alone. The narrow house at the front's north end
is inside the mapped outline and is kept. `along` is north and `out` is east, in metres from 43.77305, 11.2577.
"""


def draw(h):
    s = h.site(0, 43.77305, 11.2577)
    p = []
    ring = s.ring

    def block(pts, base, top, roof=0, shape=''):
        p.append([[ring(pts)], base, top, roof, shape, None, 0])

    # The common body between the front and the hall.
    block([(-4.3, 19.4), (-8.6, 26.7), (10.0, 39.0), (24.4, 39.6), (47.5, 6.0), (42.1, 1.6), (36.0, -5.3), (24.0, 12.0)], 0, 10.5)
    # The yellow front, bent to the curve of the piazza, three storeys with tiled roofs.
    block([(-8.3, 8.4), (18.8, 1.7), (22.0, 12.5), (-4.3, 19.4)], 0, 15.6, 2.4, 'gabled')
    block([(18.8, 1.7), (22.7, 0.2), (27.6, -4.1), (34.5, 4.0), (22.0, 12.5)], 0, 15.4, 2.2, 'hipped')
    block([(27.6, -4.1), (32.9, -8.7), (42.1, 1.6), (34.5, 4.0)], 0, 17.0, 1.6, 'hipped')
    # The long hall (the old theatre): one wide roof, glazed along its ridge.
    block([(66.8, 22.0), (45.3, 51.7), (24.4, 39.6), (47.5, 6.0)], 0, 22.0, 5.0, 'gabled')
    # The wing across its south-east end, and the lower annex behind.
    block([(45.3, 51.7), (47.0, 63.0), (40.5, 60.5), (20.6, 46.2), (24.4, 39.6)], 0, 17.0, 2.5, 'gabled')
    block([(52.0, 48.1), (59.2, 53.4), (49.0, 68.4), (46.5, 63.5), (45.3, 51.7)], 0, 13.0)
    # The terraced range on the south-east, with two box skylights.
    block([(29.0, 51.9), (24.7, 59.4), (5.2, 47.0), (10.0, 39.0), (20.6, 46.2)], 0, 9.0)
    block([(26.0, 52.5), (23.6, 56.2), (18.6, 52.8), (21.0, 49.2)], 9.0, 11.2)
    block([(16.8, 46.4), (14.4, 50.1), (9.6, 46.9), (12.0, 43.2)], 9.0, 11.2)
    # The glass roofs over the courts behind the front.
    block([(28.0, 18.5), (24.0, 24.5), (17.5, 20.5), (21.5, 14.5)], 10.5, 13.5, 2.0, 'hipped')
    block([(20.8, 28.2), (14.8, 37.0), (7.5, 32.5), (13.5, 23.5)], 10.5, 14.5)
    block([(20.0, 28.4), (14.6, 36.2), (8.6, 32.3), (14.0, 24.5)], 14.5, 17.0, 2.5, 'gabled')
    block([(12.5, 23.0), (6.5, 32.5), (-7.0, 26.0), (-1.5, 17.5)], 10.5, 12.5)

    o = [(29.0, 51.9), (24.7, 59.4), (5.2, 47.0), (10.0, 39.0), (-8.6, 26.7), (-4.3, 19.4), (-8.3, 8.4), (18.8, 1.7),
         (22.7, 0.2), (32.9, -8.7), (42.1, 1.6), (47.5, 6.0), (66.8, 22.0), (47.0, 49.5), (52.0, 48.1), (59.2, 53.4),
         (49.0, 68.4)]
    # Its mark: the front, two rows of shuttered windows over the row of arches, Cosimo's bust above the door.
    mark = ['###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####',
            '###########',
            '#.##...##.#',
            '#..#...#..#',
            '#..#...#..#']
    # Seen from the piazza, from the west.
    return {'o': [ring(o)], 'p': p, 'v': 75, 'g': mark}
