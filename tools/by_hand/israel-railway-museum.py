"""Israel Railway Museum, Haifa East station: the old engine shed across the tracks from the station building.

A stone engine shed of about 1918 (Wikipedia) under two parallel gabled metal roofs, with round-headed openings where
the tracks ran in; made over for the museum about 2000. A steel platform canopy stands before the entrance end.
The rolling stock outside and the red footbridge are not drawn.

Sources: OpenStreetMap way 196342330 (the outline, a plain rectangle of 29 by 42 m); a Flickr photograph from the
footbridge (the north-west end: two gables with the museum's name, stone wall, canopy); Esri World Imagery.
Measured: the outline (OSM). Estimated from the photograph: eaves 6.3 m, ridges 9.5 m, the canopy 4.8 m high and its
size and place (12 by 8 m, checked against the aerial picture). The arches are drawn as shallow frames on the end wall.

`along` runs from the entrance end down the shed (bearing 142.4, south-east) from its north corner; `out` to the right,
south-west, across the two gables.
"""


def draw(h):
    g = h.site(0, 32.811191666, 35.006711111)
    c = g.at(23.4, -3.3)
    s = h.site(142.4, c[1], c[0])
    P = h.part
    W, L, m = 29.1, 41.9, 14.55
    p = []
    for o in (0, m):
        p.append(P(s.box(0, L, o, o + m), 0, 9.5, 3.2, 'gabled'))
    # the canopy before the entrance, on posts
    a0, a1, o0, o1 = -8.3, 0, 7.0, 19.0
    p.append(P(s.box(a0, a1, o0, o1), 4.3, 4.8))
    for a in (a0 + 0.3, a0 + 4.2):
        for o in (o0 + 0.3, (o0 + o1) / 2, o1 - 0.6):
            p.append(P(s.box(a, a + 0.3, o, o + 0.3), 0, 4.3))
    p.append(P(s.box(a0, a1, o0, o1), 0, 0.9))              # the platform under it
    # stone piers between the arches of the end wall and of the track side
    for o in (19.6, 23.9, 28.3):
        p.append(P(s.box(-0.25, 0, o, o + 0.8), 0, 5.9))
    for i in range(8):
        a = i * (L - 0.8) / 7
        p.append(P(s.box(a, a + 0.8, W, W + 0.25), 0, 5.9))
    return {
        'o': [s.box(0, L, 0, W)],
        'p': p,
        'v': 125,
        'g': ['...........',
              '..#.....#..',
              '.#.#...#.#.',
              '#...#.#...#',
              '#....#....#',
              '###########',
              '#..#...#..#',
              '#.###.###.#',
              '#.###.###.#',
              '###########'],
    }
