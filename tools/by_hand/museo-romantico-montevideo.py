"""Casa de Antonio Montero, the Museo Romantico of Montevideo: two storeys round a court with an oval balcony.

Begun in 1778, enlarged in 1831, restored 1958-62 as part of the Museo Historico Nacional.
Measured: plan and heights, from Uruguay's open 10 cm surface model and orthophoto (IDEuy): main roof 9.9 m, court balcony
5.0 m, the room on the roof 14.3 m. The room, its terrace railing and the balcony show in photographs of the court; the street
front, with railings between piers, is known from a painting of the house that hangs in it, not from a photograph.
Estimated: the height of the piers on the street front. The taller buildings on two sides are other properties.

`along` runs with 25 de Mayo, east-north-east; `out` runs away from the street, south-south-east. The frame's origin is the middle
of the block, shared with museo-historico-nacional-montevideo (Casa Rivera), at its other end.
"""
import math


def draw(h):
    s = h.site(69, -34.90665, -56.2068)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    A0, A1, O0, O1 = -18.6, 2.4, -34.4, -7.5      # the house
    a0, a1, o0, o1 = -12.7, -2.6, -22.4, -12.6    # the court
    box(A0, A1, O0, o0, 9.9)
    box(A0, A1, o1, O1, 9.8)
    box(A0, a0, o0, o1, 9.9)
    box(a1, A1, o0, o1, 9.9)
    # The balcony round the court, cut out in an octagon.
    ca, co, r = -7.4, -17.5, 3.9
    ang = [math.radians(22.5 + 45 * k) for k in range(9)]
    inner = [(ca + r * math.cos(t), co + r * math.sin(t)) for t in ang]

    def edge(t):
        c, d = math.cos(t), math.sin(t)
        k = min((a1 - ca) / c if c > 0 else (a0 - ca) / c, (o1 - co) / d if d > 0 else (o0 - co) / d)
        return (ca + k * c, co + k * d)
    corner = {0: (a1, o1), 2: (a0, o1), 4: (a0, o0), 6: (a1, o0)}
    for k in range(8):
        ring = [inner[k], edge(ang[k])] + ([corner[k]] if k in corner else []) + [edge(ang[k + 1]), inner[k + 1]]
        p.append(h.part(s.ring(ring), 4.5, 5.0))
    # The room on the roof, lit over the court, with its parapet.
    box(-13.3, -7.7, -28.5, -22.6, 14.2, 9.9)
    box(-13.5, -7.5, -28.7, -22.4, 14.6, 14.2)
    # The street front: cornice, parapet wall and piers.
    box(A0, A1, O0 - 0.4, O0, 9.9, 9.4)
    box(A0, A1, O0, O0 + 0.35, 10.6, 9.9)
    for i in range(6):
        a = A0 + 0.35 + i * (A1 - A0 - 0.7) / 5
        box(a - 0.35, a + 0.35, O0 - 0.1, O0 + 0.5, 11.3, 9.9)
    # The balconies of the upper floor.
    for i in range(5):
        a = A0 + (i + 0.5) * (A1 - A0) / 5
        box(a - 1.1, a + 1.1, O0 - 0.7, O0, 5.2, 4.9)
    mark = ['....####...',
            '....#..#...',
            '#.#.####..#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.##...##.#',
            '#.##...##.#']
    return {'o': [s.box(A0, A1, O0, O1)], 'p': p, 'v': 140, 'g': mark}
