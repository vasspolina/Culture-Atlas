"""An Lanntair, Stornoway: the arts centre on the corner of South Beach and Kenneth Street, by Ric Russell of Nicoll
Russell Studios, completed in 2006 (e-architect).

A round tower under a wide disc of a roof stands at the corner like a lighthouse. Beside it, on the harbour, runs a white front under a
steep slate slope; the slate comes down on the Kenneth Street side and the back as well, round a flat roof over the auditorium. At the back stand
the plain coloured walls of the galleries, one storey high, next to the glazed entrance.
Plan: OpenStreetMap's outlines of the building and of its upper roof. The roofs were checked on four dated aerials (Esri), each allowed for its lean.
Heights are estimated from a photograph of the harbour front, scaled by the tower's mapped width (8.8 m): the coloured drum 7.7 m, the
tower's roof 16 m, the slate ridge 12.6 m, the front eaves 9.2 m; from the back, the galleries 6.3 m and the eaves there 7.2 m.
A guess: how the slate folds at the north-east corner, and the two raised roof lights over the galleries, seen only from above.
Left out: the steel gate, the planters, the solar panels and the houses joined to the west.
`along` runs east with the harbour front (bearing 102), `out` south towards the harbour, from 58.2081 N, 6.3872 W.
"""
import math


def draw(h):
    s = h.site(102, 58.2081, -6.3872)
    ring = lambda pts, base, top, roof=0, shape='': h.part(s.ring(pts), base, top, roof, shape)
    drum = lambda r, base, top: h.part(s.circle(15.2, 3.4, r), base, top)

    # The body up to the eaves of the back and of Kenneth Street, then the slate rising to the flat roof
    eave = [(-10.9, 2.9), (10.4, 2.9), (20.7, -3.1), (5.1, -31.8), (1.9, -30.9), (.4, -25.2), (-14.5, -20), (-13.6, -13.1)]
    flat = [(-9, 2.9), (10.4, 2.9), (12.7, -.6), (6, -17.4), (5.4, -17.2), (4.6, -17), (-11.3, -13.1), (-11.2, -12.5)]
    p = [ring(eave, 0, 7.2)]
    n = 9
    for i in range(n):
        f = (i + .5) / n
        p.append(ring([(a + (c - a) * f, b + (d - b) * f) for (a, b), (c, d) in zip(eave, flat)], 7.2 + 5.4 * i / n, 7.2 + 5.4 * (i + 1) / n))
    # The harbour front: a white ground floor, the glazed floors a little behind it, the slate slope
    p += [ring([(-10, 2.9), (10.9, 2.9), (10.9, 8.2), (-10, 8.2)], 0, 3.2), ring([(-10, 2.9), (10.9, 2.9), (10.9, 7.4), (-10, 7.4)], 3.2, 9)]
    front = ring([(-10, 2.9), (10.9, 2.9), (10.9, 8.2), (-10, 8.2)], 9, 12.6, 3.4, 'skillion')
    front[5] = 192
    p.append(front)
    # The galleries at the back and their two roof lights
    p.append(ring([(-15.6, -25.4), (-2.1, -29.6), (1.9, -30.9), (.4, -25.2), (-14.5, -20)], 0, 6.3))
    p += [ring([(a - 3.1, o - 1.2), (a + 1.9, o - 2.8), (a + 3.1, o + 1.2), (a - 1.9, o + 2.8)], 6.3, 7.1) for a, o in ((-8.2, -25.2), (-2.6, -26.9))]
    # The tower: coloured drum, a ring of windows, the dark louvred stage, the wide roof
    p += [drum(4.4, 0, 7.7), drum(4.1, 7.7, 10.2), drum(4.3, 10.2, 14.7), drum(3.9, 14.7, 15.3), drum(5.1, 15.3, 16)]

    turn = [(15.2 + 4.4 * math.cos(math.radians(d)), 3.4 + 4.4 * math.sin(math.radians(d))) for d in range(150, -61, -15)]
    o = [(-10, 8.2), (10.9, 8.2)] + turn + [(20.7, -3.1), (5.1, -31.8), (1.9, -30.9), (-15.6, -25.4), (-13.6, -13.1), (-10.9, 2.9)]
    # The tower with its wide roof, and the harbour front under the slate.
    mark = ['....#######',
            '......###..',
            '.....#####.',
            '...#.#####.',
            '.###.#####.',
            '####.#.#.#.',
            '####.#####.',
            '...#.#####.',
            '####.#####.',
            '####.#####.']
    return {'o': [s.ring(o)], 'p': p, 'v': 335, 'g': mark}
