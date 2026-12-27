"""Vitebsk Art Museum, 32 Lenina Street, Vitebsk: a former district court of 1883 (my-places.by names I. Kaminsky as
its architect), later raised by a storey in the middle.

A three-storey centre with a pediment and a porch, between two two-storey wings, all in one line along Lenina Street;
behind, a two-storey range runs back on the north and turns south, closing two sides of a court.

Measured: the outline and the three-storey middle from OpenStreetMap (ways 103349936, 400277510, 27898574; front 53 m).
Seen: a drone photograph of the front from the south-east (ratusha-vit.by, the museum's own site) and the satellite view,
which gives the shape of every roof. Estimated from the photograph against the length of the front: all heights
(wings 11.2 m, centre 15.4 m to the cornice). The court side is not known. The offices joined on the south are left out.

`along` runs north with the front from its south corner, `out` runs east to the street; the front is at out = 0.
"""


def draw(h):
    s = h.site(4, 55.1930833, 30.2058628)
    part, box = h.part, s.box

    def roof(ring, base, top, rise, shape, to=None, across=0):
        return [[ring], base, top, rise, shape, to, across]

    p = [
        # The south wing.
        part(box(0, 15.6, -17.2, 0), 0, 10.6),
        part(box(-.4, 15.6, -17.5, .4), 10.6, 11.2),
        roof(box(-.2, 21, -17.3, .1), 11.2, 14.4, 3.2, 'hipped'),
        # The north wing and the range behind it, one long roof.
        part(box(36.6, 53.2, -48, 0), 0, 10.6),
        part(box(36.6, 53.6, -48.3, .4), 10.6, 11.2),
        roof(box(36.6, 53.4, -48.2, .1), 11.2, 14.4, 3.2, 'hipped'),
        # The west range, across the court.
        part(box(16, 40, -48, -32), 0, 10.6),
        part(box(15.6, 37, -48.3, -31.7), 10.6, 11.2),
        roof(box(15.8, 52, -48.2, -31.8), 11.2, 14.4, 3.2, 'hipped'),
        # The three-storey centre with its cornice and hipped roof.
        part(box(15.5, 36.7, -17.4, .8), 0, 14.7),
        part(box(15, 37.2, -17.8, 1.3), 14.7, 15.4),
        roof(box(15.2, 37, -17.6, 1), 15.4, 19.0, 3.6, 'hipped'),
        # The middle bay and its pediment, whose roof runs back into the main one.
        part(box(21.9, 30.3, -1, 1.4), 0, 14.7),
        part(box(21.5, 30.7, -1, 1.9), 14.7, 15.4),
        roof(box(21.5, 30.7, -6, 1.9), 15.4, 17.7, 2.3, 'gabled', None, 1),
        # The porch: a deep roof on posts before the door.
        part(box(22.7, 29.5, 1.4, 4.6), 0, .3),
        roof(box(22.4, 29.8, 1.3, 5), 4.2, 5.7, 1.2, 'hipped'),
        # The attic windows of the two wings.
        part(box(7, 8.4, -4.5, -2), 11.6, 13.2),
        part(box(44, 45.4, -4.5, -2), 11.6, 13.2),
    ]
    p += [part(box(a - .2, a + .2, 4.1, 4.5), .3, 4.3) for a in (23, 25.2, 27, 29.2)]
    outline = s.ring([(0, 0), (53.2, 0), (53.2, -48), (16, -48), (16, -32), (36.6, -32), (36.6, -17.4), (0, -17.2)])
    # Its mark: the tall middle with its pediment, a lower wing on either side.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '###.#.#.###',
            '#.#######.#',
            '#.#.#.#.#.#',
            '####...####',
            '####...####']
    return {'o': [outline], 'p': p, 'v': 292, 'g': mark}
