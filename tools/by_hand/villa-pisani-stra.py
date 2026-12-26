"""Villa Pisani, Stra (Girolamo Frigimelica and Francesco Maria Preti, 1721 to 1756), on the Brenta canal.

Plan: OpenStreetMap's outline and two courts: about 79 by 56 m. No published height was found: the heights are estimated
from the two fronts, scaled by that width (Wikimedia Commons, "Città di Stra - Villa Pisani - Facciata ..." for the road
side, "... La facciata posteriore, vista del parco.jpg" for the park side), which agree to about a metre: end pavilions
with small pediments, cornice 13 m; long ranges with a parapet; the middle with its cornice at 19 m and pediment to
24.5 m. The roofs, and the tall middle running through from front to front between the courts, are from the straight-down
aerial (Esri World Imagery). Statues are left out, and so are the stables, the maze and the other garden buildings, which
stand apart in the park. `along` runs north-east with the road front, bearing 50; `out` runs to the road and the canal.
"""


def draw(h):
    s = h.site(50, 45.4082, 12.0125)
    part = h.part
    west = [(-18.9, -21.9), (-19.0, 1.0), (-2.8, 1.2), (-2.7, -21.8)]
    east = [(12.3, -21.4), (12.4, 1.3), (28.7, 1.2), (28.6, -21.5)]
    p = [[[s.box(-34.4, 44.4, -37.7, 18.4), s.ring(west), s.ring(east)], 0, 13.2, 0, '', None, 0]]
    # The low tiled roofs of the ranges round the courts, behind the parapets.
    for a0, a1, o0, o1 in ((-33.6, -19.2, -36.8, 17.4), (28.9, 43.6, -36.8, 17.4),
                           (-33.6, -6.5, 1.4, 17.4), (16.5, 43.6, 1.4, 17.4),
                           (-33.6, -6.5, -36.8, -22.0), (16.5, 43.6, -36.8, -22.0)):
        p.append(part(s.box(a0, a1, o0, o1), 13.2, 16.6, 3.4, 'hipped'))

    def pediment(a0, a1, o0, o1, base, top, rise):
        # a gable whose face is the building's front: the ridge runs back from it
        ridge_across = 1 if a1 - a0 > o1 - o0 else 0
        p.append([[s.box(a0, a1, o0, o1)], base, top, rise, 'gabled', None, ridge_across])
    # The parapets, and the end pavilions with their small pediments, on both fronts.
    for o0, o1 in ((17.6, 18.4), (-37.7, -36.9)):
        p.append(part(s.box(-22.4, -6.5, o0, o1), 13.2, 14.8))
        p.append(part(s.box(16.5, 32.4, o0, o1), 13.2, 14.8))
    for a0, a1 in ((-34.6, -22.4), (32.4, 44.6)):
        pediment(a0, a1, 14.4, 18.8, 0, 16.0, 2.8)
        pediment(a0, a1, -38.1, -33.7, 0, 16.0, 2.8)
    # The tall middle: a pedimented block on each front, and the ballroom between the courts that joins them.
    pediment(-6.5, 16.5, 1.2, 19.2, 0, 24.5, 5.3)
    pediment(-6.5, 16.5, -38.2, -21.7, 0, 24.5, 5.3)
    pediment(-2.8, 12.3, -21.8, 1.3, 0, 23.0, 3.8)
    # The balcony on its figures, over the road door.
    p.append(part(s.box(-6.5, 16.5, 19.2, 20.4), 5.6, 6.8))
    o = [s.ring([(-34.4, 18.4), (-34.4, 7.1), (-38.3, 7.1), (-38.3, -0.1), (-34.3, -0.1), (-34.3, -37.7), (44.4, -37.6), (44.4, 18.5)]),
         s.ring(west), s.ring(east)]
    # Its mark: the wide front, low at the sides, with the pediment over the middle.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#.#.#...',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########',
            '#.###.###.#']
    # Seen from the road along the canal, almost square to the front.
    return {'o': o, 'p': p, 'v': 335, 'g': mark}
