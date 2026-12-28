"""Collezione Maramotti, Via Fratelli Cervi 66, Reggio Emilia: the first Max Mara factory, designed in 1957 by Antonio Pastorini and Eugenio Salvarani,
extended twice in the 1960s and turned into a museum by Andrew Hapgood, 2003 to 2007. A long block of three storeys, its two upper ones wrapped in screens and
standing out over a brick ground floor; two brick stair towers with rounded corners on the east side, a wide entrance cut through the block between them, and a
wing to the west.

Measured, from Emilia-Romagna's building survey (as EUBUCCO publishes it): every outer wall, and the heights 12 m for the block and the wing, 14 and 11 for
the wing's end, 15 for the tower beside it. The 2025 aerial agrees in plan and places the raised middle of the roof, the hipped roof to the north and
the skylight on it.
Read from photographs against the 12 m: the upper floors start at 4.2 m, the entrance cut is about 9 m wide and 8.2 high; the brick towers 11.5
(the survey says 10, but both photographs of that side show them nearly as high as the block).
Estimated: how far the upper floors stand out (1.6 m at the front, 0.8 at the sides), the rise of the hipped roof, the raised middle's height, 1.6 m over
the roof.
Left out: the other brick building to the west, across the garden, and plant on the roof.

`along` runs east-south-east (bearing 105.1), `out` south-south-west, away from Via Fratelli Cervi.
"""
import math


def draw(h):
    s = h.site(105.1, 44.7080874, 10.6014158)
    r, b, part = s.ring, s.box, h.part
    F, T, M = 4.2, 12, 8.2           # underside of the upper floors, roof, top of the entrance cut

    def tower(a0, a1, o0, o1, c=1.8):
        """A box with rounded outer corners."""
        q = [(a0, o0)]
        for x, y, d0 in ((a1 - c, o0 + c, -90), (a1 - c, o1 - c, 0)):
            q += [(x + c * math.cos(math.radians(d0 + i * 18)), y + c * math.sin(math.radians(d0 + i * 18))) for i in range(6)]
        return r(q + [(a0, o1)])
    n, m = -4, 5                      # the cut runs from n to m
    p = [part(b(-12.1, 12.3, -37.6, n), 0, F), part(r([(-12.1, m), (12, m), (11, 36.5), (-34.9, 36.3), (-33.5, 16.1), (-12.1, 16.3)]), 0, F),
         part(r([(-12.9, -39.2), (13.1, -39.2), (13.5, n), (-13, n)]), F, M), part(r([(-13.1, m), (12.7, m), (11.8, 37.3), (-34.9, 37.1), (-33.5, 16.1), (-13.2, 16.3)]), F, M),
         part(b(-8.5, 8.5, n, m), 0, M),
         part(r([(-12.9, -39.2), (13.1, -39.2), (13.7, -17.3), (11.8, 37.3), (-34.9, 37.1), (-33.5, 16.1), (-13.2, 16.3)]), M, T),
         # roof
         part(r([(-12.9, -39.2), (13.1, -39.2), (13.6, -11), (-13, -11)]), T, 13.8, 1.8, 'hipped'), part(b(-8.2, 8.8, -24.6, -18), T, 13.9),
         part(b(-8.4, 8.4, -10.5, 29.5), T, 13.6),
         # brick stair towers
         part(tower(13.2, 18.3, -25, -17.4), 0, 11.5), part(tower(14.8, 18.4, 6.5, 18.4), 0, 11.5), part(b(12.3, 14.8, 9.9, 13.2), 0, 11.5),
         # end of the west wing
         part(r([(-56.4, 16.1), (-33.5, 16.1), (-34.9, 37.1), (-57.6, 37.5)]), 0, 14), part(r([(-57.6, 37.5), (-34.9, 37.1), (-34.8, 44.1), (-57.7, 43.7)]), 0, 11),
         part(r([(-43.7, 7.8), (-33.6, 7.7), (-33.5, 16.1), (-42.3, 16.2), (-42.4, 14.1), (-43.7, 14.4)]), 0, 15)]
    o = [(-12.8, -39.2), (13.1, -39.2), (13, -25), (18.3, -24.7), (18, -17.6), (13.7, -17.3), (12.7, 9.8), (15, 10), (14.9, 6.5), (18.4, 6.5), (18.1, 18.4), (14.6, 18.5), (14.9, 13.1), (12.7, 13.3),
         (11.8, 37.3), (-34.9, 37.1), (-34.8, 44.1), (-57.7, 43.7), (-56.4, 16.1), (-42.3, 16.2), (-42.4, 14.1), (-43.7, 14.4), (-43.7, 7.8), (-33.6, 7.7), (-33.5, 16.1), (-13.2, 16.3)]
    return {'o': [r(o)], 'p': p, 'v': 235,
            'g': ['###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '.#########.',
                  '.#..#.#..#.',
                  '.####.####.']}
