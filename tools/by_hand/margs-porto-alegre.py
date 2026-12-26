"""MARGS, Museu de Arte do Rio Grande do Sul, Praca da Alfandega, Porto Alegre: the former federal tax office of the 1910s,
usually credited to Theo Wiederspahn (a historian names Germano Gundlach instead): a two-storey block with giant columns
between four corner pavilions, the south-east one carried up as the entrance tower with its copper cap and lantern.

The outline (41.4 by 35 m) and the four 11.5 m corner squares are OpenStreetMap's. The skylight along the middle of the
roof terrace, the lift housing and the copper roofs are placed from satellite imagery, in which the roofs lean about
8 m to the south and were moved back. Heights: OpenStreetMap gives 16 m for the block, 23 m for three pavilions and 30 m
for the tower; two photographs from the square, scaled by the 16 m block, agree and put the tower's dome at 31 m and its
spire near 34 m. The room and copper roof of a pavilion are scaled from a photograph on the terrace by its door. None of
these heights is a published survey. How far the walls stand back between the pavilions is a guess (1.2 m).

along runs east-north-east with the front on the square; out runs towards the square.
"""


def draw(h):
    s = h.site(67.6)
    part = h.part
    W, E, N, S = -19.3, 22.1, -25.1, 10.0
    q = 11.5
    cor = {'sw': (W, W + q, S - q, S), 'nw': (W, W + q, N, N + q), 'ne': (E - q, E, N, N + q), 'se': (E - q, E, S - q, S)}
    d = 1.2
    p = [part(s.box(W + 0.2, E - 0.2, N + 0.2, S - 0.2), 0, 3.6)]
    p.append(part(s.box(W + d, E - d, N + d, S - 2.6), 3.6, 12.4))
    p.append(part(s.box(W + 0.5, E - 0.5, N + 0.5, S - 0.5), 12.4, 14.6))
    # The parapet round the terrace.
    a0, a1, o0, o1 = W + d, E - d, N + d, S - d
    p.append([[s.box(a0, a1, o0, o1), s.box(a0 + 0.5, a1 - 0.5, o0 + 0.5, o1 - 0.5)], 14.6, 15.9, 0, '', None, 0])
    # Four giant columns towards the square.
    for i in range(4):
        p.append(part(s.circle(W + q + 1.6 + i * (E - W - 2 * q - 3.2) / 3, S - 1.5, 0.75, 12), 3.6, 12.4))
    # Three pavilions: a room on the terrace under a mansard of copper.
    for k in ('sw', 'nw', 'ne'):
        x0, x1, y0, y1 = cor[k]
        p.append(part(s.box(x0, x1, y0, y1), 0, 14.8))
        p.append(part(s.box(x0 + 0.6, x1 - 0.6, y0 + 0.6, y1 - 0.6), 14.8, 19.3))
        p.append(part(s.box(x0 + 1.4, x1 - 1.4, y0 + 1.4, y1 - 1.4), 19.3, 21.8))
        p.append(part(s.box(x0 + 1.7, x1 - 1.7, y0 + 1.7, y1 - 1.7), 21.8, 23.4, 1.6, 'dome'))
    # The entrance tower.
    x0, x1, y0, y1 = cor['se']
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2

    def sq(r):
        return s.box(cx - r, cx + r, cy - r, cy + r)

    p.append(part(sq(5.75), 0, 14.8))
    p.append(part(sq(5.3), 14.8, 19.6))
    p.append(part(sq(5.6), 19.6, 20.8))
    p.append(part(sq(3.9), 20.8, 25.6))
    p.append([[s.box(cx - 4.3, cx + 4.3, cy - 4.3, cy + 4.3)], 25.0, 27.4, 1.8, 'gabled', 157.6, 0])
    p.append([[s.box(cx - 4.3, cx + 4.3, cy - 4.3, cy + 4.3)], 25.0, 27.4, 1.8, 'gabled', 67.6, 0])
    p.append(part(s.circle(cx, cy, 3.5, 8), 25.6, 27.6))
    p.append(part(s.circle(cx, cy, 3.3, 24), 27.6, 30.2, 2.6, 'dome'))
    p.append(part(s.circle(cx, cy, 0.95, 12), 29.8, 31.6))
    p.append(part(s.circle(cx, cy, 1.1, 12), 31.6, 32.6, 1.0, 'dome'))
    p.append(part(s.circle(cx, cy, 0.18, 6), 32.6, 34.5))
    # On the terrace: the long skylight and the lift housing.
    p.append([[s.box(-11.0, 13.5, -10.3, -4.8)], 14.6, 16.2, 1.2, 'gabled', 157.6, 0])
    p.append(part(s.box(-18.0, -12.8, -7.6, -2.2), 14.6, 18.6))
    # The tower at the corner, the columned front beside it.
    mark = ['.........#.',
            '........###',
            '........###',
            '........#.#',
            '.......####',
            '##.....####',
            '###########',
            '##.#.#.##.#',
            '##.#.#.####',
            '##.#.#.##.#',
            '###########']
    return {'o': [s.box(W, E, N, S)], 'p': p, 'v': 310, 'g': mark}
