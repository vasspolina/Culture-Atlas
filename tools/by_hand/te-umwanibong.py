"""Te Umwanibong, the Kiribati museum and cultural centre, Bikenibeu, South Tarawa (built 1990, opened 1991).

From the museum's photograph of its east gable (internalaffairs.gov.ki/cmd), one of the entrance side
(bmitpglobalnetwork.org) and Esri's aerial image: a one-storey hall under two unequal roofs. The south one climbs steeply
to a sharp peak along the middle; the north one starts some way below that peak and falls more gently, which leaves an
upright strip of wall between them.

Measured: the footprint, 23 by 15.5 m, from OpenStreetMap; the peak along the middle, from the photograph and the aerial
image. Estimated from the photograph, scaled on a wall 2.6 m high: the peak 10.5 m, the top of the north roof 6.9 m. The
west gable was not seen and is taken to match. The thatched meeting house to the north is a building of its own.
`along` runs east with the long side, `out` runs south; both from the middle of OpenStreetMap's outline.
"""


def draw(h):
    s = h.site(83.4, 1.3657276, 173.1207258)
    L, W = 11.7, 7.7
    p = [h.part(s.box(-L + .7, L - .7, -W + 1, W - 1), 0, 2.6)]
    # The two roofs, each a solid wedge down to its eaves.
    p.append([[s.box(-L, L, 0, W)], 2.3, 10.5, 8.0, 'skillion', 173.4, 0])
    p.append([[s.box(-L, L, -W, 0)], 2.3, 6.9, 4.4, 'skillion', 353.4, 0])
    # The concrete piers that stand out from the two gables.
    for out in (-6.7, -3.4, 0, 3.4, 6.1):
        p.append(h.part(s.box(L - .7, L - .2, out, out + .6), 0, 2.3))
        p.append(h.part(s.box(-L + .2, -L + .7, out, out + .6), 0, 2.3))
    mark = ['.....#.....',
            '....##.....',
            '...###.....',
            '...####....',
            '..######...',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#########.']
    # From the south-east: the peaked gable, with the high south roof on its left, as in the museum's own picture.
    return {'o': [s.box(-L, L, -W, W)], 'p': p, 'v': 300, 'g': mark}
