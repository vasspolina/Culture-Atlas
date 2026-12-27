"""Museum Mayer van den Bergh, Antwerp: a town house in the style of the sixteenth century, built as a museum.

Joseph Hertogs, 1901-1904 (agvespa.be; Wikipedia). A white stone front of five bays on the Lange Gasthuisstraat: a tall
stepped gable stands over the three on the left, and beside it a slate roof runs along the street, ending in a second
stepped gable at the party wall. Behind them the house is a flat-roofed block, with a lower one at the back.

Measured: the outline from OpenStreetMap (which names the building); heights from the open lidar surface model of Flanders
(DHMV II, one-metre cells, above the street). Seen in photographs: the street front from two sides (Wikimedia Commons),
and the roofs from above on the Flemish aerial photograph.
Estimated: the steps of the gables and the finial, read off the photographs, and where the front roofs meet. The house is
drawn as it stood before the enlargement now under way.

`along` runs from the street into the plot, to the east; `out` runs along the street front, to the south.
"""


def draw(h):
    s = h.site(81, 51.215517, 4.405316)
    part = h.part
    p = [
        # The front of the house up to its cornice, the north side behind it, the small light well and the back.
        part(s.box(-10.4, -4.4, 5.4, 15.6), 0, 12.6),
        part(s.box(-4.4, 3.0, 5.4, 9.0), 0, 12.6),
        part(s.box(3.0, 7.5, 5.5, 9.0), 0, 8.0),
        part(s.box(7.5, 13.0, 5.6, 14.4), 0, 12.1),
        # The flat-roofed middle.
        part(s.ring([(-4.4, 9.0), (7.5, 9.0), (7.5, 16.2), (-4.4, 15.8)]), 0, 16.1),
        # The roof behind the great gable, and the one along the street.
        part(s.box(-10.4, 3.0, 5.4, 11.0), 12.6, 17.4, 4.8, 'gabled'),
        part(s.box(-10.4, -4.4, 8.2, 15.5), 12.6, 17.2, 4.6, 'gabled'),
        # The finial on the great gable.
        part(s.box(-10.5, -10.2, 8.05, 8.35), 18.6, 20.2),
    ]
    # The stepped gables: the great one on the street, the other on the party wall.
    n = 7
    for i in range(n):
        z0, z1 = 12.6 + 6.0 * i / n, 12.6 + 6.0 * (i + 1) / n
        w = 2.8 * (1 - i / n)
        p.append(part(s.box(-10.6, -10.1, 8.2 - w, 8.2 + w), z0, z1))
        w = 3.0 * (1 - i / n)
        p.append(part(s.box(-7.4 - w, -7.4 + w, 15.2, 15.7), z0, z1 - 0.3))
    o = s.ring([(-10.4, 5.4), (-10.2, 15.6), (7.5, 16.3), (7.6, 14.4), (13.0, 14.4), (13.0, 5.6)])
    # Its mark: the stepped gable on the left, the roof beside it, the five tall windows.
    mark = ['...#.......',
            '..###.....#',
            '..###.#####',
            '.##.#######',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#########',
            '#.#########']
    # From the street.
    return {'o': [o], 'p': p, 'v': 92, 'g': mark}
