"""Centro Cultural de Espana Juan de Salazar, Herrera 834, Asuncion.

Two old one-storey town houses on Herrera with a gate between them: on the left (seen from the street) a front of tall windows
under a long parapet, with a glass lantern above it and the auditorium's metal roof running back behind; on the right a small
house with a pediment over its window. Behind lie a garden, a two-storey wing towards Tacuary with a strip of rooflights, and
the library across the bottom of the lot. (The auditorium's name and the library's: OpenStreetMap.)

Measured: outlines from OpenStreetMap (ways 390853597, 654545860, 390853595, 365357597); the two halves of the front building,
the back stage, the rooflights and the garden wall from Esri's aerial view.
Estimated: all heights, from doors and people in the photographs: left parapet 7.6 m, auditorium 9 m, lantern 11.2 m, right
parapet 5.6 m and pediment 6.3 m, wing 6.8 m, library 5 m. The lantern's plan and distance from the street are guesses.
Seen: the Herrera front in colour (mural of 2024) and in the 1990s, the wing from the garden, the back stage, the aerial view. The
front redone in 2026 was not found in a photograph. Left out: the tiled houses to the south-east, outside the centre's lot on
the map.

`along` runs south-east down Herrera (bearing 115.5), `out` runs back from the street; the front's north corner is 0, 0.
"""


def draw(h):
    s = h.site(115.5, -25.2889396 + 33.2 / 111320, -57.630016 + 5.3 / 100650)
    part, box, ring = h.part, s.box, s.ring

    def roof(r, base, top, rise, shape='gabled'):
        return [[r], base, top, rise, shape, None, 0]
    p = [
        # The left-hand house: its street range and long parapet.
        part(box(11.5, 24.4, 0, 5), 0, 6.6),
        part(box(11.5, 24.4, 0, 0.5), 6.6, 7.6),
        part(box(11.3, 24.5, -0.3, 0.5), 6.3, 6.7),
        # The auditorium behind, and the stage that opens on the garden.
        part(ring([(11.5, 5), (24.2, 5), (22.6, 31), (10.3, 31)]), 0, 8.4),
        roof(ring([(11.5, 5), (24.2, 5), (22.6, 31), (10.3, 31)]), 8.4, 9.2, 0.8),
        part(ring([(9, 31), (22.6, 31), (21.9, 37.6), (8.6, 36.6)]), 0, 8),
        # The lantern.
        part(box(18, 21.4, 2.6, 5.4), 6.6, 8.6),
        roof(box(18, 21.4, 2.6, 5.4), 8.6, 11.2, 1.1),
        # The gate and the passage's walls.
        part(box(8.3, 8.9, 0, 0.6), 0, 3), part(box(10.9, 11.5, 0, 0.6), 0, 3),
        part(box(8.9, 10.9, 0.2, 0.4), 0, 2.4),
        # The right-hand house: parapet, pediment, higher roof behind.
        part(box(0, 8.3, 0, 5), 0, 5),
        part(box(0, 8.3, 0, 0.4), 5, 5.6),
        part(box(1.2, 5.4, -0.3, 0.4), 4.5, 5),
        part(box(1.7, 4.9, -0.3, 0.4), 5, 5.5), part(box(2.6, 4.0, -0.3, 0.4), 5.5, 6.2),
        part(box(0, 8.3, 5, 23), 0, 6),
        roof(box(0, 8.3, 5, 23), 6, 7, 1),
        part(ring([(1, 23), (9.5, 23), (9, 31), (2.4, 30.5)]), 0, 4.2),
        roof(ring([(1, 23), (9.5, 23), (9, 31), (2.4, 30.5)]), 4.2, 5.4, 1.2),
        # The wing towards Tacuary, with its rooflights.
        part(ring([(-26.3, 40.1), (-3.7, 39.9), (1, 39.8), (1.4, 31.7), (4.5, 31.8), (3.7, 41.2), (1.5, 46.9), (-23.1, 50), (-27.9, 50.7)]), 0, 6.8),
        # The library across the back of the lot.
        part(ring([(-5.5, 55.8), (19.4, 57.4), (18.6, 64), (-5.5, 60.8)]), 0, 4.4),
        roof(ring([(-5.5, 55.8), (19.4, 57.4), (18.6, 64), (-5.5, 60.8)]), 4.4, 5.4, 1),
        # The garden's long wall.
        part(ring([(21.9, 37.6), (22.2, 37.6), (19.7, 57.4), (19.4, 57.4)]), 0, 3.2),
    ]
    for k in range(9):
        a = -25.5 + k * 2.2
        o = 45.6 - k * 0.27
        p.append(part(box(a, a + 1.5, o, o + 3.2), 6.8, 7.3))
    # The window surrounds of the left-hand front, standing a little forward.
    for a in (12.6, 15.4, 18.2, 21.6):
        p.append(part(box(a, a + 1.7, -0.25, 0), 0.8, 1.9))
        p.append(part(box(a, a + 1.7, -0.25, 0), 4.7, 5.0))
    outline = ring([(0, 0), (24.4, 0), (21.9, 37.6), (18.6, 64), (-5.5, 60.8), (-5.5, 53.3), (-21.7, 53.5), (-27.9, 50.7), (-26.3, 40.1), (1, 39.8), (1.4, 31.7), (2.4, 30.5), (0, 23)])
    # Its mark: the lantern, the long parapet with its windows, the gate, the pediment.
    mark = ['.##........',
            '.##........',
            '########...',
            '#######..#.',
            '#.#.#.#.###',
            '#.#.#.#.#.#',
            '#.#.#.###.#',
            '#########.#',
            '###########']
    # From across Herrera, before the left-hand house: the camera looks west-south-west.
    return {'o': [outline], 'p': p, 'v': 222, 'g': mark}
