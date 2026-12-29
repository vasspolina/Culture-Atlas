"""Augusteum, Elisabethstraße 1, Oldenburg (Ernst Klingenberg, as OpenStreetMap records it): the state museum's picture gallery, a brick palazzo of
two high storeys on a stone base, with a strong roof edge, a low slate roof hipped on all sides, and a porch of paired columns carrying a balcony.

Measured: heights above the pavement, Lower Saxony's open 1 m surface model (roof edge 15.6 m, ridge 19.0); roof plan, the state's 2026 aerial and
OpenStreetMap way 32378823, which agree within about 0.3 m.
Worked out from a frontal photograph, scaled by the known roof width: walls about 1.15 m inside the roof edge, base 2.35 m, line between
the storeys 7.4, balcony and porch, columns.
Estimated: how far the porch and its steps come forward. The low annex at the back is measured but seen only from above. Left out: windows, frieze,
statues, chimney, and the Oldenburger Kunstverein behind with its low links, which is another house.

`along` runs with the street (bearing 62.7), `out` runs away from the street.
"""


def draw(h):
    B = 62.7
    s = h.site(B, 53.1362, 8.21659)
    P = []

    def box(a0, a1, o0, o1, *z):
        P.append(h.part(s.box(a0, a1, o0, o1), *z))

    def slope(ring, falls):
        q = h.part(s.ring(ring), 15.6, 19, 3.4, 'skillion')
        q[5] = falls % 360
        P.append(q)

    box(-16.15, 15.95, 0, 16.1, 0, 2.35)
    box(-16.0, 15.8, .15, 15.95, 2.35, 7.3)
    box(-16.15, 15.95, 0, 16.1, 7.3, 7.55)
    box(-16.0, 15.8, .15, 15.95, 7.55, 14.8)
    box(-16.6, 16.3, -.4, 16.5, 14.8, 15.2)
    box(-17.2, 16.9, -1.0, 17.1, 15.2, 15.6)
    a0, a1, o0, o1, r0, r1, r = -17.2, 16.9, -1.0, 17.1, -5.6, 6.0, 8.2
    slope([(a0, o0), (a1, o0), (r1, r), (r0, r)], B - 90)
    slope([(a0, o1), (r0, r), (r1, r), (a1, o1)], B + 90)
    slope([(a0, o0), (r0, r), (a0, o1)], B + 180)
    slope([(a1, o0), (a1, o1), (r1, r)], B)
    # Porch: two pedestals, paired columns, the balcony and its corner blocks; steps between.
    c = -.55
    for d in (-1, 1):
        x = c + d * 2.12
        box(x - .72, x + .72, -1.3, .15, 0, 2.5)
        for e in (-.34, .34):
            P.append(h.part(s.circle(x + e, -.85, .24, 10), 2.5, 6.4))
        box(x - .6, x + .6, -1.15, .15, 7.5, 8.5)
    box(c - 2.8, c + 2.8, -1.25, .15, 6.4, 7.5)
    box(c - 1.5, c + 1.5, -1.05, -.9, 7.5, 8.3)
    for i in range(4):
        box(c - 1.4, c + 1.4, -1.3 + .36 * i, .15, .4 * i, .4 * (i + 1))
    box(-11.3, -5.4, 15.95, 19.0, 0, 7.0)
    o = s.ring([(-16.15, 0), (c - 2.84, 0), (c - 2.84, -1.3), (c + 2.84, -1.3), (c + 2.84, 0), (15.95, 0), (15.95, 16.1), (-5.4, 16.1), (-5.4, 19),
                (-11.3, 19), (-11.3, 16.1), (-16.15, 16.1)])
    return {'o': [o], 'p': P,
            'v': 178,       # from the street, a little from the east corner
            'g': ['...#####...',
                  '###########',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.###.#.#',
                  '#.#.#.#.#.#',
                  '#####.#####']}
