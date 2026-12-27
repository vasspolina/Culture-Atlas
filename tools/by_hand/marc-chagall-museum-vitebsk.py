"""The Marc Chagall Art Centre, 2 Putna Street, Vitebsk: the exhibition house of the Chagall Museum, opened in 1992 in a
two-storey red brick house of the nineteenth century.

A nearly square house over a cellar, eight bays long, under a low gabled roof; the door at the right-hand end of the
front has a rounded iron hood and a stair with a ramp; a later stair bay with a tall slit of glass stands on the east
gable. The museum's other house, the painter's childhood home at 11 Pokrovskaya Street, is a separate building about
740 m further west, where the record's pin stands; it is not drawn.

Measured: the outline from OpenStreetMap. Seen in photographs: the south front and the east gable, in three views from
the same corner (Wikimedia Commons, belarus.travel, geomerid.com). Estimated from them: every height, from the door and
the storeys, and the size of the stair bay. The north and west sides are not known.

`along` runs with the front from west to east; `out` runs south, away from the front.
"""


def draw(h):
    s = h.site(78, 55.1998324, 30.2020923)
    part = h.part
    p = [
        # The house, its cornice and its gabled roof, and a chimney on the ridge at the east end.
        part(s.box(-7.7, 7.7, -8.9, 5.5), 0, 8.7),
        part(s.box(-7.9, 7.7, -9.2, 5.8), 8.7, 9.2),
        part(s.box(-7.9, 7.7, -9.2, 5.8), 9.2, 12.0, 2.8, 'gabled'),
        part(s.box(5.0, 6.8, -2.2, -1.2), 11.0, 12.7),
        # The stair bay on the east gable, its little roof falling to front and back.
        part(s.box(7.7, 9.5, -6.8, -1.0), 0, 7.4),
        [[s.box(7.7, 9.8, -4.0, -0.5)], 7.4, 8.9, 1.5, 'skillion', 168, 0],
        [[s.box(7.7, 9.8, -7.3, -4.0)], 7.4, 8.9, 1.5, 'skillion', 348, 0],
        # The landing before the door, the steps to its right, the ramp to its left, and the iron hood.
        part(s.box(3.8, 7.2, 5.5, 7.6), 0, 1.3),
        part(s.box(7.2, 8.0, 5.7, 7.4), 0, 0.9),
        part(s.box(8.0, 8.8, 5.7, 7.4), 0, 0.5),
        part(s.box(1.2, 7.2, 7.6, 9.0), 0, 0.7),
        part(s.box(4.2, 6.8, 5.5, 7.1), 4.3, 5.1, 0.8, 'round'),
    ]
    outline = s.ring([(-7.7, -8.9), (7.7, -8.9), (7.7, -6.8), (9.5, -6.8), (9.5, -1.0), (7.7, -1.0), (7.7, 5.5), (7.2, 5.5), (7.2, 9.0),
                      (1.2, 9.0), (1.2, 7.6), (3.8, 7.6), (3.8, 5.5), (-7.7, 5.5)])
    # Its mark: the front, two rows of windows, the hooded door at the right.
    mark = ['..........#',
            '.##########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#######...#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#######.#.#']
    # From the street corner south-east of it, looking north-west.
    return {'o': [outline], 'p': p, 'v': 310, 'g': mark}
