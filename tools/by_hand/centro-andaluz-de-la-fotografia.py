"""Centro Andaluz de la Fotografia, calle Pintor Diaz Molina 9, Almeria: the old Liceo, a white two-storey block with stone quoins,
of the 17th or 18th century, converted by the architects Luis Castillo and Mercedes Miras and opened for photography in 2007.

A plain four-sided block with a tall parapet. Behind the parapet the roof lies lower at both ends, and between them a
flat slab stands over the arcaded middle hall on louvred sides.

Sources: photographs, plans and the long section by the architects (Divisare), the cadastre, OpenStreetMap, the national aerial and
lidar. Measured: outline; parapet 10.9 m and roof slab 11.3 m (section and lidar agree); roof behind the parapet 9.3 (section).
Estimated: the edges of the slab, from the aerial. Left out: balconies, roof plant and the low glazed strip along the south side.

Frame: h.site(98) at 36.836894, -2.467413: `along` runs east with the long sides, `out` south, in metres.
"""


def draw(h):
    s = h.site(98, 36.8368936, -2.4674134)
    P, x, r = h.part, s.box, s.ring
    a, b, c, d = [s.of(h.site(90, 36.8368936, -2.4674134).at(*q)) for q in ((-3.1, -15.8), (32.8, -10.1), (29.7, 6.1), (-4.8, 0.8))]

    def inner(t):
        return [(a[0] + t, a[1] + t), (b[0] - t, b[1] + t), (c[0] - t, c[1] - t), (d[0] + t, d[1] - t)]
    i = inner(0.45)
    o = [a, b, c, d]
    p = [P(r(o), 0, 9.3)]
    for n in range(4):
        m = (n + 1) % 4
        p.append(P(r([o[n], o[m], i[m], i[n]]), 9.3, 10.9))
    p += [
        P(x(4.6, 26.4, -12.4, -2.6), 9.3, 11),
        P(x(4, 27, -13, -2), 11, 11.3),
        P(x(0.2, 3.2, -12.2, -5), 9.3, 11),
    ]
    return {'o': [r(o)], 'p': p, 'v': 48, 'g': [
        '...#####...',
        '###########',
        '#.........#',
        '#.#..#..#.#',
        '#.#..#..#.#',
        '###########',
        '#....#....#',
        '#....#....#',
        '###########']}
