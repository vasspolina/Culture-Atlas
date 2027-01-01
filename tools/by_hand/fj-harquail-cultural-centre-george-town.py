"""F.J. Harquail Cultural Centre, Harquail Drive, George Town, Grand Cayman: the Harquail Theatre, given by Helen
Harquail in memory of her husband and opened in 1987, with the Studio Theatre beside it; the home of the Cayman
National Cultural Foundation.

The theatre is a long block of white scored walls with a level parapet, a low blue metal roof hipped behind it, and a
blue fly tower with a sloping top rising through the roof near the east end; a low wing with a blue roof stands
against the south side below the tower. The Studio Theatre is a separate square block to the east. Sources:
OpenStreetMap ways 80290252 (named F. J. Harquail Cultural Centre, 32.6 m by 23.9 m, used as the theatre's outline)
and 80290360 (the studio), Esri aerial imagery for the tower, the south wing and the studio, and photographs of the
pond side with the letters "the harquail theatre" (artscayman.org, caymancompass.com of 3 Dec 2024, mcalpineky.com)
and of the studio's door under the awning "Studio Theatre" (artscayman.org).

Published: none of the dimensions. From the mapped outlines: the plans. Read from the pond-side photographs against
the mapped length of that wall: the parapet 7.5 m, the roof's ridge about 9 m, the tower about 9.5 m long with its
top from 12.5 m on the east to 14.5 m on the west. The tower's depth, the south wing's height (taken as one storey,
4.5 m) and the studio's height (6 m, against its door) are looser; the entrance wing seen in the builder's
photographs could not be placed for certain and only the wing the aerial picture shows is drawn.

`along` runs east and `out` south from the record's pin, which is on the theatre.
"""


def draw(h):
    s = h.site(90)
    part = h.part
    P, u, n = (-19.5, -5.4), (0.935, -0.355), (0.355, 0.935)     # north-west corner; along the pond side; to the south

    def at(t, w):
        return (P[0] + u[0] * t + n[0] * w, P[1] + u[1] * t + n[1] * w)

    def box(t0, t1, w0, w1):
        return [at(t0, w0), at(t1, w0), at(t1, w1), at(t0, w1)]
    p = []
    theatre = s.ring([(-19.5, -5.4), (11.0, -17.0), (19.5, 5.3), (-11.1, 16.9)])
    p.append(part(theatre, 0, 7.5))
    p.append(part(s.ring(box(1.0, 31.6, 1.0, 22.9)), 7.5, 9.0, 1.5, 'hipped'))
    # The fly tower, its top falling to the east.
    p.append(part(s.ring(box(21.5, 31.0, 6.5, 17.5)), 7.5, 12.5))
    p.append(s.slope((at(31.0, 6.5), at(31.0, 17.5)), (at(21.5, 6.5), at(21.5, 17.5)), 12.5, 14.5))
    # The low wing on the south side.
    wing = s.ring(box(20.5, 30.5, 23.9, 32.5))
    p.append(part(wing, 0, 4.5, 1.0, 'gabled'))
    # The Studio Theatre.
    studio = s.ring([(39.0, -24.2), (46.0, -7.8), (28.8, -0.4), (21.7, -16.8)])
    p.append(part(studio, 0, 6.0))
    g = [
        '...........',
        '.####......',
        '.####......',
        '.####......',
        '.#########.',
        '###########',
        '###########',
        '###.#.#.#.#',
        '###.#.#.#.#',
        '###########',
        '###########',
    ]
    return {'o': [theatre, wing, studio], 'p': p, 'v': 180, 'g': g}
