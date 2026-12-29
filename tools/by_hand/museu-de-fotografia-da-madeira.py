"""Museu de Fotografia da Madeira, Atelier Vicente's, Rua da Carreira 43, Funchal: a pink two-storey house round a small court with one
rounded end, its street front opened on the upper floor by a loggia of three stone arches.

Plan: OpenStreetMap's outlines of the two pieces that surround the court, matched to the aerial (Esri), which shows the same court.
Heights are estimated from photographs of the street front and the court, scaled on the gate: first floor at 3.9 m, eaves 7.5 m,
ridges about 9.2 m. Guesses: the roofs of the east and south sides, seen only from above, and where the museum ends to the south;
the building behind it is left out. Left out too: the iron balustrade, the sign and the grilles.
`along` runs east-north-east (bearing 74.8) with the street, `out` runs south, away from it.
"""


def draw(h):
    s = h.site(74.8, 32.648915, -16.91031)
    p = [h.part(s.box(-3, -.4, -13.9, -9.4), 0, 2.8), h.part(s.box(1.6, 9.1, -13.9, -9.4), 0, 2.8),   # street range, with the gate
         h.part(s.box(-3, 9.1, -13.9, -9.4), 2.8, 3.9),
         h.part(s.box(4.2, 9.1, -13.9, -9.4), 3.9, 7.5),
         h.part(s.box(-3, 9.1, -13.9, -9.4), 6.5, 9.2, 1.7, 'gabled')]
    for a in (-2.7, -.5, 1.7, 3.9):                                                # piers of the loggia, front and back
        p += [h.part(s.box(a - .3, a + .3, -13.9, -13.3), 3.9, 6.5), h.part(s.box(a - .3, a + .3, -10, -9.4), 3.9, 6.5)]
    court = [(-2.2, -5.7), (-1.7, -5.3), (-1.3, -4.6), (-1.1, -3.3), (-1, -1.9), (-.3, -.7), (.8, -.5), (2.4, -.6), (3.5, -.8),
             (3.7, -1.3), (3.8, -2.1), (3.7, -3.1), (3.6, -4.5), (3.7, -5.2), (4, -5.7)]
    p += [h.part(s.ring([(3.6, -9.4), (9.7, -9.4), (11.9, 3.7), (7.3, 4.2), (7, -1.2), (4.7, -1.1), (4.1, -5.7)]), 0, 7.2),
          h.part(s.ring([(4, -9.4), (9.7, -9.4), (11.3, 0), (5, 0)]), 7.2, 8.8, 1.6, 'gabled'),
          h.part(s.ring([(-3, -9.4), (-2.2, -9.4)] + court + [(4.7, -1.1), (7, -1.2), (7.3, 6.7), (-2.5, 6.6)]), 0, 7.2),
          h.part(s.box(-2.4, 7.2, -.3, 6.6), 7.2, 9, 1.8, 'gabled')]
    o = [s.ring([(-3, -13.9), (9.1, -13.9), (11.9, 3.7), (7.3, 4.2), (7.3, 6.7), (-2.5, 6.6)]),
         s.ring([(-2.2, -9.4)] + court + [(3.6, -9.4)])]
    return {'o': o, 'p': p, 'v': 178, 'g': [
        '###########',
        '###########',
        '#..##.##..#',
        '#...#.#...#',
        '#...#.#...#',
        '#...#.#...#',
        '###########',
        '###########',
        '#.###.###.#',
        '#.###.###.#',
        '#####.#####']}
