"""Macao Grand Prix Museum, Macau: the Tourism Activities Centre on Rua de Luis Gonzaga Gomes (1993), rebuilt and
reopened in 2021 with the museum on all its floors: one flat-roofed block wrapped in white folded metal over a dark
stone ground floor, its sharp east corner turned to the crossing, built against the Forum de Macau behind it.

The plan is OpenStreetMap's outline of the building, which carries the museum's name and a height of 19.9 m; that
height is used for the whole block. Photographs of the east corner with the museum's sign on the wall (Macao Government
Tourism Office press pictures, Impromptu Projects) show a flat top at one level, and the Esri aerial picture shows no
taller part. The height of the south end, which no photograph found shows, is assumed to be the same.
`along` runs east, `out` runs south, both from the pin.
"""


def draw(h):
    s = h.site(90, 22.1945528, 113.552713)
    ring = s.ring([(0.7, -24.5), (4.9, -21.7), (-13.6, 6.8), (-35.1, -7.1), (-55.3, 22.4), (-22.4, 46.2), (12.8, -2.9), (48.6, -51.9),
                   (20.7, -72.7), (3.1, -49.5), (-8.7, -33.9), (-0.1, -28.3), (-0.9, -27.1)])
    # The folded white wall with the chequered flag on it, over the dark ground floor.
    mark = ['###########',
            '#.#.#.#.#.#',
            '##.#.######',
            '#.#.#.#...#',
            '##.#.######',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#..########',
            '#..########',
            '###########']
    return {'o': [ring], 'p': [h.part(ring, 0, 19.9)], 'v': 270, 'g': mark}
