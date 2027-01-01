"""The Gaiety Theatre and Opera House, Douglas: Frank Matcham's theatre of 1900 on Harris Promenade, three gabled bays over an iron and glass porch.

The record names the Gaiety and the Villa Marina together; the pin stands on the theatre, and only the theatre is drawn
(the Villa Marina's hall, arcade and colonnade are other buildings to the north).
Plan: OpenStreetMap's outline of the theatre (way 59285946, from the island government's aerial imagery), 18.5 by 59 m, which
the Esri aerial matches. No height is published. Read from the photographs of the front, against the people at the doors and
the five storeys of the Sefton hotel next door: the ground floor 4.5 m, the cornice about 13 m, the two side gables about
15.5 m, the middle pediment about 17.5 m, the two small roofs behind the side gables about 18 m. Estimated: the hall behind
(13.5 m walls, ridge 16.5 m) and the stage house at the back (17 m), from the even shadow the long roof throws on the arcade
in the aerial; the porch's depth (4 m).
Left out: the lettering, the urns and flagpoles, the cresting of the two small roofs.
`along` runs north-north-east (bearing 14.4) with the front, `out` runs to the promenade and the sea.
"""


def draw(h):
    s = h.site(14.4)
    left = lambda o: -8.2 - 2.5 * (o + 29.7) / 59.4       # the south side wall
    right = lambda o: 10.1 - 1.9 * (o + 29.3) / 59        # the north side wall

    def slab(o0, o1, a0=0, a1=1):
        """Between two depths, from share a0 to share a1 of the width."""
        at = lambda o, t: (left(o) + (right(o) - left(o)) * t, o)
        return s.ring([at(o0, a0), at(o0, a1), at(o1, a1), at(o1, a0)])

    p = [
        h.part(slab(-29.5, -17), 0, 17),                               # the stage house
        [[slab(-17, 21)], 0, 16.5, 3, 'gabled', None, 0],               # the hall
        h.part(slab(21, 29.7), 0, 13),                                 # the front
        [[slab(21, 29.7, 0, 0.32)], 13, 15.5, 2.5, 'gabled', None, 0],  # the side gables
        [[slab(21, 29.7, 0.68, 1)], 13, 15.5, 2.5, 'gabled', None, 0],
        [[slab(21, 29.7, 0.32, 0.68)], 13, 17.5, 3, 'gabled', None, 0], # the middle pediment
        [[slab(22, 25.5, 0.07, 0.25)], 13, 18, 3, 'pyramidal', None, 0],
        [[slab(22, 25.5, 0.75, 0.93)], 13, 18, 3, 'pyramidal', None, 0],
        h.part(s.box(-10.3, 7.9, 29.7, 33.7), 4.2, 4.7),               # the porch
    ]
    for i in range(6):
        p.append(h.part(s.circle(-10 + 17.6 * i / 5, 33.4, 0.15, 8), 0, 4.2))
    o = [(8.2, 29.7), (10.1, -29.3), (-8.2, -29.7), (-9.3, -4.6), (-10.7, 29.7), (-1.8, 29.6)]
    # The three gables over the porch.
    mark = ['.....#.....',
            '....###....',
            '.#.#####.#.',
            '###########',
            '###########',
            '##.#...#.##',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [s.ring(o)], 'p': p, 'v': 284, 'g': mark}
