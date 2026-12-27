"""Holocaust Memorial Center for the Jews of Macedonia, Skopje: a long stone block on the old Jewish quarter's ground.

The front to the lawn is a row of tall stone blocks with glass slits, thin piers and one dark fin between them. At its
north-east end a glass drum hangs between two square pillars over the door and its round canopy, and a glass bridge
leaves from there to the office building beside it, which is not the museum and is not drawn.

Measured: the outline and the bridge from OpenStreetMap; the places of the drum, the blocks and the two rooflights from
Esri's aerial picture. Seen in photographs: the front straight on and from both ends (Flickr).
Estimated: every height, scaled from the photograph of the entrance against the mapped size (main wall about 13 m); the
exact widths of the piers. The north-west side is known from above only and is left plain.

`along` runs with the front from its south-west end to the entrance end; `out` runs south-east, towards the lawn.
"""


def draw(h):
    s = h.site(50.2, 41.9984101, 21.4331204)
    part = h.part
    w = 17.0    # the glass wall behind the stone blocks

    p = [
        # The body, and the lower wing at the south-west end beyond a sunken glass strip.
        part(s.ring([(10.5, 0), (41.3, 0), (41.3, w), (8, w), (15.5, 4)]), 0, 12.3),
        part(s.ring([(8.5, 0), (10.5, 0), (15.5, 4), (8, w), (5.5, w)]), 0, 11.0),
        part(s.ring([(0, 0), (8.5, 0), (8.5, 2.5), (11.5, 4), (5.5, w), (4, w), (2, 16.4), (0.6, 15), (0, 13)]), 0, 11.8),
        # The two rooflights.
        part(s.box(25.0, 29.4, 4.0, 8.4), 12.3, 14.2, 1.3, 'pyramidal'),
        part(s.box(2.4, 6.0, 6.3, 9.9), 11.8, 13.5, 1.2, 'pyramidal'),
        # The stone blocks of the front, the fin and the thin piers between them.
        part(s.box(4.6, 6.8, 16, 18.4), 0, 12.4),
        part(s.box(8.0, 15.0, 16, 18.4), 0, 13.0),
        part(s.box(8.8, 14.2, 18.4, 18.8), 0, 11.0),
        part(s.box(16.7, 17.9, 16, 19.2), 0, 13.9),
        part(s.box(18.9, 19.7, 16, 18.4), 0, 12.8),
        part(s.box(20.5, 21.3, 16, 18.4), 0, 12.8),
        part(s.box(22.1, 22.9, 16, 18.4), 0, 12.8),
        part(s.box(23.7, 32.0, 16, 18.4), 0, 13.3),
        part(s.box(24.4, 31.3, 18.4, 18.8), 0, 11.2),
        # The entrance: two pillars with pointed caps, the glass drum between them, the door and its canopy.
        part(s.box(33.1, 35.2, 15.6, 18.4), 0, 15.2, 0.8, 'pyramidal'),
        part(s.box(39.2, 41.3, 15.6, 18.4), 0, 15.2, 0.8, 'pyramidal'),
        part(s.circle(37.2, 17.4, 3.1), 7.4, 13.4),
        part(s.circle(37.2, 16.6, 2.9), 0, 4.2),
        part(s.circle(37.2, 17.6, 5.0), 4.2, 4.6),
        # The glass bridge.
        part(s.box(41.3, 50.6, 11.5, 16.3), 7.4, 11.8),
    ]
    ring = s.ring([(0, 0), (41.3, 0), (41.3, 18.4), (4.6, 18.4), (0.6, 15), (0, 13)])
    # Its mark: stone blocks on the left, the glass drum between its two pillars on the right.
    mark = ['......#...#',
            '#####.#...#',
            '#####.#####',
            '#####.#####',
            '#####.#####',
            '#####.#####',
            '#####.#...#',
            '#####.#...#',
            '#####.#####',
            '#####.#.#.#',
            '#####.#.#.#']
    # From the lawn.
    return {'o': [ring], 'p': p, 'v': 320, 'g': mark}
