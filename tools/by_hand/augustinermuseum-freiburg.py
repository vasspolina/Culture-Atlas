"""Augustinermuseum, Freiburg im Breisgau: the former Augustinian monastery, rebuilt for the museum by Christoph Mäckler.

The monastery church stands along the Salzstrasse, its tall roof running from a plain modern entrance block on the west
to a many-sided choir on the east. South of it the convent wings stand round two courts; the yellow west wing, with a
bay standing out at its corner, faces the Augustinerplatz. A house on the east side belongs to the mapped outline and is
drawn as mapped.

Measured: outline from OpenStreetMap; walls and roofs from the state survey's building model (LGL Baden-Württemberg, LoD2)
and its lidar surface model (DOM1, 2017), above the Salzstrasse at 280 m. The square falls away to about 2.5 m below that.
Seen in photographs (Wikimedia Commons): the west side from the square; the rest was seen only in the state's aerial
photograph. Estimated: the roofs of the west wing and of the narrow south wing beside it, which stood under a flat weather
roof when the lidar was flown. The west wing takes the eaves and ridge of its surveyed north end; the south wing's height is
a guess. The museum's print collection across the way (Salzstrasse 32) is a separate building and is not drawn.

`along` runs east-south-east with the church, `out` south-south-west toward the garden.
"""


def draw(h):
    s = h.site(106, 47.99389, 7.8525)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, to=None):
        q = part(ring, base, top, rise, shape)
        q[5] = to
        p.append(q)

    outer = s.ring([(-7.9, -20.6), (25.9, -20.1), (26, -17.6), (46.1, -17.5), (49.4, -14.5), (49.4, -9.4), (53.1, -7.8), (55.9, -14.1), (67.8, -8.6),
                    (48, 27.1), (40.1, 24.2), (41.3, 20.9), (18.6, 17.3), (-2.1, 18.3), (-2.2, 22.3), (-12.4, 22.9), (-13, 18.4), (-10.2, 18.2),
                    (-10.7, -5), (-6.6, -5), (-6.6, -7.7), (-10.4, -7.7), (-10.4, -16.1), (-6.7, -16.1)])
    west = s.ring([(2, 13.2), (17.9, 12.9), (17.8, 0.9), (1.8, 1.1)])
    east = s.ring([(29, 7.4), (45.7, 9.9), (47.3, 5.6), (50.3, -1), (46.3, -2.7), (29, -2.7)])

    # The church: the nave, whose roof comes down lower on the street side, the choir, and the entrance block.
    p.append(part(box(-6.7, 26.1, -20.3, -4.9), 0, 14.9))
    roof(box(-6.7, 26.1, -20.3, -11.9), 14.9, 25.7, 10.8, 'skillion', 16)
    roof(box(-6.7, 26.1, -11.9, -4.9), 14.9, 25.7, 8.3, 'skillion', 196)
    roof(s.ring([(20.5, -17.5), (46.1, -17.5), (49.4, -14.5), (49.4, -9.4), (46.3, -6.2), (20.5, -6.2)]), 0, 25.3, 7.5, 'hipped')
    p.append(part(box(-10.4, -6.7, -16.1, -7.7), 0, 17.9))
    # The aisle over the west court, and the low passage and sacristy by the choir.
    roof(box(1.8, 17.6, -4.9, 1), 0, 17.9, 2.3, 'skillion', 196)
    p.append(part(box(28.9, 46.4, -6.2, -2.7), 0, 9.9))
    roof(s.ring([(49.1, -9.3), (53.5, -7.5), (50.5, -0.9), (46.3, -2.8)]), 0, 13.5, 3, 'gabled')

    # The convent wings: west, with its corner bay, then the wing between the courts, the south wing and the south-east one.
    roof(box(-10.6, 1.8, -9, 19.5), 0, 19.1, 5.4, 'hipped')
    roof(box(-12.8, -2.1, 14, 22.7), 0, 18.5, 4.8, 'hipped')
    roof(s.ring([(-2.1, 13.2), (18.2, 12.9), (18.3, 17.3), (-2.1, 18.3)]), 0, 15, 2.6, 'gabled')
    roof(s.ring([(17.6, -5.2), (28.9, -5.2), (29, 11), (18.2, 9.5)]), 0, 19.9, 6.1, 'gabled', 106)
    roof(s.ring([(18, 6), (45.6, 10), (41.4, 20.8), (18.3, 17.3)]), 0, 20.2, 6, 'gabled')
    roof(s.ring([(47.4, 5.6), (57.8, 9.7), (47.9, 27.1), (40.2, 24.2)]), 0, 18.7, 4.5, 'hipped')

    # The house on the east side, set a quarter off the rest: its high middle, lean-to on the west and slope to the street.
    roof(s.ring([(57.6, -8.3), (65.9, -4), (57.8, 9.7), (50, 6.6)]), 0, 21.4, 1.6, 'gabled')
    roof(s.ring([(59.7, -12.3), (68.2, -8.5), (65.9, -4), (57.6, -8.3)]), 0, 21.4, 5.3, 'skillion', 106 - 63)
    p.append(part(s.ring([(53.7, -8.2), (56.8, -6.7), (50, 6.6), (47.6, 5.6)]), 0, 17))
    p.append(part(s.ring([(53.6, -8.3), (56.1, -14), (59.7, -12.3), (56.8, -6.7)]), 0, 16.3))

    # Its mark: the church gable with its vane and the entrance block, and the long wing on the square with rows of windows.
    mark = ['..#........',
            '..#........',
            '.###.......',
            '.#####.....',
            '#########..',
            '##.########',
            '#.##.#.#.##',
            '#.#########',
            '####.#.#.##',
            '#.#########']
    # From the Augustinerplatz, looking north-east at the west wing and the church gable.
    return {'o': [outer, west, east], 'p': p, 'v': 50, 'g': mark}
