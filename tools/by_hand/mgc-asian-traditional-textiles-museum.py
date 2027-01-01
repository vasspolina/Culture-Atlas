"""MGC Asian Traditional Textiles Museum, Avenue 60 m, Siem Reap (built with an Indian grant for the Mekong-Ganga
Cooperation, opened 2014).

A single-storey entrance pavilion on the west, with a gabled porch and four tiled roofs round an open pool, and behind
it a two-storey square of galleries round a garden court: four corner pavilions under taller hipped roofs, joined by
slightly recessed wings, and a small pavilion in the middle of the court.

Sources: OpenStreetMap (ways 472294934, 472294935 with its court 472294937, 472294936; Esri's aerial agrees within
about 2 m); the APSARA Authority's own photographs of the museum (apsaraauthority.gov.kh, gallery of 15 July 2021): the
entrance front, two views from the car park on the west, the south-west corner, a corner pavilion from the court.
Heights are read from those photographs by storeys, none is published: entrance pavilion eaves 3.5, ridges 6.5; the
galleries two storeys with a ground-floor veranda, eaves 7, wing ridges 10, corner roofs 11.5.
Estimated: the court pavilion (seen only from the air: one storey assumed, 3.5 and 6.5).

`along` runs east from the record's pin, which stands in the court; `out` runs south.
"""


def draw(h):
    s = h.site(90, 13.375373, 103.880242)

    def B(a0, a1, o0, o1, b, t, r=0, shape='', across=0):
        q = h.part(s.box(a0, a1, o0, o1), b, t, r, shape)
        q[6] = across
        return q

    ring = [(-21.2, 8.3), (-26.2, 8.3), (-26.2, -5.6), (-21.3, -5.6), (-21.3, -9.2), (-24.0, -9.2), (-24.0, -23.3),
            (-9.1, -23.3), (-9.1, -20.1), (11.0, -20.1), (11.0, -23.1), (23.3, -23.1), (23.3, -10.4), (21.0, -10.4),
            (21.0, 9.5), (23.1, 9.5), (23.1, 23.2), (11.5, 23.2), (11.5, 19.3), (-8.6, 19.3), (-8.6, 24.1), (-24.0, 24.2),
            (-24.1, 9.5), (-21.2, 9.5)]
    entrance = [(-49.3, 2.9), (-52.9, 2.8), (-52.9, -3.1), (-49.3, -3.1), (-49.2, -10.2), (-29.3, -10.1), (-29.4, -3.0),
                (-26.2, -3.0), (-26.2, 3.0), (-29.4, 3.0), (-29.4, 9.7), (-49.4, 9.6)]
    p = [
        # the wings between the corners, two storeys
        B(-9.1, 11.0, -20.1, -13.4, 0, 10, 3, 'gabled'),
        B(-8.6, 11.5, 11.7, 19.3, 0, 10, 3, 'gabled'),
        B(13.0, 21.0, -10.4, 9.5, 0, 10, 3, 'gabled'),
        B(-21.2, -11.7, -9.2, 9.5, 0, 10, 3, 'gabled'),
        # the west wing's middle, gabled towards the entrance pavilion
        B(-26.2, -21.2, -5.6, 8.3, 0, 10.5, 3.5, 'gabled', 1),
        # the four corner pavilions
        B(-24.0, -9.1, -23.3, -9.2, 0, 11.5, 4.5, 'hipped'),
        B(11.0, 23.3, -23.1, -10.4, 0, 11.5, 4.5, 'hipped'),
        B(11.5, 23.1, 9.5, 23.2, 0, 11.5, 4.5, 'hipped'),
        B(-24.0, -8.6, 9.5, 24.2, 0, 11.5, 4.5, 'hipped'),
        # the pavilion in the court
        B(-4.1, 5.6, -4.4, 4.1, 0, 6.5, 3, 'pyramidal'),
        # the entrance pavilion: four roofs round the open pool, the porch, the covered way to the galleries
        B(-49.3, -29.4, -10.2, -3.6, 0, 6.5, 3, 'hipped'),
        B(-49.3, -29.4, 3.5, 9.7, 0, 6.5, 3, 'hipped'),
        B(-49.3, -43.5, -3.6, 3.5, 0, 5.5, 2, 'gabled'),
        B(-35.5, -29.4, -3.6, 3.5, 0, 5.5, 2, 'gabled'),
        B(-52.9, -49.3, -3.1, 2.9, 0, 6.5, 2.5, 'gabled', 1),
        B(-29.4, -26.2, -3.0, 3.0, 0, 3.5),
    ]
    return {'o': [s.ring(ring), s.ring(entrance)], 'p': p, 'v': 90, 'g': [
        '.....#.....',
        '..#.###.#..',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########']}
