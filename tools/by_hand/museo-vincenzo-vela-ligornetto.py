"""Museo Vincenzo Vela, Ligornetto: the sculptor's villa on its hill, a square two-storey white block with cut corners that step
out on the diagonal, an eight-sided lantern room in the middle and a round apse at the back. Tiles edge the roof; the rest is a low dark metal roof.

Measured: plan and every roof height, from swisstopo's lidar surface (2020) less its terrain model, above the terrace at the front
(378.8 m above sea): eaves 9.3 m, inner edge of the tiles 10.6, metal roof to 10.9 and 11.3 behind, lantern eaves 14.6, its point 17.8.
OpenStreetMap's outline has the same shape but lies up to 1.5 m off to the north-west, as the aerial photograph does; the lidar's place is used.
Photographs of the garden front, the north side and from the air show the same form. Estimated: how far the four corner pieces stand
out (0.7 m; the lidar shows it best at the back). Left out: the arcade's relief on the front, steps, vents, garden, tents, the lodge by the road.

`along` runs north-east with the garden front (bearing 47.5), `out` south-east, down the garden.
"""
import math

B = 47.5


def draw(h):
    s = h.site(B, 45.863985, 8.950133)
    p = []

    def box(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]

    def wall(ring, top, base=0):
        p.append(h.part(s.ring(ring), base, top))

    def plane(ring, low, high, a, o):
        """A roof slope from `low` up to `high`, falling towards (a, o)."""
        q = h.part(s.ring(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)

    def slopes(b, t, low, high):
        b, t = box(*b), box(*t)
        for i, d in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))):
            j = (i + 1) % 4
            plane([b[i], b[j], t[j], t[i]], low, high, *d)

    ca, co = 1.75, -2.1                 # the middle of the block
    W, E = 14.0, 14.5                   # half width of the walls, of the eaves

    def corner(sa, so, f, w, back=2.6):
        """A corner piece: its face square to the diagonal, f from the middle (sum of both distances), w to each side."""
        u, v = (f + w) / 2, (f - w) / 2
        r = [(u, v), (v, u), (v - back, u - back), (u - back, v - back)]
        return [(ca + sa * x, co + so * y) for x, y in (r if sa * so > 0 else r[::-1])]

    wb, eb = (ca - W, ca + W, co - W, co + W), (ca - E, ca + E, co - E, co + E)

    def cut(b, c):
        a0, a1, o0, o1 = b
        return [(a0 + c, o0), (a1 - c, o0), (a1, o0 + c), (a1, o1 - c), (a1 - c, o1), (a0 + c, o1), (a0, o1 - c), (a0, o0 + c)]
    wall(cut(wb, 1), 9)
    wall(cut(eb, 1), 9.3, 9)
    for sa in (-1, 1):
        for so in (-1, 1):
            wall(corner(sa, so, 27.3, 2.8), 9)
            wall(corner(sa, so, 28.2, 3), 9.4, 9)
    # roof: the tiled edge, then the flatter metal roof up to the lantern
    i = (ca - 11.3, ca + 11.3, co - 11.3, co + 11.3)
    slopes((ca - E + .6, ca + E - .6, co - E + .6, co + E - .6), i, 9.3, 10.6)
    slopes(i, (-4.5, 8.5, -8.6, 4.4), 10.6, 10.9)
    plane(box(-4.6, 7.3, -15.5, -8.6), 10.5, 11.3, 0, -1)
    # the lantern room
    def eight(r):
        r /= math.cos(math.pi / 8)
        return [(2 + r * math.cos(math.pi / 8 * (2 * k + 1)), -2.2 + r * math.sin(math.pi / 8 * (2 * k + 1))) for k in range(8)]
    wall(eight(6.3), 14.4)
    wall(eight(6.9), 14.7, 14.4)
    p.append(h.part(s.ring(eight(6.9)), 14.7, 17.8, 3.1, 'pyramidal'))
    # the apse
    R, c = 11, (1.9, -11.1)

    def arc(r, d0=28, n=12):
        return [(c[0] + r * math.cos(math.radians(180 + d0 + (180 - 2 * d0) * k / n)),
                 c[1] + r * math.sin(math.radians(180 + d0 + (180 - 2 * d0) * k / n))) for k in range(n + 1)]
    walls, edge = arc(R - .4), arc(R)
    wall(walls + [(walls[-1][0], -15), (walls[0][0], -15)], 9)
    wall(edge + [(edge[-1][0], -15), (edge[0][0], -15)], 9.3, 9)
    for k in range(12):
        a, b = edge[k], edge[k + 1]
        m = ((a[0] + b[0]) / 2 - c[0], (a[1] + b[1]) / 2 - c[1])
        f = 5.4 / max(5.4, -m[1])       # how far in the back wall line cuts this strip
        q = [(c[0] + (x - c[0]) * f, c[1] + (y - c[1]) * f) for x, y in (b, a)]
        if f < .98:
            plane([a, b] + q, 9.3, round(9.3 + .14 * R * (1 - f), 2), *m)
    o = [(ca - W, co - 11), (ca - 14.9, co - 12.4), (ca - 12.4, co - 14.9), (ca - 11, co - W), walls[0]] + walls[1:] + [
        (ca + 11, co - W), (ca + 12.4, co - 14.9), (ca + 14.9, co - 12.4), (ca + W, co - 11), (ca + W, co + 11), (ca + 14.9, co + 12.4),
        (ca + 12.4, co + 14.9), (ca + 11, co + W), (ca - 11, co + W), (ca - 12.4, co + 14.9), (ca - 14.9, co + 12.4), (ca - W, co + 11)]
    return {'o': [s.ring(o)], 'p': p, 'v': 330,
            'g': ['.....#.....',
                  '...#####...',
                  '..#######..',
                  '..#.#.#.#..',
                  '###########',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#']}
