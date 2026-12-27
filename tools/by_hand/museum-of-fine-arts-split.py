"""The Museum of Fine Arts, Split: the old city hospital behind the north wall of Diocletian's Palace, converted and
extended for the gallery by the architect Vinko Peračić.

Four two-storey ranges under tiled roofs round an arcaded court, a broad front block on the street with three arches at
the door, short wings at the corners, and on the north the flat white boxes of the new part.

Measured: the outline and the court from OpenStreetMap; the ranges, roofs and new boxes from the Croatian state orthophoto
of 2021-22, set against that outline. Seen in photographs: the street front from two sides and the court (Flickr).
Estimated: every height, from the people and storeys in the photographs. The new part is known from above only, so its
heights are the least sure.

`along` runs with the street front from west to east; `out` runs south, towards the palace. The origin is the pin.
"""


def draw(h):
    s = h.site(102.5, 43.5099793, 16.440232)
    part = h.part
    E, R = 9.2, 12.0
    p = [
        # The front block on the street.
        part(s.box(-10.9, 10.2, 17.6, 28.6), 0, 13.4, 3.3, 'hipped'),
        # The ranges round the court.
        part(s.box(-18.0, -7.5, -14.0, 22.0), 0, R, R - E, 'hipped'),
        part(s.box(7.1, 17.9, -16.0, 18.0), 0, R, R - E, 'hipped'),
        part(s.box(-17.0, 17.0, -8.0, 3.8), 0, R, R - E, 'hipped'),
        # The wings at the four corners.
        part(s.box(-25.7, -11.0, 14.0, 22.0), 0, R - 0.5, R - 0.5 - E, 'hipped'),
        part(s.box(11.0, 24.2, 10.2, 18.0), 0, R - 0.5, R - 0.5 - E, 'hipped'),
        part(s.box(-25.7, -11.0, -14.6, -6.6), 0, R - 0.5, R - 0.5 - E, 'hipped'),
        part(s.box(11.0, 24.3, -15.8, -7.5), 0, R - 0.5, R - 0.5 - E, 'hipped'),
        # The clock over the court, and its bell.
        part(s.box(-0.5, 1.3, 2.4, 4.0), 0, 12.0),
        part(s.box(0.1, 0.7, 2.9, 3.5), 12.0, 13.2, 0.5, 'pyramidal'),
        # The new part: three boxes in a row on the north, and the one that joins them to the old house.
        part(s.box(-18.3, -10.8, -22.0, -14.6), 0, 9.0),
        part(s.box(-10.8, 9.8, -23.0, -15.8), 0, 10.6),
        part(s.box(9.8, 18.2, -21.8, -14.8), 0, 9.0),
        part(s.box(-9.4, 8.8, -15.8, -14.0), 0, 8.6),
        part(s.box(-9.4, 8.8, -14.0, -7.8), 0, 10.2),
        # The steps at the door.
        part(s.box(-3.4, 3.2, 28.6, 29.2), 0, 0.3),
    ]
    # The low divisions across the middle box.
    for a in (-3.9, 2.9):
        p.append(part(s.box(a - 0.15, a + 0.15, -23.0, -15.8), 10.6, 10.9))
    outline = s.ring([(-25.8, 22.0), (-10.9, 22.0), (-10.9, 28.6), (10.2, 28.6), (10.2, 18.0), (24.2, 18.0), (24.2, 10.2), (17.9, 10.2),
                      (17.9, -7.5), (24.3, -7.5), (24.3, -15.8), (18.2, -15.8), (18.2, -21.8), (9.8, -23.0), (-10.8, -23.0), (-18.3, -22.0),
                      (-18.3, -14.6), (-25.7, -14.6), (-25.7, -6.6), (-18.0, -6.6), (-18.0, 14.0), (-25.7, 14.0)])
    court = s.box(-7.5, 7.1, 3.8, 17.6)
    # Its mark: the street front, two rows of round-headed windows and the arches at the door.
    mark = ['.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###########']
    # From the street, looking north and a little east.
    return {'o': [outline, court], 'p': p, 'v': 30, 'g': mark}
