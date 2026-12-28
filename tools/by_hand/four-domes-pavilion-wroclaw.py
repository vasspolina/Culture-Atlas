"""Four Domes Pavilion, Wroclaw (architect Hans Poelzig, opened 1913): low wings round a square court, a windowed drum with a dome in the middle of each side, the park side with an
oval one over a bowed front, and the glass roof of the recent conversion over the whole court.

Plan and heights: Poland's national lidar surface model (0.5 m cells, less 116.87 m above sea, the ground in front), the state aerial, and photographs of
all four sides from the air and of the entrance front. OpenStreetMap's outlines have the right shape but lie about a metre to the north-west.
Measured: entrance dome 24.2 m, oval dome 24.7, side domes 17.8 and 18.1; tops of their drums 19.8 and 13.8; square plinths 11.2; parapets 8.7 at the
entrance and the park side, 8.0 to 8.6 along the wings, 5.5 on the low side wings; glass roof 13.0 at the ridge, 8.7 at the edges.
Estimated: the depth of the entrance porch and its lintel (5.2 m, from a photograph). Roofs behind the parapets lie 1.5 m lower and are drawn level with
them; their skylights are left out, and so are the film-studio halls joined on at the west.

`along` runs along the entrance front to the south-east (bearing 118.5), `out` to the front, from the point given.
"""
import math


def draw(h):
    b = 118.5
    s = h.site(b, 51.1083, 17.0761)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def oval(a, o, ra, ro, n=40):
        return s.ring([(a + ra * math.cos(2 * math.pi * i / n), o + ro * math.sin(2 * math.pi * i / n)) for i in range(n)])

    def dome(a, o, ra, ro, base, drum, top):
        p.append(h.part(oval(a, o, ra, ro), base, drum))
        p.append(h.part(oval(a, o, ra - .3, ro - .3), drum, top, round(top - drum, 2), 'dome'))

    # corner pavilions, and the wings between them
    box(-43.7, -28.5, -42.2, -27.3, 8.6)
    box(28, 41.8, -42.2, -27.3, 8.6)
    box(-43.2, -28.5, 30.8, 46, 8.6)
    box(26.8, 41.8, 30.8, 46, 8.6)
    box(-28.5, -19.3, -41.5, -28, 8.2)
    box(16.8, 28, -41.5, -28, 8.0)
    box(-28.5, -11, 31.5, 45.3, 8.0)
    box(9.5, 26.8, 31.5, 45.3, 8.0)
    box(-41.7, -30.6, -27.3, 30.8, 5.5)
    box(28.8, 39.7, -27.3, 30.8, 5.5)
    box(-30.6, -19.3, -28, -24, 4.9)
    box(16.8, 28.8, -28, -24, 4.9)
    box(-30.6, -11, 25.5, 31.5, 5.2)
    box(9.5, 28.8, 25.5, 31.5, 5.2)
    # the glass roof over the court: two pitches each side of a ridge that runs from front to back
    for a0, a1, o0, o1, hi, lo, turn in ((-17, -.5, -21.5, 25.6, 13.0, 11.8, 180), (-.5, 16, -21.5, 25.6, 13.0, 11.8, 0),
                                         (-30.6, -17, -24, 27.8, 11.8, 8.8, 180), (16, 28.8, -24, 27.8, 11.8, 8.7, 0)):
        q = h.part(s.box(a0, a1, o0, o1), 0, hi, round(hi - lo, 2), 'skillion')
        q[5] = (b + turn) % 360
        p.append(q)
    # park side: block, bow, oval dome
    box(-19.3, 16.8, -47.5, -21.5, 8.5)
    p.append(h.part(s.ring([(-1.5 + 11 * math.cos(math.radians(t)), -47 + 11 * math.sin(math.radians(t))) for t in range(180, 361, 9)]), 0, 6.9))
    box(-13, 10, -42.3, -27.5, 11.2)
    dome(-1, -34.6, 10.4, 7.2, 11.2, 19.8, 24.7)
    # side domes on low square blocks
    box(-46, -26.6, -8.5, 10.8, 5.8)
    box(24.6, 43.8, -8.5, 10.8, 5.9)
    dome(-36, 1.4, 7.5, 7.5, 5.8, 13.8, 18.1)
    dome(33.6, 1.4, 7.5, 7.5, 5.9, 13.8, 17.8)
    # entrance side: block, porch with six columns, steps, dome
    box(-11, 9.5, 25.6, 52, 8.7)
    box(-11, 9.5, 52, 57.8, 8.7, 5.2)
    box(-11, 9.5, 52, 57.8, .9)
    box(-11, -10.2, 52, 56, 5.2, .9)
    box(8.7, 9.5, 52, 56, 5.2, .9)
    for i in range(6):
        p.append(h.part(s.circle(-9.9 + i * 3.66, 57, .6, 12), .9, 5.2))
    box(-9.5, 8, 57.8, 58.6, .6)
    box(-9.5, 8, 58.6, 59.4, .3)
    box(-8.8, 6.4, 30.7, 46, 11.2)
    dome(-1.2, 38.4, 7.4, 7.4, 11.2, 19.8, 24.2)
    bow = [(-1.5 + 11 * math.cos(math.radians(t)), -47 + 11 * math.sin(math.radians(t))) for t in range(180, 361, 9)]
    o = [(-19.3, -47.5)] + bow + [(16.8, -47.5), (16.8, -41.5), (28, -41.5), (28, -42.2), (41.8, -42.2), (41.8, -27.3), (39.7, -27.3), (39.7, -8.5),
         (43.8, -8.5), (43.8, 10.8), (39.7, 10.8), (39.7, 30.8), (41.8, 30.8), (41.8, 46), (26.8, 46), (26.8, 45.3), (9.5, 45.3), (9.5, 59.4),
         (-11, 59.4), (-11, 45.3), (-28.5, 45.3), (-28.5, 46), (-43.2, 46), (-43.2, 30.8), (-41.7, 30.8), (-41.7, 10.8), (-46, 10.8), (-46, -8.5),
         (-41.7, -8.5), (-41.7, -27.3), (-43.7, -27.3), (-43.7, -42.2), (-28.5, -42.2), (-28.5, -41.5), (-19.3, -41.5)]
    return {'o': [s.ring(o)], 'p': p, 'v': 52,
            'g': ['....###....',
                  '...#####...',
                  '...#.#.#...',
                  '...#.#.#...',
                  '...#####...',
                  '###########',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#']}
