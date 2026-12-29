"""L'Art Rue, Tunis: Dar Bach Hamba, a palace of the medina round an arcaded patio, home of the association since 2015.

Sources: OpenStreetMap's outline (way 379587676, named Dar Bach Hamba, no. 9); Esri's aerial view, read for the roofs,
the patio, the glazed court and the stair head; Flickr photographs of the patio from inside (striped arches on its north
and east sides, a gallery above); English Wikipedia and lepetitjournal.com for the porticoes and the guest floor.
Measured: the plan, from the aerial view, moved 3.5 m west to lie on OpenStreetMap's outline. No height is published and
no photograph of the street walls was found: the heights are estimated from the two storeys of the patio (roof 10.5 m) and
from the shadows and the walls that show in the aerial view (guest floor on the north side 13.5 m, stair head 12.8 m,
small south house 8 m). What stands at street level outside is not shown in detail because it was not seen.
`along` runs east-north-east (bearing 61) from the north-west corner; `out` runs from the north side to the south.
"""


def draw(h):
    s = h.site(61, 36.7962024 + 4.8 / 111320, 10.1734247 - 17.42 / 89140.0)
    p = []

    def add(pts, lo, hi):
        p.append(h.part(s.ring(pts), lo, hi))

    def box(a0, a1, o0, o1, lo, hi):
        p.append(h.part(s.box(a0, a1, o0, o1), lo, hi))

    # the patio and the rooms round it
    a0, a1, o0, o1 = 8.6, 16.7, 9.6, 16.3
    add([(0, 6.0), (a0, 5.6), (a0, 19.0), (1.0, 19.6), (-1.4, 17.6)], 0, 10.5)          # west range
    box(a0, 19.4, 4.1, 7.2, 0, 10.5)                                                    # north range
    box(a0, 19.4, 7.2, o0, 4.6, 10.5)                                                   # the gallery over the arcade
    box(a1, 19.4, o0, o1, 4.6, 10.5)
    for i in range(5):
        x = a0 + (a1 - a0) * i / 4
        box(x - 0.2, x + 0.2, o0 - 0.4, o0, 0, 3.0)
    for i in range(1, 4):
        y = o0 + (o1 - o0) * i / 3
        box(a1, a1 + 0.4, y - 0.2, y + 0.2, 0, 3.0)
    box(a0, a1, o0 - 0.4, o0, 3.0, 4.6)
    box(a1, a1 + 0.4, o0, o1, 3.0, 4.6)
    add([(a0, o1), (19.4, o1), (18.9, 17.2), (a0, 19.0)], 0, 10.5)                      # south range
    for q in ((a0 - 0.4, a1 + 0.4, o0 - 0.4, o0), (a0 - 0.4, a1 + 0.4, o1, o1 + 0.4), (a0 - 0.4, a0, o0, o1), (a1, a1 + 0.4, o0, o1)):
        box(*q, 10.5, 11.3)                                                             # its parapet
    # the east part, round a court under glass
    g = (25.8, 29.9, 7.8, 12.3)
    add([(19.4, 4.1), (g[0], 4.1), (g[0], 13.2), (24.8, 15.4), (19.4, 17.0)], 0, 10.5)
    add([(g[0], 4.1), (37.4, 6.4), (36.9, 9.0), (35.6, 13.9), (g[1], 13.6), (g[1], g[2]), (g[0], g[2])], 0, 10.5)
    box(*g, 0, 9.6)
    add([(g[0], g[3]), (g[1], g[3]), (g[1], 13.6), (g[0], 13.2)], 0, 10.5)
    add([(23.7, 15.0), (32.7, 15.9), (32.5, 20.2), (20.1, 18.8)], 0, 12.2)              # higher terrace, south-east
    # the north side: low white roof, then the guest floor in three blocks
    add([(0, 0.7), (10.9, 1.0), (10.9, 4.1), (a0, 5.6), (0, 6.0)], 0, 9.4)
    add([(11.2, -0.7), (22.0, -0.1), (20.6, 4.1), (11.0, 4.1)], 0, 13.5)
    add([(21.9, 1.1), (26.6, 1.4), (25.4, 4.1), (20.6, 4.1)], 0, 12.4)
    add([(26.6, -0.1), (33.2, 0.5), (37.6, 6.2), (25.4, 4.1)], 0, 13.5)
    add([(1.8, 20.2), (5.3, 19.4), (6.1, 21.7), (3.5, 22.6)], 0, 12.8)                  # the stair head
    # a low yard, and the small house behind it with its own court under glass
    add([(6.0, 19.2), (18.9, 17.2), (20.1, 18.8), (18.9, 21.4), (6.1, 21.4)], 0, 4.5)
    k = (8.9, 14.5, 26.5, 30.0)
    add([(6.1, 21.4), (18.9, 21.4), (18.6, k[2]), (k[0], k[2]), (k[0], 31.5), (3.7, 23.2)], 0, 8.0)
    add([(k[1], k[2]), (18.6, k[2]), (18.2, 36.3), (11.9, 36.2), (k[0], 31.5), (k[0], k[3]), (k[1], k[3])], 0, 8.0)
    box(*k, 0, 7.2)
    ring = [(0, 0.7), (11.2, -0.7), (22, -0.1), (26.6, -0.1), (33.2, 0.5), (37.6, 6.2), (35.6, 13.9), (32.7, 15.9), (32.5, 20.2), (19.6, 19.8), (18.2, 36.3), (11.9, 36.2), (-1.4, 17.6)]
    mark = ['###########',
            '#.#.#.#.#.#',
            '###########',
            '..###.###..',
            '.#...#...#.',
            '#.#.#.#.#.#',
            '#...#.#...#',
            '#...###...#',
            '#....#....#',
            '#..#####..#']
    return {'o': [s.ring(ring)], 'p': p, 'v': 330, 'g': mark}
