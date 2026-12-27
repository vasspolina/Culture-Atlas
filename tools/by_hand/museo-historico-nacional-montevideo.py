"""Casa de Fructuoso Rivera, seat of the Museo Historico Nacional in Montevideo: a corner house with an octagonal lookout.

Begun about 1800; the lookout was added in 1865 and the fronts were redesigned by the engineer Juan Antonio Capurro, 1867-71
(Spanish Wikipedia). Measured: plan and heights, from Uruguay's open 10 cm surface model and orthophoto (IDEuy): roof
8.3 to 9.3 m above the falling street, drawn at 9.0; roofs over the two courts 10.9 and 9.9 m; lookout about 22 m, its cap 24 m.
Estimated from two photographs of the corner: the level of the lookout's balcony, the piers on the roof line, the street balconies.
The museum has other houses too (Casa Montero has its own drawing); this one is its main address, Rincon 437.

`along` runs with Rincon, east-north-east; `out` runs to Rincon, south-south-east. The origin is the middle of the block,
shared with museo-romantico-montevideo.
"""
import math


def draw(h):
    s = h.site(69, -34.90665, -56.2068)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def octagon(r, base, top, roof=0, shape=''):
        c = r / math.cos(math.radians(22.5))
        ring = s.ring([(2.4 + c * math.cos(math.radians(22.5 + 45 * k)), 34.2 + c * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)])
        p.append(h.part(ring, base, top, roof, shape))

    A0, A1, O0, O1 = -18.9, 23.0, 24.4, 45.3
    box(A0, A1, O0, O1, 9.0)
    # Cornice on the two streets, and the piers of the roof railing.
    box(A0, A1 + 0.4, O1, O1 + 0.4, 9.0, 8.5)
    box(A1, A1 + 0.4, O0, O1, 9.0, 8.5)
    box(A0, A1, O1 - 0.3, O1, 9.4, 9.0)
    box(A1 - 0.3, A1, O0, O1 - 0.3, 9.4, 9.0)
    for i in range(11):
        a = A0 + 0.4 + i * (A1 - A0 - 0.8) / 10
        box(a - 0.35, a + 0.35, O1 - 0.6, O1 + 0.05, 10.2 if i < 10 else 10.7, 9.0)
    for i in range(5):
        o = O0 + 0.4 + i * (O1 - O0 - 0.8) / 5
        box(A1 - 0.6, A1 + 0.05, o - 0.35, o + 0.35, 10.2, 9.0)
    # The long balcony round the corner and the single ones on Misiones.
    box(13.0, A1 + 0.8, O1, O1 + 0.8, 4.9, 4.5)
    box(A1, A1 + 0.8, 40.3, O1, 4.9, 4.5)
    box(-14.0, 8.0, O1, O1 + 0.8, 4.9, 4.5)
    for o in (28.0, 32.2, 36.4):
        box(A1, A1 + 0.7, o - 1.2, o + 1.2, 4.9, 4.5)
    # The roofs over the two courts.
    box(5.8, 13.6, 29.6, 39.4, 10.9, 9.0)
    box(-14.4, -4.6, 28.7, 36.6, 9.9, 9.0)
    # The lookout: shaft, balcony, upper room, cornice and small cap.
    octagon(2.9, 9.0, 17.6)
    octagon(3.4, 17.6, 18.0)
    octagon(2.3, 18.0, 21.7)
    octagon(2.8, 21.7, 22.2)
    octagon(1.5, 22.2, 24.1, 1.5, 'pyramidal')
    mark = ['....#......',
            '...###.....',
            '...#.#.....',
            '..#####....',
            '...###.....',
            '#..###..#..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the crossing of Rincon and Misiones.
    return {'o': [s.box(A0, A1, O0, O1)], 'p': p, 'v': 294, 'g': mark}
