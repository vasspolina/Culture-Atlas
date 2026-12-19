"""Museum Barberini, Humboldtstrasse 5-6 on the Alter Markt, Potsdam: the Palais Barberini rebuilt.

The palace was built in 1771-72 to Carl von Gontard's design, after the Palazzo Barberini in Rome. Ludwig Persius planned
the two long wings towards the Havel in 1844; Friedrich August Stueler built them in 1845-49. It burned in April 1945 and
the ruin was cleared. Hilmer & Sattler und Albrecht (Thomas Albrecht) rebuilt it in 2013-16 for Hasso Plattner's
foundation, and the museum opened in 2017.

Sources: German Wikipedia "Palast Barberini" (13 axes to the street, the middle five a projecting centre in three
orders, a low roof mostly hidden behind a balustraded attic with vases; the rear wings 12 axes long and 3 wide, in the
same storeys but with no attic, under a low hipped roof); the Commons photographs "Museum Barberini, Potsdam, 2016.jpg"
(the street front from the Alter Markt) and "Potsdam Museum Barberini von der Freundschaftsinsel.jpg" (the court
between the wings, open to the river, with taller end pavilions that carry a top storey of arched windows); Baunetz
(galleries at least 5.5 m high). The plan is OpenStreetMap's outline (way 244088233), which fits the photographs:
main block 48.5 m long, centre projecting 4.8 m and the two balcony columns 1.1 m more, the wings 10.7 m wide and
the court 19.4 m wide and 37 m deep. No height is published: the cornice at 18.6 m (three storeys of about 6 m), the
attic to 20.0 m, the flanks' low roof to 20.6 m, the wings' eaves at 17.8 m and the end pavilions' at 18.8 m are estimates
from the photographs (OpenStreetMap gives 21 m for the whole).

`along` runs up Humboldtstrasse from the palace's west corner towards the Altes Rathaus (bearing 43.5); `out` runs
square to it, from the street front (out = 0) back across the court to the Havel (out = 51).
"""


def draw(h):
    s = h.site(43.5, 52.3952121, 13.0617283)
    part = h.part
    p = []
    # The main block on the street: two flanks of four axes under a low roof, and the five-axis centre with its attic,
    # which runs through the block and shows its balustrade to the court as well.
    p.append(part(s.ring([(0, 0), (14.1, 0), (14.1, 13.7), (3.4, 13.7), (3.4, 16.4), (0, 16.4)]), 0, 18.6))
    p.append(part(s.ring([(33.7, 0), (48.5, 0), (48.5, 16.4), (44.1, 16.4), (44.1, 13.7), (33.7, 13.7)]), 0, 18.6))
    p.append(part(s.box(0, 14.1, 0, 14.0), 18.6, 20.6, 2.0, 'hipped'))
    p.append(part(s.box(33.7, 48.5, 0, 14.0), 18.6, 20.6, 2.0, 'hipped'))
    p.append(part(s.box(14.1, 33.7, -4.8, 13.7), 0, 18.6))
    p.append(part(s.box(14.3, 33.5, -4.6, 13.5), 18.6, 20.0))
    # The balcony on the first floor, carried by two free-standing columns in front of the centre.
    p.append(part(s.box(21.6, 26.2, -5.9, -4.8), 0, 7.0))
    # The two wings towards the river, with no attic and a low hipped roof, each ending in a taller pavilion.
    for a0, a1 in ((3.4, 14.1), (33.5, 44.2)):
        p.append(part(s.box(a0, a1, 13.7, 41.0), 0, 19.0, 1.2, 'hipped'))
        p.append(part(s.box(a0 - 0.2, a1 + 0.1, 41.0, 51.0), 0, 19.6, 0.8, 'hipped'))
    # The ground the building stands on, as OpenStreetMap outlines it.
    ring = [(3.2, 51.0), (6.1, 51.0), (14.2, 51.0), (14.2, 41.0), (14.1, 41.0), (14.1, 38.1), (14.1, 19.8), (14.1, 13.7),
            (23.5, 13.7), (33.5, 13.7), (33.5, 19.4), (33.5, 38.1), (33.5, 41.0), (33.2, 41.0), (33.2, 51.0), (41.9, 51.0),
            (44.3, 51.0), (44.3, 40.9), (44.1, 40.9), (44.1, 16.6), (48.4, 16.6), (48.5, 16.6), (48.5, 16.4), (48.5, 0.7),
            (48.6, 0.2), (33.9, 0.2), (33.9, -2.0), (33.9, -4.2), (33.7, -4.2), (33.7, -4.8), (26.2, -4.8), (26.2, -5.9),
            (23.9, -5.9), (21.6, -5.9), (21.6, -4.8), (14.1, -4.8), (14.1, -4.3), (13.8, -4.2), (13.8, -2.2), (13.8, 0.0),
            (0.0, 0.0), (0.0, 0.7), (0.0, 15.8), (0.0, 16.4), (3.4, 16.4), (3.4, 40.9), (3.2, 40.9)]
    o = s.ring(ring)
    # Its mark: the street front, the centre's attic and vases over three storeys, the arcade at the foot.
    mark = ['...#.#.#...',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###.#.#.###',
            '###.#.#.###']
    # Seen from the Alter Markt, as in the photographs: the camera looks south-east at the street front.
    return {'o': [o], 'p': p, 'v': 133.5, 'g': mark}
