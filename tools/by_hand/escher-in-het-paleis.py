"""Escher in Het Paleis, Lange Voorhout 74, The Hague: the palace designed by Pieter de Swart in 1760 for Anthony Patras, bought by
Queen Emma in 1896 and rebuilt for her, a museum of M.C. Escher since 2002 (Wikipedia).

The outline is OpenStreetMap's, from the building register. Heights are measured on the Dutch lidar surface model (AHN, 0.5 m),
above the pavement of the Voorhout (2.9 m): the cornice 13.9 m, the pediment 15.8 m, the roof 18.2 m; the garden behind lies
1.6 m lower. The aerial picture of PDOK shows the roof: a steep slate slope to the street only, a nearly flat metal
roof in a ring behind it, and a lantern standing in a well in the middle. The front follows the photograph on the museum's own site:
three storeys, the pediment over a middle that stands slightly forward, the balcony over the door. Estimated: the height and
size of the balcony, how far the middle projects (0.4 m), and the depth of the well. The low glazed room at the back is
known only from above.
`along` runs from the street front back to the garden (bearing 60.5), `out` runs south-east along the front.
"""


def draw(h):
    s = h.site(60.5, 52.083333, 4.314167)
    b, part = s.box, h.part
    p = [
        # The walls up to the cornice, the middle standing forward, the cornice itself.
        part(b(3.2, 24.4, -15.4, 4.6), 0, 13.9),
        part(b(2.8, 3.2, -10.2, -0.8), 0, 13.9),
        part(b(2.6, 4.2, -15.4, 4.6), 13.2, 13.9),
        # The pediment, and the slate slope behind it.
        [[b(2.5, 6.0, -10.4, -0.6)], 13.9, 15.8, 1.9, 'gabled', 150.5, 0],
        [[b(3.7, 6.2, -15.2, 4.4)], 13.9, 18.0, 4.1, 'skillion', 240.5, 0],
        # The metal roof: high at the edges, lower towards the middle, around the well.
        part(b(6.2, 8.6, -15.4, 4.6), 13.9, 18.2),
        part(b(20.0, 24.4, -15.4, 4.6), 13.9, 18.1),
        part(b(8.6, 20.0, -15.4, -11.4), 13.9, 18.1),
        part(b(8.6, 20.0, -0.6, 4.6), 13.9, 18.2),
        part(b(8.6, 11.0, -11.4, -0.6), 13.9, 17.4),
        part(b(18.0, 20.0, -11.4, -0.6), 13.9, 17.4),
        part(b(11.0, 18.0, -11.4, -9.2), 13.9, 17.1),
        part(b(11.0, 18.0, -2.8, -0.6), 13.9, 17.1),
        # The lantern in the well.
        part(b(11.9, 17.1, -8.4, -3.6), 13.9, 18.9, 1.7, 'pyramidal'),
        # The end walls above the roof, with their chimneys.
        part(b(4.6, 23.6, -15.6, -15.1), 13.9, 18.6),
        part(b(4.6, 23.6, 4.2, 4.7), 13.9, 18.6),
        part(b(6.4, 7.8, -15.7, -14.7), 13.9, 19.6),
        part(b(20.6, 22.2, -15.4, -14.2), 13.9, 19.1),
        part(b(8.8, 10.6, 2.6, 3.8), 13.9, 19.4),
        part(b(19.0, 21.4, 2.4, 3.8), 13.9, 19.2),
        # The balcony over the door; the glazed room on the garden.
        part(b(1.9, 2.8, -7.8, -3.2), 4.7, 5.9),
        part(s.ring([(24.4, -9.6), (27.5, -9.0), (28.7, -8.8), (29.2, -8.2), (29.2, -3.4), (28.7, -2.8), (24.4, -2.7)]), 0, 5.9),
    ]
    outline = s.ring([(24.3, -2.7), (24.4, 4.6), (3.1, 4.6), (3.2, -0.8), (2.8, -0.8), (2.8, -10.2), (3.1, -10.2), (3.1, -15.2), (24.4, -15.6), (24.3, -9.6),
                      (27.5, -9.0), (28.7, -8.8), (29.2, -8.2), (29.2, -3.4), (28.7, -2.8)])
    # The front on the Voorhout: roof, pediment over the middle, two windows each side, the balcony and the door.
    mark = ['.#########.',
            '#####.#####',
            '####...####',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 60, 'g': mark}
