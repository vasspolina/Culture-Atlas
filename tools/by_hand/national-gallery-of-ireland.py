"""National Gallery of Ireland, Merrion Square West and Clare Street, Dublin (Dargan Wing, Francis Fowke after Charles
Lanyon, 1858 to 1864; Milltown Wing and the entrance projection, Thomas Newenham Deane, 1899 to 1903; Beit Wing,
Office of Public Works, 1962 to 1968; Millennium Wing, Benson & Forsyth, 2002; re-roofed by Heneghan Peng, 2011 to 2017).

Drawn: the two granite gallery blocks of 1864 and 1903, side by side and alike, with the three-bay entrance projection
between their ends on Merrion Square; the open court between them; the flat-roofed later ranges north of them; and the
Millennium Wing running north to its Portland stone front on Clare Street.

Sources. OpenStreetMap: relation 3101326, named for the gallery, gives the outline and its courtyard hole (both kept
here, read into this frame), and its building:parts place the Dargan block (68.5 m by 12 m deep) and the north range.
The Buildings of Ireland survey (NIAH 50100233): two storeys; the Dargan Wing has a twelve-bay south elevation with
three-bay ends; the Milltown Wing is its duplicate to the north; the entrance projection is three bays with a loggia;
slate hipped roofs with glazed upper parts. Wikimedia Commons photographs of the Merrion Square front from the
forecourt ("National Gallery of Ireland, Merrion Square Entrance Facade", "National Gallery of Ireland - Merrion
Square", "National Gallery of Ireland, Nov 2017", "National Gallery of Ireland 2006") and of the Clare Street front
("National Gallery of Ireland Millennium wing outside"); Esri World Imagery for the roofs of the northern ranges.
No height is published: the cornice (16.5 m) and the entrance projection (18.3 m) are estimated from the photographs,
scaled by the loggia's columns and the rusticated ground storey; the roofs, the north ranges (15 m) and the
Millennium Wing (19 to 21 m, from its height against the four-storey Georgian house beside it) are estimates.

The record's pin falls inside the outline, on the Beit Wing. `along` runs west-north-west from the Merrion Square
front, the Dargan Wing's south face to Leinster Lawn lying at out = 0; `out` runs north-north-east, towards Clare
Street. The frame's origin is the Dargan Wing's south-east corner.
"""


def draw(h):
    s = h.site(297.0, 53.340547, -6.252214)
    part = h.part
    p = []

    def block(a0, a1, o0, o1, top, roof=0, shape='', base=0):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The outline (OpenStreetMap relation 3101326) and its open court, in this frame.
    outer = s.ring([(0.0, 0.0), (68.5, -0.4), (69.4, 35.1), (75.1, 35.1), (75.1, 35.8), (83.1, 35.6), (89.9, 85.8),
                    (76.9, 88.0), (77.2, 97.3), (78.6, 97.2), (79.0, 100.7), (54.3, 100.0), (56.3, 51.6),
                    (0.2, 50.8), (0.6, 40.3), (0.0, 40.4), (0.1, 25.7), (-3.2, 25.6), (-3.1, 13.7), (0.0, 13.7)])
    court = s.ring([(15.0, 14.1), (47.8, 13.9), (47.7, 22.8), (15.0, 21.2)])

    # The Dargan Wing (south, on Leinster Lawn) and its duplicate, the Milltown Wing (north): two storeys of granite
    # to the cornice, under hipped slate roofs with glazed tops.
    for o0, o1 in ((0.0, 13.0), (26.3, 40.3)):
        block(0.0, 69.0, o0, o1, 16.5)
        block(0.5, 68.5, o0 + 0.5, o1 - 0.5, 20.5, 4.0, 'hipped', base=16.5)
    # Between them: the entrance halls at the east end and the rooms at the west end, round the open court.
    block(0.0, 15.0, 13.0, 26.3, 16.5)
    block(47.8, 69.0, 13.0, 26.3, 16.5)
    block(15.0, 47.8, 13.0, 14.1, 16.5)
    block(15.0, 47.8, 22.8, 26.3, 16.5)
    # The entrance projection of 1903, standing forward and above the cornice, with its low roof.
    block(-3.2, 0.0, 13.7, 25.6, 18.3)
    block(-3.2, 4.0, 13.7, 25.6, 19.3, 1.0, 'hipped', base=18.3)
    # North of the Milltown Wing: the plain flat-roofed range to Merrion Square, and the Beit Wing behind.
    block(0.0, 56.3, 40.3, 51.0, 15.0)
    block(56.3, 69.4, 40.3, 51.6, 15.0)
    p.append(part(s.ring([(69.4, 35.1), (83.1, 35.6), (85.3, 51.6), (69.4, 51.6)]), 0, 15.0))
    # The Millennium Wing: the southern hall with its glazed atrium strip on the west, and the block on Clare Street
    # with its stone screen and the higher box set back above it.
    block(56.3, 70.0, 51.6, 86.0, 19.0)
    p.append(part(s.ring([(70.0, 51.6), (85.3, 51.6), (89.9, 85.8), (70.0, 86.0)]), 0, 17.5))
    p.append(part(s.ring([(70.0, 53.0), (84.0, 53.0), (88.0, 84.0), (70.0, 84.0)]), 17.5, 19.5, 2.0, 'gabled'))
    p.append(part(s.ring([(56.1, 86.0), (89.9, 85.8), (77.0, 88.0), (77.2, 97.3), (78.6, 97.2), (79.0, 100.7),
                          (54.3, 100.0)]), 0, 20.0))
    block(58.0, 75.0, 86.0, 95.0, 22.0, base=20.0)

    # Its mark: the Merrion Square front, the raised entrance with its oculi and loggia between the two wing ends.
    mark = ['...#####...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###.#.#.###',
            '###.#.#.###',
            '###########']
    # Seen from the forecourt's south-east corner, the front with the long side to Leinster Lawn on the left.
    return {'o': [outer, court], 'p': p, 'v': 315, 'g': mark}
