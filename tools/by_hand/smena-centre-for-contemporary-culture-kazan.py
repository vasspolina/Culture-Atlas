"""Smena Centre for Contemporary Culture, Kazan: ulitsa Burkhana Shakhidi 7, on the corner of ulitsa Chernyshevskogo,
across the square from the railway station.

The record is an organisation (a bookshop, gallery and lecture hall, opened 2013); by the organisation rule it is drawn
as the building it occupies. Smena started on the upper floor of this building above a car wash; after the owner's
renovation of 2015 to 2017 it took the ground floor too (bookshop, cafe) and in 2023 the attic (the Prometheus
archive), so it now fills the whole house (RBC Style, May 2025; Business Online, 2016; OpenStreetMap names the
building's bookshop and museum nodes "Smena"). The building is a red-brick stables of the early twentieth century,
hay stored upstairs, later a warehouse; architect not published.

Sources: the OpenStreetMap outline (way 360451686, two levels) and one photograph, Wikimedia Commons "Kazan Burhan
Shahidi str 7 House 2024-07-19 2748.jpg", taken from the street corner to the south-west: the long front on ulitsa
Chernyshevskogo with arched windows on both floors and white string courses, a band of attic windows between brick
piers under the eaves, a low-pitched hipped roof in green metal, and the plainer short end on ulitsa Burkhana Shakhidi
at the same height. Interior press photographs (RBC Style) show the brick walls and timber beams only.

Published: nothing in metres. From the outline: the main block 52.5 by 12 m, and a short wing 9 by 4 m on the
south-east side at the Burkhana Shakhidi end, which in the photograph carries the end wall at full height. Estimated
from the photograph: two brick storeys to the upper string course at about 9 m, the attic band to the eaves at 11 m,
the roof rising about 2.5 m to 13.5 m.

`along` runs north-east (bearing 41.5) along ulitsa Chernyshevskogo, from the west corner of the outline at the
Burkhana Shakhidi end (along 0) to the north-east end (along 52.5); `out` runs south-east into the yard, the street
front at out = 0. The pin (rounded) stands about 15 m south of the building.
"""

EAVE = 11.0
TOP = 13.5


def draw(h):
    s = h.site(41.5, 55.7881923, 49.1033475)
    outline = s.ring([(0.0, 0.0), (-1.0, 16.3), (8.3, 16.4), (9.4, 15.2), (9.4, 12.0), (45.7, 12.1),
                      (52.3, 12.1), (52.5, 0.2), (21.4, -0.2)])
    parts = [
        # the main block: two brick storeys and the attic band, with its low hipped roof
        h.part(s.box(0, 52.5, 0, 12.1), 0, TOP, TOP - EAVE, 'hipped'),
        # the short wing at the Burkhana Shakhidi end, carrying the end wall at the same height
        h.part(s.ring([(-1.0, 16.3), (8.3, 16.4), (9.4, 15.2), (9.4, 11.6), (-0.4, 11.6)]), 0, EAVE),
        h.part(s.box(-0.7, 9.0, 11.6, 16.2), EAVE, EAVE + 1.5, 1.5, 'hipped'),
    ]
    mark = [
        '...........',
        '...........',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '##.##.##.##',
        '##.##.##.##',
        '###########',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': [outline], 'p': parts, 'v': 85, 'g': mark}
