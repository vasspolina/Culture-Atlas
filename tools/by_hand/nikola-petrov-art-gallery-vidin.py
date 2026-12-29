"""Nikola Petrov Art Gallery, Vidin: a single-storey classical hall towards the Danube, with a cornice, a parapet
and a curved gable; a lower wing under a lean-to tile roof along each side; and a two-storey block with a
hipped tile roof across the inland end. The entrance is a round-arched door in the north-east wing.

No measured heights are open for Bulgaria. The heights were solved from six photographs taken together (one from a drone,
two from the garden on the north-east, two of the river front, one at the door): wing eaves 5.5 m, hall eaves 7.6, block
eaves 7.5, hall ridge 10.4, block ridge 11.2, front gable 11.3; each to 0.2-0.4 m, above the paving at the entrance.
The plan is OpenStreetMap's outline (way 351187928), which the same photographs bear out to about 0.4 m, with the block's
inner wall at the place the drone picture shows.
Estimated: the low range in the south-west corner, whose eaves (4.7 m) are read from one photograph and whose roof is not
seen clearly. The chimneys, pilasters and balustrade are left out.

`along` runs south-east towards the river, `out` runs south-west.
"""


def draw(h):
    s = h.site(135, 43.985485, 22.87905)
    b, ring, part = s.box, s.ring, h.part

    def lean(r, base, top, roof, d):
        q = part(r, base, top, roof, 'skillion')
        q[5] = d
        return q

    p = [
        # The hall, its cornice and its two-slope roof.
        part(b(-8.5, 8.5, -4.2, 5), 0, 7),
        part(b(-8.5, 9.1, -4.7, 5.5), 7, 7.6),
        part(b(-14, 8.3, -4.7, 5.5), 7.6, 10.4, 2.8, 'gabled'),
        # The front's parapet and curved gable.
        part(b(8.3, 8.8, -4.2, 5), 7.6, 8.7),
        part(b(8.3, 8.8, -1.9, 2.7), 7.6, 9.1), part(b(8.3, 8.8, -1.1, 1.9), 9.1, 10.3), part(b(8.3, 8.8, -.5, 1.3), 10.3, 11.3, .8, 'round'),
        # The north-east wing.
        part(b(-8.9, 6.9, -8.8, -4.2), 0, 5), part(b(-8.7, 7.4, -9.2, -4.2), 5, 5.5),
        lean(b(-8.5, 7.3, -9.1, -4.2), 5.5, 7.1, 1.6, 45),
        # The south-west wing, and the low range in the corner behind it.
        part(b(-8.5, 6.8, 5, 9.6), 0, 5), part(b(-8.5, 7.3, 5, 10), 5, 5.5),
        lean(b(-8.5, 7.2, 5, 9.9), 5.5, 7.1, 1.6, 225),
        part(b(-8.5, -4.2, 9.6, 18.5), 0, 4.7),
        lean(b(-8.5, -3.8, 10, 18.5), 4.7, 6, 1.3, 135),
        # The two-storey block across the inland end.
        part(b(-19.4, -8.5, -8.9, 18.5), 0, 6.9),
        part(b(-19.9, -8, -9.4, 19), 6.9, 7.5),
        part(b(-19.9, -8, -9.4, 19), 7.5, 11.2, 3.7, 'hipped'),
    ]
    return {
        'o': [ring([(-19.4, -8.9), (6.9, -8.8), (6.9, -4.2), (8.8, -4.2), (8.8, 5), (6.8, 5), (6.8, 9.6), (-4.2, 9.6), (-4.2, 18.5), (-19.4, 18.5)])],
        'p': p,
        'v': 265,
        'g': ['...........',
              '....#......',
              '...###.....',
              '...###.....',
              '...###.....',
              '#..###..###',
              '###########',
              '###########',
              '##.#.#.#.##',
              '##.#.#.#.##',
              '##.#.#.#.##'],
    }
