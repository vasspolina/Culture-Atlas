"""Museu do Ingá (Palácio do Ingá, or Palácio Nilo Peçanha), Rua Presidente Pedreira 78, Niterói: a house of about 1860,
the seat of the state's governors from 1904 to 1975 (Museu do Ingá; Fundação de Arte de Niterói).

A long narrow house stands end-on to the street: a front of five windows under a parapet and a pediment, a columned
veranda on each side reached by a stair, two lower wings across its far end, and a run of rooms behind them.

Sources: photographs of the front and of the west side (Fundação de Arte de Niterói, Guia de Niterói, a postcard on
Flickr) and four dated Esri satellite pictures. Measured on the satellite pictures, brought into line with OpenStreetMap's
mapping of the lot and of the rear rooms: the plan, about 12.6 m across the front and 25 m deep, and the wings. Estimated
from the front photographs against that width: cornice 7.8 m, parapet 8.7 m, pediment 10.4 m. Seen only from above, so
their heights are guesses: the east wing, the rear rooms and the small block in the yard. The east veranda is seen only
from the street and is given the length of the west one. The pool in the yard is left out.

`along` runs east-south-east with the street, `out` runs back from it.
"""


def draw(h):
    s = h.site(99.5, -22.903722, -43.125417)
    P, b = h.part, s.box
    W, E, c = -8.2, 4.4, -1.9
    p = [
        # the front pavilion: plinth, wall, cornice, parapet, and the raised middle with its pediment
        P(b(W - 0.2, E + 0.2, -14.7, -10.4), 0, 0.8),
        P(b(W, E, -14.5, -10.4), 0, 7.4), P(b(W - 0.4, E + 0.4, -14.9, -10.2), 7.4, 7.8), P(b(W, E, -14.5, -10.4), 7.8, 8.7),
        P(b(c - 2.7, c + 2.7, -14.7, -13.6), 7.8, 9.3),
        P(s.ring([(c - 2.9, -14.8), (c + 2.9, -14.8), (c + 2.9, -13.6), (c - 2.9, -13.6)]), 9.3, 9.6),
        *[P(b(c - w, c + w, -14.7, -13.7), z, z + 0.27) for w, z in ((2.2, 9.6), (1.4, 9.87), (0.6, 10.14))],
        # the vases on its corners, the arched gables of its sides
        P(s.circle(W + 0.4, -14.1, 0.3, 10), 8.7, 9.8), P(s.circle(E - 0.4, -14.1, 0.3, 10), 8.7, 9.8),
        P(b(W, W + 0.5, -13.0, -10.6), 8.7, 9.5), P(b(E - 0.5, E, -13.0, -10.6), 8.7, 9.5),
        # the string course of the main floor with its window balconies
        P(b(W - 0.1, E + 0.1, -14.8, -14.5), 3.0, 4.1),
        # the house behind it
        P(b(W, E, -10.4, 11), 0, 9.2, 1.8, 'gabled'),
    ]
    for x0, x1, face in ((W - 2.3, W, W - 2.3), (E, E + 2.3, E + 2.3)):
        sgn = 1 if face < 0 else -1
        p += [P(b(x0, x1, -10.4, -0.8), 0, 3.2), P(b(x0, x1, -10.4, -0.8), 6.9, 7.5),
              P(b(min(face, face + sgn * 0.2), max(face, face + sgn * 0.2), -10.4, -0.8), 3.2, 4.1)]
        p += [P(b(face + sgn * 0.3 - 0.22, face + sgn * 0.3 + 0.22, o - 0.22, o + 0.22), 3.2, 6.9) for o in (-10.1, -7.1, -4.1, -1.1)]
        # the stair down towards the back
        p += [P(b(x0, x1, -0.8 + 1.1 * k, 0.3 + 1.1 * k), 0, 3.2 - 0.64 * (k + 1)) for k in range(4)]
    p += [
        # the west wing, the flat-roofed link, the east wing
        P(b(-28.6, -8.8, 11, 22.5), 0, 8.8, 2.0, 'gabled'),
        P(b(-8.8, 3, 11, 20), 0, 7.6),
        P(b(3, 24.4, 11, 22.4), 0, 8.6, 2.0, 'hipped'),
        # the rooms behind: passage, range, end block; the small block in the yard
        P(b(3.3, 7.5, 20, 32.5), 0, 6.2), P(b(7.5, 18.4, 22.4, 32.5), 0, 8.4, 1.8, 'gabled'),
        P(b(1.8, 18.6, 32.5, 46.3), 0, 7.4), P(b(2.4, 18.0, 33.1, 45.7), 7.4, 9.2, 1.8, 'hipped'),
        P(b(-10.5, -1.5, 26, 39), 0, 4.0),
    ]
    # Mark: the street front, pediment over five windows on a basement.
    g = ['.....#.....',
         '...#####...',
         '#..#####..#',
         '###########',
         '###########',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '###########',
         '###########',
         '#.#.#.#.#.#',
         '###########']
    o = s.ring([(W, -14.7), (E, -14.7), (E, -10.4), (E + 2.3, -10.4), (E + 2.3, 3.6), (E, 3.6), (E, 11), (24.4, 11), (24.4, 22.4),
                (18.6, 22.4), (18.6, 46.3), (1.8, 46.3), (1.8, 32.5), (3.3, 32.5), (3.3, 20), (-8.8, 20), (-8.8, 22.5), (-28.6, 22.5),
                (-28.6, 11), (W, 11), (W, 3.6), (W - 2.3, 3.6), (W - 2.3, -10.4), (W, -10.4)])
    return {'o': [o, b(-10.5, -1.5, 26, 39)], 'p': p, 'v': 165, 'g': g}
