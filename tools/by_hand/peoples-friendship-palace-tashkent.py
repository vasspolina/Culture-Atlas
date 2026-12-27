"""Peoples' Friendship Palace (Xalqlar Do'stligi saroyi), Tashkent, opened in 1981, by Yevgeny Rozanov and others: a concrete
hall on a raised terrace, with tall piers under a deep overhanging cornice of rounded shells, and the auditorium's plain
block rising out of the roof.

Sources: OpenStreetMap way 528058882 (the terrace); Esri World Imagery of nine dates, of which the one of May 2023 looks
almost straight down (cornice, upper block, the three round rooflights); photographs of the front and of a corner by Uta
Gelbke (divisare.com) and of 1977-1989 (pastvu.com); Wikipedia and Divisare for the names and the year.

Measured from the imagery: cornice 98 by 105 m, upper block 64 by 69 m, and the terrace. Estimated: all heights, scaled in
the front photographs from the cornice's width (terrace 4.5 m, cornice's top 25 m, upper block 37 m), and the depth of the
wall behind the piers. OpenStreetMap's height of 3 m is the terrace's.
The shells were counted along the front (about 32); the piers stand at the rhythm of the front on all four sides.

`along` runs east along the front at bearing 93.5 and `out` south, away from the square, from the middle of the hall.
"""


def draw(h):
    s = h.site(93.5, 41.308542, 69.241250)
    part = h.part
    terrace = s.ring([(-61, -85), (71, -85), (71, -22), (62, -22), (62, 11), (71, 11), (71, 70), (-64, 70), (-64, 5), (-61, 5)])

    def shells(x, y, n, m):
        """The cornice's edge: a rectangle of half-sizes x, y with rounded shells, n along the front and m along the sides."""
        def side(a0, o0, a1, o1, k):
            L = ((a1 - a0) ** 2 + (o1 - o0) ** 2) ** 0.5
            da, do = (a1 - a0) / L, (o1 - o0) / L
            out = []
            for i in range(k):
                for t, d in ((0, 0.0), (0.2, 0.9), (0.5, 1.2), (0.8, 0.9)):
                    q = (i + t) * L / k
                    out.append((a0 + da * q + do * d, o0 + do * q - da * d))
            return out
        return side(-x, -y, x, -y, n) + side(x, -y, x, y, m) + side(x, y, -x, y, n) + side(-x, y, -x, -y, m)

    p = [
        part(terrace, 0, 4.5),
        part(s.box(-40, 53, -87.7, -85), 0, 3.0),                    # the steps up from the square
        part(s.box(-40, 53, -90.4, -87.7), 0, 1.5),
        part(s.box(-42.5, 42.5, -46, 46), 4.5, 19.0),                # the wall behind the piers
        part(s.box(-46.2, 46.2, -49.8, 49.8), 19.0, 20.8),
        part(s.ring(shells(47.7, 51.3, 32, 34)), 20.8, 25.0),
        part(s.box(-32, 32, -29, 40), 25.0, 37.0),
    ]
    for a in (-17.7, 0, 17.7):
        p.append(part(s.circle(a, -39.6, 4.8, 24), 25.0, 27.6))      # the round rooflights
        p.append(part(s.box(a - 3.9, a + 3.9, -49.3, -46), 4.5, 18.8))   # the three doors
    for i in range(10):
        a = -40.0 + i * 80 / 9
        for o0, o1 in ((-48.6, -46), (46, 48.6)):
            p.append(part(s.box(a - 0.8, a + 0.8, o0, o1), 4.5, 19.0))
    for i in range(11):
        o = -44.0 + i * 8.8
        for a0, a1 in ((-45.1, -42.5), (42.5, 45.1)):
            p.append(part(s.box(a0, a1, o - 0.8, o + 0.8), 4.5, 19.0))
    return {
        'o': [terrace],
        'p': p,
        'v': 183,
        'g': [
            '..#######..',
            '..#######..',
            '###########',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########',
        ],
    }
