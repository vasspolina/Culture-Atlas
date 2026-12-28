"""Hallie Ford Museum of Art, Willamette University, 700 State Street, Salem, Oregon.

A plain two-storey block on the corner of State Street: a closed white upper floor over a ground floor of glass that
stands back under it along the street. The whole building is the museum's; the tall blind block it leans on to the
east (740 State Street, a telephone company's) and the one behind it are not, and are left out.

Sources: OpenStreetMap (way 37753989) for the outline, checked on Esri's aerial and on the state's open 3 ft laser
survey (gis.dogami.oregon.gov, flown 2018 or before), which puts the walls about 1.5 m further west and is followed;
photographs of the street front and the corner (news.willamette.edu, traveloregon.com, whichmuseum.com, craftymotherfather.com).
Measured, above the pavement: roof edge 8.7 m, plant room on the roof 12.0. Estimated from a photograph
square to the front: the underside of the upper floor, 3.0, and how far the glass stands back, 2.5.
Left out: the brick planter walls and the trees in them, the name board, the windows, small plant on the roof.

`along` runs along State Street, east-south-east (bearing 110.3), from the record's pin; `out` runs away from the
street, so the front is at out -9.6.
"""


def draw(h):
    s = h.site(110.3, 44.9385, -123.034)
    B = lambda a0, a1, o0, o1, b, t: h.part(s.box(a0, a1, o0, o1), b, t)
    p = [
        B(8.8, 35.8, -7.1, 27.5, 0, 3.0),
        B(8.8, 35.8, -9.6, 27.5, 3.0, 8.7),
        B(25.5, 29.6, -0.4, 4.4, 8.7, 12.0),
    ]
    return {'o': [s.box(8.8, 35.8, -9.6, 27.5)], 'p': p, 'v': 165, 'g': [
        '...........',
        '###########',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '###########',
        '.#...#...#.',
        '.#...#...#.']}
