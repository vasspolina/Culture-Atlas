"""Santuario Cuna de Prat, Ninhue: the house of the Hacienda San Agustin de Punual, where Arturo Prat was born.

Four one-storey adobe wings under one tiled roof around a square court, with a gabled gateway in the middle of the north
side. Built about 1780, by OpenStreetMap's tag and the museum guides.
Sources: OpenStreetMap's outline and court (relation 3078379); Esri World Imagery (the mitred ridges, and the gateway's
cross roof over the whole wing); photographs of the north front (registromuseoschile.cl, article 50689; Flickr) and of
the court's gallery. The plan is measured; the heights (eaves 2.7 m, ridge 6.6 m, gateway 7.4 m) are estimated from the
photograph of the front, against the door and the people. The separate building to the south-east is not drawn.
`along` runs east with the north front (bearing 99); `out` runs south, from the north-west corner of the roof.
"""


def draw(h):
    s = h.site(98.9, -36.396334, -72.429424)
    part = h.part
    W, D = 52.4, 56.9                        # the roof, over all
    c0, c1, d0, d1 = 15.6, 36.8, 16.0, 39.7  # the court
    r0, r1, q0, q1 = 8.2, W - 8.0, 8.2, D - 8.6   # the ridge
    eave, ridge = 2.7, 6.6

    def slope(pts, d):
        return [[s.ring(pts)], eave, ridge, ridge - eave - 0.2, 'skillion', d % 360, 0]
    A = [(0, 0), (W, 0), (W, D), (0, D)]
    R = [(r0, q0), (r1, q0), (r1, q1), (r0, q1)]
    C = [(c0, d0), (c1, d0), (c1, d1), (c0, d1)]
    b = 98.9
    p = []
    for i, d in enumerate((b - 90, b, b + 90, b + 180)):   # north, east, south, west
        j = (i + 1) % 4
        p.append(slope([A[i], A[j], R[j], R[i]], d))
        p.append(slope([R[i], R[j], C[j], C[i]], d + 180))
    # the walls, set back under the eaves behind the galleries
    m = 2.2
    p += [part(s.box(m, 23.9, m, d0 - 2.6), 0, eave), part(s.box(28.3, W - m, m, d0 - 2.6), 0, eave),
          part(s.box(m, W - m, d1 + 2.6, D - m), 0, eave),
          part(s.box(m, c0 - 2.6, d0 - 2.6, d1 + 2.6), 0, eave), part(s.box(c1 + 2.6, W - m, d0 - 2.6, d1 + 2.6), 0, eave)]
    # posts of the front gallery and of the court
    for a in (0.6, 6.4, 12.2, 18.0, 34.2, 40.0, 45.8, 51.4):
        p.append(part(s.box(a, a + 0.4, 0.5, 0.9), 0, eave))
    for a in (c0 - 0.6, 22.6, 29.4, c1 + 0.2):
        p += [part(s.box(a, a + 0.4, d0 - 0.6, d0 - 0.2), 0, eave), part(s.box(a, a + 0.4, d1 + 0.2, d1 + 0.6), 0, eave)]
    # the gateway: a gabled roof across the wing, on two posts in front
    p.append([[s.box(23.0, 29.2, -1.2, 12.6)], 4.4, 7.4, 2.7, 'gabled', None, 0])
    for a in (23.5, 28.2):
        p.append(part(s.box(a, a + 0.5, -0.8, 2.2), 0, 4.4))
    g = ['...........',
         '.....#.....',
         '....###....',
         '.#########.',
         '###########',
         '###########',
         '#.#.#.#.#.#',
         '#.###.###.#',
         '#.###.###.#']
    return {'o': [s.ring(A), s.ring(C)], 'p': p, 'v': 189, 'g': g}
