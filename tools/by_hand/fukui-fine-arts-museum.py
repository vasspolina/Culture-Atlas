"""Fukui Fine Arts Museum (the prefectural museum, opened 1977; galleries enlarged and the studio wing added 1986, store
1991): a tall windowless hall, and beside it a broad flat roof standing far out over a raised court and the entrance.

Dates from the prefecture's plan for the museum (September 2025), which also prints the photograph of the opening year,
taken from high up on the south-east, that shows how the parts stand. The entrance from the street is in a second
photograph (museum.or.jp). Every edge comes from the aerial picture of Japan's mapping agency; OpenStreetMap's outline is
traced from another picture, lies about 2 m further north and misses the north end.
Estimated: the heights, from the 1977 photograph scaled by a person at the foot of the hall and checked against the
shadows: hall 12 m, broad roof 7.5 m with 6 m clear below, court 3.6 m. The north end's height comes from its shadow
alone; the studio wing's (8.5 m) is a guess, as are how far the walls stand back under the roof and the piers' places.
No source named the architect. `along` runs east (87 degrees), `out` runs south.
"""


def draw(h):
    s = h.site(87, 36.078533, 136.21525)
    b = lambda a0, a1, o0, o1, z0, z1: h.part(s.box(a0, a1, o0, o1), z0, z1)
    p = [
        # The hall, and its north end.
        b(-24.5, .8, -26.8, 22.7, 0, 12),
        b(-24.5, -.5, -34.8, -26.8, 0, 11.5),
        # The broad roof over the entrance, the walls under it, its piers, and the plant on top.
        b(.8, 37.4, -27.8, 3, 6, 7.5),
        b(.8, 33.5, -26.8, -7, 0, 6),
        b(35, 36.6, .4, 2, 0, 6), b(35, 36.6, -14, -12.4, 0, 6), b(27.2, 28.8, .4, 2, 0, 6), b(8, 9.6, .4, 2, 3.6, 6),
        b(3.5, 11.5, -17.5, -11.8, 7.5, 10), b(11.5, 27.5, -17, -12.5, 7.5, 9.5),
        # The raised court before it.
        b(6, 26, -7, 19.8, 0, 3.6),
        # The studio wing along the south side.
        b(-26.8, 29.8, 23, 31.7, 0, 8.5),
        b(1.8, 28, 20, 23, 0, 7.5),
    ]
    o = s.ring([(-24.5, -34.8), (-.5, -34.8), (-.5, -27.8), (37.4, -27.8), (37.4, 3), (26, 3), (26, 20), (28, 20), (28, 23), (29.8, 23), (29.8, 31.7), (-26.8, 31.7), (-26.8, 23), (-24.5, 23)])
    mark = ['######.....',
            '######.....',
            '###########',
            '###########',
            '######.#..#',
            '######.#..#',
            '#######...#',
            '########..#']
    return {'o': [o], 'p': p, 'v': 305, 'g': mark}
