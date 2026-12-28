"""Palazzo dei Diamanti, Ferrara: the diamond-pointed corner palace that holds the Pinacoteca Nazionale upstairs.

Two tall ranges meet at the street corner, on corso Ercole I d'Este and corso Porta Mare; a lower square block with a small
court of its own closes the south side, and a brick wall with arches closes the great court towards the garden. The ground floor
is Ferrara Arte's exhibition rooms, so the whole palace is museum. The glazed walkway in the garden is Labics's, of 2023
(Finestre sull'Arte, Artribune, Elle Decor).

Plan: OpenStreetMap, checked against Esri's aerial picture of 16 March 2025 and two older slanting aerial photographs, which
also give the ranges, ridges and hips of the roofs. Heights: the regional map, as passed on by EUBUCCO, has 19 m for the
whole palace; the length of the shadows in the dated picture gives 17 to 19 m to the eaves of the corner ranges and about 17 m
for the south block; people by the wall in a street photograph give about 20 m. Drawn: eaves at 18 m and 16 m.
Estimated: the rise of the roofs, the south-west wing, the low wing on corso Porta Mare, the court wall and the walkway.
Left out: the stone points, the corner balcony, the portals, and the low house to the south, whose use is not known.

`along` runs south (195.5 degrees) with corso Ercole I d'Este; `out` runs west, from that street into the garden.
"""


def draw(h):
    s = h.site(195.5, 44.8421, 11.6209)
    part, box = h.part, s.box
    hip = lambda b, eaves, rise, shape='hipped': part(b, 0, eaves + rise, rise, shape)
    p = [
        # The two corner ranges.
        hip(box(-32.7, 19.6, -31.6, -18.6), 18, 3.0),
        hip(box(-32.7, -22.7, -31.6, 19.5), 18, 2.3),
        # The south block round its small court.
        hip(box(6.6, 21.5, -18.6, 19.8), 16, 3.0),
        hip(box(6.6, 40.4, 10.6, 20.2), 16, 1.9),
        hip(box(29.7, 40.4, -6.9, 20.2), 16, 2.1),
        hip(box(19.6, 27.8, -31.0, -3.6), 14.5, 1.7),
        part(box(27.8, 29.7, -7.0, -3.6), 0, 14.5),
        # Its lower south-west wing.
        hip(box(40.4, 48.3, 16.0, 36.1), 11, 1.8),
        # The low wing on corso Porta Mare, the arched wall of the court.
        hip(box(-31.1, -22.7, 19.5, 34.7), 4.5, 1.4, 'gabled'),
        part(box(-22.7, 6.6, 18.7, 19.5), 0, 6.5),
        # The glazed walkway in the garden.
        part(box(-28.0, 29.0, 34.8, 37.6), 0, 3.8),
        part(box(5.0, 8.0, 20.2, 34.8), 0, 3.8),
    ]
    ring = s.ring([(-32.7, -31.6), (19.6, -31.6), (19.6, -31.0), (27.8, -31.0), (27.8, -7.0), (40.4, -7.0), (40.4, 16.0),
                   (48.3, 16.0), (48.3, 36.1), (40.4, 36.1), (40.4, 20.2), (-22.7, 20.2), (-22.7, 34.7), (-31.1, 34.7),
                   (-31.1, 19.5), (-32.7, 19.5)])
    # Its mark: the palace on its corner, the two faceted fronts falling away on both sides.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '##.#.#.#.##',
            '#.#.#.#.#.#',
            '##.#.#.#.##',
            '###.#.#.###',
            '..#######..',
            '.....#.....']
    return {'o': [ring], 'p': p, 'v': 240, 'g': mark}
