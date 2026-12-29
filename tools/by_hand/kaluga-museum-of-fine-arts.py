"""Kaluga Museum of Fine Arts, ulitsa Lenina 104: the Bilibin (Chistokletov) town estate, early 19th century. The museum
took the main house in 1969 and holds nearly the whole estate, wings included.

Sources: OpenStreetMap ways 95615592 (the house, 2 levels), 95615605 (the west wing, 1 level) and 95615585 (the east
lodge), whose outlines are kept; two photographs of the front from the south-east (putevka.com; Flickr 9777061836);
Esri World Imagery for the roofs.

Measured: the plan. Estimated: every height. The cornice, 12 m, is scaled from the front's mapped 27.4 m in both
photographs. The roofs' rise and the wings' heights are guesses: the wings are seen only from above and at the edge of
one photograph. The house stands back in its court: two storeys, six columns on a balcony carried by the ground floor's
arcade, and a stepped attic above the cornice.

`along` runs north-east with the front (bearing 42.8) from its south corner; `out` runs towards the street.
"""


def draw(h):
    s = h.site(42.8, 54.508522, 36.256506)
    part = h.part
    house = s.ring([(0, 0), (27.4, 0), (27.3, -17.5), (-0.2, -17.4)])
    leg = s.ring([(-25.3, -18.8), (-16.8, -19.2), (-14.5, 7.9), (-20.6, 8.2), (-22.6, 8.2)])
    street = s.ring([(-22.5, 8.0), (0.1, 7.3), (0.6, 19.6), (-21.5, 20.7)])
    shed = s.ring([(-16.8, -19.2), (-7.4, -19.8), (-7.1, -12.2), (-16.5, -11.8)])
    lodge = s.ring([(27.7, 7.4), (34.0, 7.2), (34.8, 19.0), (27.8, 18.7)])
    p = [
        part(house, 0, 15.0, 3.0, 'hipped'),
        part(s.box(5.3, 22.1, -1.0, 0.2), 12.0, 13.4),       # the attic, stepped
        part(s.box(9.3, 18.1, -1.0, 0.2), 13.4, 14.1),
        part(s.box(5.3, 22.1, 0, 1.4), 4.7, 5.1),            # the balcony
        part(s.box(5.3, 22.1, 0, 1.4), 10.7, 12.0),          # the entablature
        part(leg, 0, 6.0, 1.8, 'gabled'),
        part(street, 0, 7.0, 2.4, 'hipped'),
        part(shed, 0, 4.2, 1.2, 'gabled'),
        part(lodge, 0, 6.0, 1.8, 'hipped'),
    ]
    for i in range(6):
        a = 5.9 + i * 3.12
        p.append(part(s.box(a - 0.45, a + 0.45, 0.4, 1.3), 5.1, 10.7))
    return {
        'o': [house, leg, street, shed, lodge],
        'p': p,
        'v': 313,
        'g': [
            '...#####...',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
