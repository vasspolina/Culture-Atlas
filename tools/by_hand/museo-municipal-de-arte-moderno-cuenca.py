"""Museo Municipal de Arte Moderno, Cuenca (Ecuador): the old Casa de la Temperancia of 1876 (OpenStreetMap), one long low tiled house
round two courts and a garden, with a chapel-like gabled doorway and its small spire on Plaza San Sebastian.

Plan: OpenStreetMap's outline and its three courts, which agree with the Esri satellite view. Photographs on Flickr show the front with the
gable and spire, both courts with their tiled lean-tos on posts, and the raised upper floor between them behind the doorway.
Heights are estimates scaled from a passer-by at the door: eaves 5.4 m, gable 10 m, spire 12.8 m. Where the gable stands along the front,
the extent of the upper floor, and the ridges, which the hazy satellite view hardly shows, are estimates too.
`along` runs with the front (bearing 104), `out` away from the square (south).
"""


def draw(h):
    s = h.site(104)
    p = []

    def add(ring, base, top, roof=0, shape='', face=None):
        p.append([[ring], base, top, roof, shape, face, 0])

    b = s.box
    # The long front, cut by the doorway.
    add(s.ring([(-29.5, -21.2), (7.4, -21.2), (7.4, -10.8), (-32.6, -10.8)]), 0, 7.9, 2.5, 'gabled')
    add(b(12.7, 39.4, -21.2, -10.4), 0, 7.9, 2.5, 'gabled')
    # The doorway: a tall gable with corner strips and a cornice, its roof running back, the spire on its point.
    add(b(7.4, 12.7, -21.6, -10.8), 0, 10.0, 2.9, 'gabled')
    add(b(7.2, 8.1, -21.85, -21.5), 0, 6.9)
    add(b(12.0, 12.9, -21.85, -21.5), 0, 6.9)
    add(b(7.0, 13.1, -21.95, -21.5), 6.6, 7.1)
    add(b(9.4, 10.7, -21.6, -20.3), 8.6, 11.0)
    add(b(9.25, 10.85, -21.75, -20.15), 10.6, 11.0)
    add(b(9.45, 10.65, -21.55, -20.35), 11.0, 12.8, 1.8, 'pyramidal')
    # Between the two courts: the ground floor and the raised floor over it.
    add(b(6.1, 19.0, -10.8, -4.0), 0, 5.4)
    add(b(7.6, 17.4, -12.6, -1.0), 0, 8.4, 1.6, 'gabled')
    # West wing against the slanting boundary, east wing on the side street.
    add(s.ring([(-32.6, -10.8), (-26.2, -10.8), (-26.7, -4.2), (-34.7, -4.2)]), 0, 6.4, 1.4, 'gabled')
    add(b(33.0, 39.6, -10.4, -4.0), 0, 6.8, 1.6, 'gabled')
    # The deep middle range behind the courts: two roofs back to back.
    add(s.ring([(-34.7, -4.2), (17.0, -4.0), (17.0, 4.0), (-37.2, 4.0)]), 0, 7.4, 2.2, 'gabled')
    add(b(17.0, 40.0, -4.0, 4.0), 0, 7.4, 2.2, 'gabled')
    add(s.ring([(-37.2, 4.0), (3.0, 4.0), (3.0, 12.1), (-39.7, 12.1)]), 0, 7.4, 2.2, 'gabled')
    add(b(17.0, 40.4, 4.0, 12.6), 0, 7.2, 2.2, 'gabled')
    # Round the garden.
    add(b(3.0, 17.0, 4.0, 24.5), 0, 7.2, 2.2, 'gabled')
    add(s.ring([(-39.7, 12.1), (-32.2, 12.1), (-35.0, 18.8), (-42.0, 18.8)]), 0, 5.8, 1.4, 'gabled')
    add(s.ring([(-42.0, 18.8), (3.0, 20.7), (3.0, 24.2), (-43.6, 22.3)]), 0, 4.8, 1.0, 'gabled')
    outline = [s.ring([(-29.5, -21.2), (39.4, -21.2), (40.4, 12.6), (17.0, 12.6), (17.0, 24.6), (-43.8, 22.3)]),
               s.ring([(-26.0, -10.8), (6.1, -10.8), (6.1, -4.0), (-26.7, -4.2)]), b(19.0, 33.0, -10.4, -4.0),
               s.ring([(-32.2, 12.1), (3.0, 12.1), (3.0, 20.7), (-35.0, 18.8)])]
    # Its mark: the gable with its round window and spire over the long low front.
    mark = ['.....#.....',
            '.....#.....',
            '....###....',
            '...#####...',
            '...##.##...',
            '...#####...',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': outline, 'p': p, 'v': 194, 'g': mark}
