"""Gimhae National Museum, Gimhae (completed 1997, opened July 1998), with its education building, Gayanuri.

A square hall of rust-coloured steel over black brick stands turned inside a broken ring, also of black brick, 100 m across; the
square rings a court with a raised slab on four piers over it. The ring opens to the hillside on the north-east. Gayanuri, to the south-west, is a long hall
with a curved low wall towards the street.
Plan: OpenStreetMap (relation 13274528) for the ring, the Esri picture for the square, the links and the roofs, moved 3.9 m
east and 3.5 m south to fit it. No height is published: all are estimated from photographs of the street side and a view
from the hill opposite (Wikimedia Commons), against the doors, steps and storeys: ring 9.5 m, square 13 m, slab 17.5 m, Gayanuri 13 m.
The ground is taken as level with the ring's western foot. Left out: the tall free-standing sign by the gate, the bridge, the terraces and the garden.
Materials, storeys (three above ground, one below) and dates: Seoul Shinmun, 1998 and 2017, and the Encyclopedia of Korean Culture.
`along` runs east, `out` runs south.
"""


def draw(h):
    s = h.site(90, 35.2428, 128.8734)
    part = h.part
    p = []

    def m(pts):
        return s.ring([(a + 3.9, o + 3.5) for a, o in pts])

    # The ring, broken at the north-east, with the deeper rooms on the south.
    ca, co = 12.9, 1
    p.append(part(s.arc(ca, co, 46, 50, -43, 135, 40), 0, 9.5))
    p.append(part(s.arc(ca, co, 46, 50, 135, 276, 34), 0, 9.5))
    import math
    south = [(ca + 46.2 * math.cos(math.radians(d)), co + 46.2 * math.sin(math.radians(d))) for d in range(52, 137, 6)]
    south = [q for q in south if q[1] > 34]
    p.append(part(s.ring([(47, 34.2)] + south + [(-17, 34.2)]), 0, 9.5))
    # The square round its court, its upper band of steel standing just proud, and the slab on its piers.
    W, N, E_, S = (-26, -16.8), (10, -38.5), (31.2, -2.4), (-5.4, 19.6)
    c = (sum(q[0] for q in (W, N, E_, S)) / 4, sum(q[1] for q in (W, N, E_, S)) / 4)

    def sq(f):
        return [(c[0] + (a - c[0]) * f, c[1] + (o - c[1]) * f) for a, o in (W, N, E_, S)]

    inner = sq(0.5)
    outer = sq(1)
    for i in range(4):
        j = (i + 1) % 4
        p.append(part(m([outer[i], outer[j], inner[j], inner[i]]), 0, 13))
    p.append(part(m(inner), 0, 11))
    p.append(part(m(sq(0.36)), 11, 16))
    for a, o in sq(0.47):
        p.append(part(m([(a - 1, o - 1), (a + 1, o - 1), (a + 1, o + 1), (a - 1, o + 1)]), 11, 16.4))
    p.append(part(m(sq(0.54)), 16.4, 17.6))
    # The links from the ring to the square: west, north-west and east.
    p.append(part(m([(-39, -9.5), (-27, -17.2), (-20.5, -6.4), (-37.5, 2)]), 0, 9.5))
    p.append(part(m([(-37.5, 2), (-20.5, -6.4), (-14, 4.4), (-32.5, 14.5)]), 0, 7.5))
    p.append(part(m([(22.5, -17), (43.5, -31), (48, -26.5), (26, -11.5)]), 0, 8.5))
    # Gayanuri: the hall, the raised strip of roof along the street side, the lower front and its curved wall.
    g = h.site(90, 35.24192, 128.87292)
    p.append(part(g.box(-3, 12.4, -40.5, 17), 0, 12))
    p.append(part(g.ring([(-8, -40.8), (-2.6, -40.8), (-1.6, 32.5), (-6.2, 32.5)]), 11.8, 13))
    p.append(part(g.box(-7.4, -3, -40.5, 17), 0, 11.8))
    for o in (24, 31):
        p.append(part(g.box(-5.6, -3, o - 0.6, o + 0.6), 0, 11.8))
    p.append(part(g.box(-11.2, -7.4, -35, 17), 0, 8.5))
    p.append(part(g.ring([(-11.2, -31), (-14.4, -30.5), (-17.2, -24.5), (-18.4, -17.5), (-18, -10.5), (-16.4, -4.5), (-13.6, 0), (-11.2, 0)]), 0, 6))
    p.append(part(g.box(12.4, 15.4, -28, 5), 0, 7))
    o = [s.circle(ca, co, 50, 48), g.ring([(-11.2, -35), (-8, -40.5), (12.4, -40.5), (12.4, 17), (-1.8, 17), (-1.6, 32.5), (-6.2, 32.5), (-7, 17), (-11.2, 17), (-11.2, 0),
                                          (-16.4, -4.5), (-18.4, -17.5), (-14.4, -30.5)])]
    # The plan it is known by: the ring, open at one corner, and the square turned inside it.
    mark = ['...####....',
            '.##....#...',
            '.#...#...#.',
            '#...###...#',
            '#..##.##..#',
            '#.##...##.#',
            '#..##.##..#',
            '#...###...#',
            '.#...#...#.',
            '.##.....##.',
            '...#####...']
    # From the street in the south-west.
    return {'o': o, 'p': p, 'v': 50, 'g': mark}
