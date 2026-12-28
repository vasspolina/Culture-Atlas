"""Kunstmuseet Brundlund Slot, Aabenraa: the white castle with three eight-sided towers, and its gatehouse.

Begun after 1411, towers of the 16th century, given its present look by C. F. Hansen in 1805-07, gatehouse raised in 1825
(Trap Danmark, the listed-buildings register). Measured: the plan, OpenStreetMap's outline, with the towers completed as octagons
in it. Read off photographs from the south (dreamstime.com, clubsyd.dk) and the north-west (graenseforeningen.dk) against the
mapped widths: south-east tower 11.6 m to the eaves, south-west 10.4, north-west 12.4 (it looks tallest from the moat side),
gable 15.5, main eaves 10.5, corridor on columns 7.6 and 8.7, gatehouse 6.7 and 9.6. All are heights above the forecourt, give or
take half a metre; the bank falls to the moat on the north, which is not drawn. The curve at the foot of the gable is drawn
straight. Chimneys, flagpole, and the small sheds on the west side, which the map lacks, are left out.
`along` runs east by north (bearing 82.3), `out` south to the forecourt.
"""
import math


def draw(h):
    B = 82.3
    s = h.site(B, 55.039262, 9.414124)
    p = []

    def box(a0, a1, o0, o1, *r):
        p.append(h.part(s.box(a0, a1, o0, o1), *r))

    def plane(a0, a1, o0, o1, base, top, drop, down):
        q = h.part(s.box(a0, a1, o0, o1), base, top, drop, 'skillion')
        q[5] = round(down % 360, 1)
        p.append(q)

    def tower(a, o, r, eave):
        def oct8(r):
            return s.ring([(a + r * math.cos(math.radians(22.5 + 45 * i)), o + r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)])
        p.append(h.part(oct8(r), 0, eave))
        p.append(h.part(oct8(r + .4), eave, eave + 1.3, 1, 'pyramidal'))
    # Main block, its ridge running from the south gable to the north one.
    W, E, N, S, R = -20.4, -5.9, -15.8, -2.2, -13.15
    plane(W, R, N, S, 0, 15.5, 5, B + 180)
    plane(R, E, N, S, 0, 15.5, 5, B)
    # The corridor on the first floor, over a loggia with four columns.
    box(-16.4, -7, S, .1, 3.1, 7.6)
    plane(-16.4, -7, S, .3, 7.6, 8.7, 1.1, B + 90)
    for a in (-14.9, -12.8, -10.7, -8.6):
        p.append(h.part(s.circle(a, -.4, .35, 10), 0, 3.1))
    tower(-4.35, -.65, 3.8, 11.6)
    tower(-18.3, -1.3, 3.3, 10.4)
    tower(-21.6, -15.6, 3.9, 12.4)
    # The low link and the gatehouse with its passage.
    box(E, -.5, N, -12.5, 0, 2.6)
    box(-.5, 5.2, N, -9.55, 0, 2.9)
    box(8.1, 13.8, N, -9.55, 0, 2.9)
    box(-.5, 13.8, N, -9.55, 2.9, 6.7)
    p.append(h.part(s.box(-.8, 14.1, N - .3, -9.25), 6.7, 9.6, 2.9, 'hipped'))
    o = [(13.8, -15.8), (13.8, -9.55), (-.5, -9.55), (-.5, -12.5), (-5.8, -12.5), (-6.1, -4.3), (-3, -4.2), (-.9, -2.2), (-.8, .8), (-2.8, 2.9), (-5.8, 2.9), (-7.8, .8), (-7.9, .1),
         (-15.2, .1), (-17, 1.7), (-19.6, 1.7), (-21.3, 0), (-21.3, -2.6), (-20.4, -3.5), (-20.4, -12), (-23.1, -12), (-25.2, -14.1), (-25.2, -17.1), (-23.1, -19.2), (-20.1, -19.2), (-18, -17.1),
         (-18, -15.8)]
    mark = ['...#.......',
            '..###.##...',
            '########...',
            '##.#.#.#...',
            '########...',
            '##.#.#.#.#.',
            '########.##',
            '##.#.#.####',
            '##.#.#.#.##',
            '##.#.#.#.##']
    # From the forecourt, a little east of south.
    return {'o': [s.ring(o)], 'p': p, 'v': 342, 'g': mark}
