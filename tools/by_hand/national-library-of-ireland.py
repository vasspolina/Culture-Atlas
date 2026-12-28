"""The National Library of Ireland, Kildare Street, Dublin: a domed, horseshoe-shaped rotunda between two stone pavilions.

By Thomas Newenham Deane and Thomas Manly Deane, 1885-90 (Buildings of Ireland, reg. no. 50100219). That survey gives the form: an
E-shaped plan facing the Leinster House yard; in the middle a three-storey rotunda, its top storey set back, behind a half-round
Doric colonnade; two-storey links; two-storey pavilions with set-back attics; along Kildare Street a wing whose ends rise in the
same way over a lower middle. Plan: OpenStreetMap's outline and the aerial (Esri, 19 June 2025). Estimated from straight-on
photographs scaled by the plan, and agreeing with how far each edge leans on the aerial: colonnade 8 m, second storey 14.5 m, top
storey 19 m, crown of the roof 21 m, pavilion cornices 11.5 m, attics 15.5 m, their roofs 17 m. Less sure: the links' depth and the low
glazed roofs behind them, the back of the rotunda, the block behind the east pavilion. Left out: the brick book store to the
north-east, balustrades, statues. `along` runs with the yard front (bearing 107), `out` to the yard, from 53.341111 N, 6.254444 W.
"""
from math import cos, pi, sin


def draw(h):
    s = h.site(107, 53.341111, -6.254444)
    A, C = -3.9, 7      # middle of the horseshoe

    def shoe(r, back):
        """A half circle towards the yard with straight sides running back."""
        return s.ring([(A + r * cos(pi * i / 24), C + r * sin(pi * i / 24)) for i in range(25)] + [(A - r, back), (A + r, back)])

    p = [
        h.part(shoe(10.5, -10), 0, 14.5),
        h.part(shoe(9.7, -10), 14.5, 19),
        h.part(shoe(8.6, -9), 19, 20.2),
        h.part(shoe(6, -7), 20.2, 21),
        # The colonnade: its steps, columns, and the ring of roof they carry
        h.part(s.arc(A, C, 10.4, 14.9, 0, 180, 24), 0, 0.8),
        h.part(s.arc(A, C, 10.4, 14.2, 0, 180, 24), 6, 8),
        h.part(s.box(-21.4, -18.1, 5.5, 9.5), 6, 8), h.part(s.box(10.3, 13.9, 5.5, 9.5), 6, 8),
        # The links and the low roofs behind them
        h.part(s.box(-21.4, A - 10.5, 1, 5.5), 0, 12.5), h.part(s.box(A + 10.5, 13.9, 1, 5.5), 0, 12.5),
        h.part(s.box(-21.4, A - 10.5, -9, 1), 0, 9), h.part(s.box(A + 10.5, 13.9, -9, 1), 0, 9),
        # East pavilion, its pediment, attic and roof, and the block behind
        h.part(s.box(13.9, 28, 2, 17.7), 0, 11.5),
        h.part(s.box(17, 25, 16.3, 17.7), 11.5, 13.6),
        h.part(s.box(14.9, 27, 3, 16.3), 11.5, 17, 1.5, 'hipped'),
        h.part(s.box(13.9, 28, -16, 2), 0, 11.5),
        # Kildare Street wing: middle, then the two ends
        h.part(s.box(-34.8, -21.4, -8, 6), 0, 13.5, 2, 'gabled'),
        h.part(s.box(-36, -21.4, 6, 18.2), 0, 11.5),
        h.part(s.box(-32.7, -24.7, 16.8, 18.2), 11.5, 13.6),
        h.part(s.box(-35, -22.4, 7, 16.8), 11.5, 17, 1.5, 'hipped'),
        h.part(s.box(-36, -21.4, -18.1, -8), 0, 11.5),
        h.part(s.box(-35, -22.4, -17.1, -9), 11.5, 17, 1.5, 'hipped'),
    ]
    p[13][3], p[13][4], p[13][5] = 2.1, 'gabled', None
    p[13][6] = 1    # pediments face the yard
    p[18][3], p[18][4], p[18][6] = 2.1, 'gabled', 1
    for i in range(13):
        t = pi * (i + 0.5) / 13
        p.append(h.part(s.circle(A + 13.4 * cos(t), C + 13.4 * sin(t), 0.45, 8), 0.8, 6))
    front = [(A + 14.2 * cos(pi * i / 24), C + 14.2 * sin(pi * i / 24)) for i in range(4, 21)]
    o = [(28, -16), (28, 17.7), (13.9, 17.7), (13.9, 9.5), (10.3, 9.5)] + front + [(-18.1, 9.5), (-21.4, 9.5), (-21.4, 18.2), (-36, 18.2), (-36, -18.1),
         (-21.4, -18.1), (-21.4, -9), (A - 10.5, -9), (A - 10.5, -10), (A + 10.5, -10), (A + 10.5, -9), (13.9, -9), (13.9, -16)]
    # The rotunda between its pavilions, columns at its foot.
    mark = ['...#####...',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '..#######..',
            '..#######..',
            '###########',
            '##.......##',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    return {'o': [s.ring(o)], 'p': p, 'v': 17, 'g': mark}
