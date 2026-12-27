"""Musée des Beaux-Arts Jules Chéret, Nice: the villa begun for Princess Kotschoubey in 1878.

Finished for James Thompson after 1883 with the architect Constantin Scala (Nice tourist office). The broad south front has
a portico of six columns raised on an arched basement; behind it the wings close round a glazed court, the east one under a
tall glass roof, with a narrower wing and a small apse to the north.

Measured: the outline from OpenStreetMap; every height from IGN's open lidar models (LiDAR HD, surface and terrain, half-metre
cells). The garden in front lies some 3 m below the street behind; the map's ground is flat, so heights here are above the
garden at the foot of the front. Seen in photographs: the south front straight on and a side through the railings (Wikimedia
Commons), the whole from above on IGN's aerial photograph. Estimated: the level of the portico's floor, the thickness of its
columns, the outside stairs as one block each side.

`along` runs along the south front to the east; `out` runs out of it to the south.
"""


def draw(h):
    s = h.site(81.06, 43.694697, 7.248970)
    part = h.part
    outline = [(7.9, -1.2), (7.4, -1.3), (7.4, -10.9), (5.1, -10.8), (4.7, -12.1), (3.8, -13.2), (2.6, -13.5), (1.3, -13.1),
               (0.3, -12.1), (0, -10.7), (-2.1, -10.7), (-2, -0.7), (-26.5, -0.6), (-26.5, 26.3), (7.7, 26.2), (7.4, 16.1), (8.3, 16.2)]
    p = [
        # The west wing and the south range, one hipped roof turning the corner.
        part(s.box(-26.5, -8.8, -0.6, 26.3), 0, 22.4, 2.3, 'hipped'),
        part(s.box(-26.5, 7.7, 10, 26.3), 0, 22.5, 2.4, 'hipped'),
        # The parapet of the front, with the museum's name.
        part(s.box(-26.5, 7.7, 25.3, 26.3), 20, 21.0),
        part(s.box(-18.5, -0.5, 25.3, 26.3), 21.0, 21.6),
        # The glazed court.
        part(s.box(-8.8, -2, -0.6, 10), 0, 15.6),
        # The east wing and its glass roof.
        part(s.box(-2, 8.1, -1, 16.1), 0, 20.3),
        part(s.box(-1.5, 7.4, 0.8, 15.9), 20.3, 22.8),
        part(s.box(-0.8, 6.8, 1.8, 15), 22.8, 24.8, 1.2, 'hipped'),
        # The north wing and its apse.
        part(s.box(-2.1, 7.4, -10.8, -1), 0, 22.5, 2.2, 'gabled'),
        part(s.circle(2.55, -10.8, 2.6, 20), 0, 20.4),
        # The portico: basement, columns, balcony.
        part(s.box(-20.2, 1.2, 26.3, 29.6), 0, 4.3),
        part(s.box(-20.2, 1.2, 26.3, 29.3), 10.6, 11.8),
        part(s.box(-20.2, 1.2, 28.9, 29.3), 11.8, 12.7),
        # The stairs that come down either side.
        part(s.box(-24.6, -20.2, 26.3, 31), 0, 2.6),
        part(s.box(1.2, 5.6, 26.3, 31), 0, 2.6),
    ]
    for i in range(6):
        p.append(part(s.circle(-19.4 + i * 3.96, 28.6, 0.5, 10), 4.3, 10.6))
    # Its mark: the front, the six columns between the rows of windows.
    mark = ['...#####...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########',
            '##.#.#.#.##']
    # From the garden, up at the south front.
    return {'o': [s.ring(outline), s.box(-24.6, 5.6, 26.3, 31)], 'p': p, 'v': 351, 'g': mark}
