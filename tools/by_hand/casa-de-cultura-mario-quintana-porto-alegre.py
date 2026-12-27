"""Casa de Cultura Mario Quintana, the former Hotel Majestic, Rua dos Andradas 736, Porto Alegre, by Theodor Wiederspahn,
begun in 1916: two pink blocks, seven and four storeys, on either side of a lane, joined over it by three bridges of open
galleries; the bridges at the two streets each carry a round terrace under a dome.

The outline, the three bridges and the two circles are OpenStreetMap's, which maps the house in parts by storeys. The
storeys, the glass roof over the north half of the lower block, the roof garden over its south half, the tiled roofs and the
domes were placed from photographs (the state government's two of the Rua Sete de Setembro front, several from the roof and
the lane) and satellite imagery.

No height is published. They are estimated from the state's photograph of the north front, scaled by people on the pavement:
lower block 16 m, higher block 21.3 m with its attic at 22.7 m, dome about 28 m. The south front, on Rua dos Andradas, was
seen only in part and is taken to repeat the north one. The rises of the tiled roofs are guesses.

along runs south-south-east, down the lane from Rua Sete de Setembro to Rua dos Andradas; out runs to the lower block.
"""
import math


def math_pt(a, o, r, deg):
    return a + r * math.cos(math.radians(deg)), o + r * math.sin(math.radians(deg))


def draw(h):
    B = 157.8
    s = h.site(B, -30.03128889, -51.23437222)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(part(s.box(a0, a1, o0, o1), base, top))

    def roof(a0, a1, o0, o1, base, top, shape='hipped'):
        p.append([[s.box(a0, a1, o0, o1)], base, top, round(top - base, 2), shape, B + 90, 0])

    N, S, W, E = -57.5, 12.5, 17.5, -15.0
    L0, L1 = -3.2, 5.7                                   # the lane
    east = [(N, L0), (N, E), (-45.1, E), (-45.1, -13.9), (-41.7, -13.9), (-41.7, E), (-35.3, E), (-35.3, -13.9),
            (-25.1, -13.9), (-25.1, E), (-4.3, E), (-4.3, -13.8), (5.3, -13.8), (5.3, E), (S, E), (S, L0)]
    # The higher block, its cornice, the attic at the two streets and the tiled roofs between.
    p.append(part(s.ring(east), 0, 21.3))
    box(N - 0.5, N + 6, E, L0 + 0.3, 21.3, 20.6)
    box(S - 6, S + 0.5, E, L0 + 0.3, 21.3, 20.6)
    box(N + 0.3, N + 8, E + 0.3, L0 - 1.6, 22.7, 21.3)
    box(S - 5, S - 0.3, E + 0.3, L0 - 1.6, 22.7, 21.3)
    roof(N + 8, -27, -13.7, L0 - 0.4, 21.3, 24.8)
    roof(-17, S - 5, -13.6, L0 - 0.4, 21.3, 24.8)
    box(-26, -18, -12.5, L0 - 0.8, 23.2, 21.3)
    # The lower block: a roof garden with its parapet to the south, the glass storey to the north.
    box(N, S, L1, W, 15.2)
    p.append([[s.box(-15.9, S, L1, W), s.box(-15.5, S - 0.5, L1 + 0.4, W - 0.4)], 15.2, 16.2, 0, '', None, 0])
    box(N, N + 2.5, L1, W, 16.2, 15.2)
    box(N - 0.5, N + 0.4, L1, W, 15.6, 15.0)
    box(S - 0.4, S + 0.5, L1, W, 15.6, 15.0)
    box(N - 0.1, N + 0.6, 9.4, 13.8, 17.4, 15.6)
    box(S - 0.6, S + 0.1, 9.4, 13.8, 17.4, 15.6)
    box(N + 3.5, -28.1, L1 + 4, W - 0.5, 20.8, 15.2)
    p.append([[s.box(N + 6, -28.1, L1 + 0.3, L1 + 4)], 15.2, 20.8, 4.4, 'skillion', B - 90, 0])
    box(-28.1, -15.9, L1, W, 19.6, 15.2)
    roof(-28.1, -15.9, L1, W, 19.6, 21.0)
    # The corner oriels beside the lane, capped by small domes on the lower block.
    for a in (N - 0.2, S + 0.2):
        p.append(part(s.circle(a, L1 + 1.3, 1.45, 8), 5.6, 16.4))
        p.append(part(s.circle(a, L1 + 1.3, 1.45, 16), 16.4, 17.6, 1.2, 'dome'))
        p.append(part(s.circle(a, L0 - 1.3, 1.45, 8), 5.6, 16.6))
    # The bridges at the streets: two open galleries, a storey with windows, the round terrace and its dome.
    for a, f in ((-51.3, -1), (6.45, 1)):
        o = 1.25

        def slab(b, t, r=6.1):
            # Between the two blocks, bowed out on the street and on the lane.
            w = 4.45
            x = [-w + w * i / 5 for i in range(11)]
            c = [math.sqrt(r * r - v * v) for v in x]
            ring = [(a + k, o + v) for k, v in zip(c, x)] + [(a - k, o + v) for k, v in reversed(list(zip(c, x)))]
            p.append(part(s.ring(ring), b, t))

        slab(8.4, 10.1)
        slab(12.2, 13.0)
        box(a - 3.9, a + 3.9, L0, L1, 20.0, 15.6)
        slab(15.4, 16.6)
        for d in (-4.6, 4.6):
            for v in (-1.6, 1.6):
                p.append(part(s.circle(a + d, o + v, 0.38, 8), 10.1, 15.4))
        p.append(part(s.circle(a, o, 5.6), 19.2, 20.2))
        p.append(part(s.circle(a, o, 6.2), 20.2, 21.6))
        for i in range(8):
            t = math_pt(a, o, 5.6, 22.5 + 45 * i)
            p.append(part(s.circle(t[0], t[1], 0.5, 8), 21.6, 24.2))
        p.append(part(s.circle(a, o, 6.3), 24.2, 25.0))
        p.append(part(s.circle(a, o, 5.9), 25.0, 26.2))
        p.append(part(s.circle(a, o, 5.2), 26.2, 26.9))
        p.append(part(s.circle(a, o, 4.3), 26.9, 27.5))
        p.append(part(s.circle(a, o, 4.3), 27.5, 28.4, 0.9, 'dome'))
        p.append(part(s.circle(a, o, 1.3, 16), 28.0, 29.3))
    # The bridge in the middle: galleries, a storey with windows and a flat roof.
    m0, m1 = -28.1, -15.9
    box(m0, m1, L0, L1, 10.0, 8.4)
    box(m0, m1, L0, L1, 13.0, 12.2)
    box(m0, m1, L0, L1, 21.5, 15.6)
    for a in (m0 + 0.6, m1 - 0.6):
        for v in (-0.35, 2.85):
            p.append(part(s.circle(a, v, 0.38, 8), 10.0, 15.6))
    outer = s.ring([(N, E), (S, E), (S, L0), (S - 1.8, L0), (S, 1.25), (S - 1.8, L1), (S, L1), (S, W), (N, W), (N, L1),
                    (N + 1.8, L1), (N, 1.25), (N + 1.8, L0), (N, L0)])
    # The domed bridge between the higher and the lower block, from Rua Sete de Setembro.
    mark = ['....###....',
            '...#####...',
            '####.#.##..',
            '#########..',
            '##.#.#.####',
            '####...####',
            '#.######.##',
            '####...####',
            '#.#.....#.#',
            '###.....###',
            '#.#.....#.#']
    return {'o': [outer, s.box(-45.8, m0, L0, L1), s.box(m1, 1, L0, L1)], 'p': p, 'v': 160, 'g': mark}
