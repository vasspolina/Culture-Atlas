"""Galleria d'Arte Moderna Ricci Oddi, Via San Siro 13, Piacenza (Giulio Ulisse Arata, 1924 to 1931, on the site of the
convent of San Siro).

The brick gallery: a tall front with the round entrance hall and its glass dome behind it, a long block of top-lit
rooms, and a star of eight halls round a domed octagon; beside it the arcaded cloister that leads in from the street,
and the brick loggia that runs east from the front. Sources: the drone photograph of the Politecnico di Milano's survey
lab (labmgf.dica.polimi.it), photographs of the front (scopripiacenza.it, whichmuseum, riccioddi.it), the Esri aerials.

Plan: OpenStreetMap's outline, which matches the drone picture (its corners return within about 2 m); the skylights are
placed from that picture and made symmetrical. Heights from the region's survey map (through EUBUCCO v0.2): front 10.1,
entrance hall 9, its lantern 11, halls 5.8. The front measures about 11 on two head-on photographs; 10.6 is drawn.
Estimated: the loggia (6.1, six tenths of the front), the cloister roofs (3.9 to 5.2), the domes' rise, the skylights'
height, the number of columns. Left out: the plastered convent house on the street and the arch that joins it (it also holds an arts society), the
pavilion at the loggia's far end (no photograph), the air-conditioning plant, the reliefs, steps and garden.
`along` runs east-south-east with the front, `out` to the south-south-west, away from it.
"""
import math


def draw(h):
    s = h.site(107.1, 45.0486, 9.69215)
    b, r, P = s.box, s.ring, h.part
    C = -1.35                                                      # the axis of the halls
    halls = [(-10.9, -9.7), (-10.9, 16.8), (-10.8, 18.2), (-14.2, 21.3), (-14.2, 22.8), (-12.8, 24.3), (-12.8, 24.9), (-16.5, 24.9),
             (-18.6, 27.2), (-18.5, 34.6), (-16.2, 36.9), (-13.7, 36.8), (-13.6, 38.5), (-15.3, 40.1), (-15.3, 41.7), (-12, 44.9),
             (-8.7, 44.9), (-8.8, 50.1), (-7.8, 51.3), (-4.1, 51.3), (-2.9, 50.2), (-2.9, 48.9), (.4, 48.9), (.3, 50.2), (1.3, 51.2),
             (4.9, 51.3), (6.2, 50.1), (6.1, 44.8), (9.4, 44.9), (12.7, 41.6), (12.8, 40.2), (10.2, 37.6), (10.3, 36.9), (13.7, 36.8),
             (15.9, 34.6), (15.9, 27.3), (13.3, 24.9), (10.1, 24.8), (10.1, 24.2), (13, 21.6), (13.1, 20.6), (9.3, 16.7), (8.1, 16.8),
             (8.1, -9.8)]
    front = [(-7.7, -28.5), (7.3, -28.5), (7.3, -24.4), (-7.7, -24.4)]
    entry = [(-7.7, -24.4), (7.1, -24.4), (6.8, -9.8), (-8, -9.8)]
    p = [P(r(halls), 0, 5.8),
         P(r(front), 0, 10.6), P(r(entry), 0, 9), P(r(entry), 9, 10.2, 1.2, 'hipped'),
         P(s.circle(-.2, -17.8, 4, 24), 9, 10.7), P(s.circle(-.2, -17.8, 3, 24), 10.7, 12, 1.1, 'dome')]
    # The octagon in the middle of the star, tiled, with a round glass lantern.
    octa = r([(C + 5.4 * math.cos(math.radians(22.5 + 45 * i)), 30 + 5.4 * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)])
    p += [P(octa, 5.8, 6.3), P(octa, 6.3, 8.3, 2, 'pyramidal'), P(s.circle(C, 30, 2.5, 24), 6.3, 8.7, 1, 'dome')]

    # The glass roofs over the rooms: half width along, half depth out, turned by an angle.
    def light(a, o, w, d, turn=0, shape='gabled'):
        t = math.radians(turn)
        q = [(a + x * math.cos(t) - y * math.sin(t), o + x * math.sin(t) + y * math.cos(t)) for x, y in ((-w, -d), (w, -d), (w, d), (-w, d))]
        p.append(P(r(q), 5.8, 7.1, .8, shape))
    for m in (-1, 1):
        light(C + m * 5.6, -5.7, 2, 2.7), light(C + m * 6.1, 1.5, 2, 2.4), light(C + m * 5.8, 10, 1.9, 3.4)
        light(C + m * 9.4, 19.9, 2.1, 3.3, m * 45), light(C + m * 13.1, 30.6, 2.3, 3.8, 0, 'hipped')
        light(C + m * 9.2, 39.4, 2.1, 3.3, -m * 45), light(C + m * 4.7, 47, 1.6, 2.4, 0, 'hipped')
        light(C + m * 5.6, 24.9, 1.3, 2, -m * 45), light(C + m * 5.6, 35.1, 1.3, 2, m * 45)
    light(C, .8, 1.9, 2.5), light(C, 17.8, 2.8, 1.9), light(C, 40.7, 2.6, 1.8)
    # The brick loggia east of the front: piers beside it, then paired columns.
    p += [P(r([(7.3, -27), (28.9, -25.5), (28.8, -23.1), (7.3, -24.4)]), 4.2, 6.1)]
    p += [P(r([(9.5, -26.8), (11.3, -26.7), (11.3, -24.2), (9.5, -24.3)]), 0, 4.2), P(r([(27.6, -25.6), (28.9, -25.5), (28.8, -23.1), (27.6, -23.2)]), 0, 4.2)]
    for k in range(1, 6):
        a = 11.3 + 2.72 * k
        k1 = (a - 7.3) / 21.6
        p += [P(s.circle(a, -26.7 + 1.5 * k1, .22, 8), 0, 4.2), P(s.circle(a, -24.7 + 1.3 * k1, .22, 8), 0, 4.2)]
    # The cloister: four walks under lean-to roofs that fall to the court.
    W, X, E, X1, N, Y, S, Y1 = -32.3, -28.8, -10.9, -14.3, -14.6, -10.2, 17.4, 14.5
    for ring, falls in (([(W, N), (X, Y), (X, Y1), (W, S)], 107.1), ([(W, N), (E, N), (X1, Y), (X, Y)], 197.1),
                        ([(E, N), (E, S), (X1, Y1), (X1, Y)], 287.1), ([(W, S), (X, Y1), (X1, Y1), (E, S)], 17.1)):
        q = P(r(ring), 3.1, 5.2, 1.3, 'skillion')
        q[5] = falls
        p.append(q)
    p += [P(b(W, W + .4, N, S), 0, 3.1), P(b(W, E, N, N + .4), 0, 3.1)]
    cols = [(X + .3, Y + .3 + 24.1 * i / 9) for i in range(10)] + [(X1 - .3, Y + .3 + 24.1 * i / 9) for i in range(10)]
    cols += [(X + .3 + 13.9 * i / 5, o) for i in range(1, 5) for o in (Y + .3, Y1 - .3)] + [(W + .4 + 21 * i / 6, S - .4) for i in range(6)]
    p += [P(s.circle(a, o, .22, 8), 0, 3.1) for a, o in cols]
    o = [r(halls), r(front), r(entry), r([(W, N), (E, N), (E, S), (W, S)]),
         r([(7.3, -27), (28.9, -25.5), (28.8, -23.1), (7.3, -24.4)])]
    # Its mark: the front with its heavy doorway, the glass dome above and the loggia beside it.
    g = ['...###.....', '..#####....', '#########..', '#########..', '#.##.##.#..', '####.######', '###...#####', '###...##.#.', '###...##.#.', '###...##.#.']
    return {'o': o, 'p': p, 'v': 197.1, 'g': g}
