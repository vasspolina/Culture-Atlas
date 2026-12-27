"""Museu de Arte de Belém, in the Palácio Antônio Lemos (the city hall), Praça Dom Pedro II, Belém: begun in 1860 under José
Coelho da Gama e Abreu and inaugurated in 1883 (Wikipedia in Portuguese, Portal Amazônia).

A two-storey palace round two courts. Its north-west front has a pediment at each end and one with statues in the
middle, over an arcaded porch with a balcony; the south-east side has a shallow columned porch.

Sources: Flickr photographs of the north-west front, the west corner and a long side with the shallow porch; an Esri satellite
picture. Measured: the plan, 67 by 53 m, the courts and both porches, from OpenStreetMap; the ridges, from the
satellite picture. Estimated from the photographs, against a car and the spacing of the windows: cornice 10.5 m, end
pediments 13.8 m, middle pediment 13.2 m, floor level 5.2 m, roof ridges 14.2 m, and the width of the pediments.

`along` runs north-east with the front, `out` runs back from it to the south-east.
"""


def draw(h):
    s = h.site(59.8, -1.4557156, -48.5023357)
    P, b = h.part, s.box
    W, E, F, B = -32.4, 34.4, -15.6, 37.7
    C = [(-22.0, -8.3), (6.0, 19.6)]        # the two courts, along
    c0, c1 = -0.4, 20.5                     # and out
    m = 1.2                                 # the middle of the front
    T, R = 10.5, 14.2

    def across(ring, base, top, roof):
        """A gable that faces the street: its ridge runs back from the front."""
        q = P(ring, base, top, roof, 'gabled')
        q[6] = 1
        return q

    p = [
        # front and back ranges, and the three that join them round the courts
        P(b(W, E, F, c0), 0, R, R - T, 'hipped'), P(b(W, E, c1, B), 0, R, R - T, 'hipped'),
        P(b(W, C[0][0], c0, c1), 0, T), P(b(C[0][1], C[1][0], c0, c1), 0, T), P(b(C[1][1], E, c0, c1), 0, T),
        *[P(b(a0, a1, -8, 29), T - 0.1, R, R - T, 'gabled') for a0, a1 in ((W, C[0][0]), (C[0][1], C[1][0]), (C[1][1], E))],
        # the pediments of the front
        across(b(W - 0.3, W + 12.4, F - 0.5, -7.8), 0, T + 3.3, 3.3), across(b(E - 12.4, E + 0.3, F - 0.5, -7.8), 0, T + 3.3, 3.3),
        across(b(m - 6.6, m + 6.6, F - 0.5, -7.8), 0, T + 2.7, 2.7),
    ]
    # cornice and floor band round the four sides
    for z0, z1, d in ((T - 0.7, T, 0.7), (4.9, 5.4, 0.35)):
        p += [P(b(W - d, E + d, F - d, F), z0, z1), P(b(W - d, E + d, B, B + d), z0, z1),
              P(b(W - d, W, F, B), z0, z1), P(b(E, E + d, F, B), z0, z1)]
    # paired columns at the corners and at the ends of the pedimented bays
    for a in (W + 0.5, W + 11.6, E - 11.6, E - 0.5):
        p.append(P(b(a - 0.5, a + 0.5, F - 0.9, F), 0, T - 0.7))
    # vases on the end pediments, statues on the middle one
    for a in (W + 6.05, E - 6.05):
        p.append(P(s.circle(a, F, 0.35, 10), T + 3.0, T + 4.4))
    for a, z in ((m, 2.5), (m - 6, 0.2), (m + 6, 0.2)):
        p.append(P(s.circle(a, F, 0.35, 10), T + z, T + z + 2.1))
    # the arcaded porch: columns, the deck and its parapet
    x0, x1, y0 = -5.4, 7.8, -20.0
    p.append(P(b(x0, x1, y0, F), 4.3, 5.4))
    p += [P(b(x0, x1, y0, y0 + 0.3), 5.4, 6.4), P(b(x0, x0 + 0.3, y0, F), 5.4, 6.4), P(b(x1 - 0.3, x1, y0, F), 5.4, 6.4)]
    for k in range(5):
        a = x0 + 0.7 + (x1 - x0 - 1.4) * k / 4
        p.append(P(b(a - 0.6, a + 0.6, y0 + 0.1, y0 + 1.1), 0, 4.3))
        p.append(P(b(max(x0, a - 1.1), min(x1, a + 1.1), y0 + 0.2, y0 + 1.0), 3.6, 4.3))
    # the shallow porch of the other side
    p.append(P(b(-4.5, 9, B, B + 2), 4.5, 5.5))
    p += [P(s.circle(-4.0 + 12.5 * k / 5, B + 1.6, 0.3, 10), 0, 4.5) for k in range(6)]
    # Mark: the front with its three pediments and the porch.
    g = ['.#...#...#.',
         '###.###.###',
         '###########',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '###########',
         '###########',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#']
    o = s.ring([(W, F), (x0, F), (x0, y0), (x1, y0), (x1, F), (E, F), (E, B), (9, B), (9, B + 2), (-4.5, B + 2), (-4.5, B), (W, B)])
    return {'o': [o, b(C[0][0], C[0][1], c0, c1), b(C[1][0], C[1][1], c0, c1)], 'p': p, 'v': 165, 'g': g}
