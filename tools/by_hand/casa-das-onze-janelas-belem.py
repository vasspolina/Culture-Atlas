"""Casa das Onze Janelas, Praça Frei Caetano Brandão, Belém: an 18th-century house built for Domingos da Costa Bacelar,
made into a hospital by Antônio Landi, a space for contemporary art since 2002 (Wikipedia in Portuguese and English).

A long two-storey block under one hipped tile roof: eleven openings to the square, an arcade on two floors towards the
river, and a low restaurant wing at the river side.

Sources: Flickr photographs of the street front, the north end and the river side; an Esri satellite picture. Measured:
the plan, 46.6 by 23 m, and the wing, from OpenStreetMap; the shape of the roofs and the flat roof beyond the wing, from
the satellite picture. Estimated from the photographs, against people and the length of the front: eaves 8.5 m, ridge
13 m, the wing 4 m to the eaves, the arcade eight bays wide and 3.2 m deep. The ground falls towards the river; the drawing
stands on flat ground.

`along` runs north with the street front, `out` runs east, from the river to the square.
"""


def draw(h):
    s = h.site(6.8, -1.455075, -48.505756)
    P, b = h.part, s.box
    S, N, W, E = -23.8, 22.8, -14.2, 8.8
    A0, A1, n = -12.0, 16.0, 8          # the arcade
    d = 3.2
    p = [
        # the block, its west side opened by the arcade
        P(b(S, N, W + d, E), 0, 8.0),
        P(b(S, A0, W, W + d), 0, 8.0), P(b(A1, N, W, W + d), 0, 8.0),
        P(b(A0, A1, W, W + d), 3.6, 4.3), P(b(A0, A1, W, W + d), 7.4, 8.0),
        # cornice and roof
        P(b(S - 0.5, N + 0.5, W - 0.5, E + 0.5), 8.0, 8.5),
        P(b(S - 0.7, N + 0.7, W - 0.7, E + 0.7), 8.5, 13.0, 4.5, 'hipped'),
        # the string course of the street front; the door
        P(b(S, N, E, E + 0.25), 3.9, 4.2),
        P(b(-1.6, 0.6, E, E + 0.3), 0, 3.6),
    ]
    # corner pilasters
    for a in (S, N - 1.2):
        for o in (W - 0.15, E - 1.05):
            p.append(P(b(a - 0.15, a + 1.35, o, o + 1.2), 0, 8.0))
    # the piers of the arcade, with the shoulders of the arches
    w = (A1 - A0) / n
    for k in range(n + 1):
        a = A0 + w * k
        p.append(P(b(max(A0, a - 0.5), min(A1, a + 0.5), W, W + 0.9), 0, 7.4))
        p.append(P(b(max(A0, a - 0.95), min(A1, a + 0.95), W + 0.1, W + 0.8), 3.0, 3.6))
        p.append(P(b(max(A0, a - 0.95), min(A1, a + 0.95), W + 0.1, W + 0.8), 6.8, 7.4))
    # the eleven upper openings of the street front: balconies and heads
    for k in range(11):
        a = S + 3.0 + (N - S - 6.0) * k / 10
        p.append(P(b(a - 0.9, a + 0.9, E, E + 0.6), 4.2, 5.1))
        p.append(P(b(a - 0.9, a + 0.9, E, E + 0.4), 7.2, 7.6))
    # the restaurant wing under its own roof, the flat roof beyond it
    p += [P(b(-23.4, -10.8, -27.2, W), 0, 6.2, 2.2, 'hipped'), P(b(-22.0, -11.4, -33, -27.2), 0, 3.2)]
    g = ['...#####...',
         '.#########.',
         '###########',
         '###########',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '###########',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '###########']
    o = s.ring([(S, E), (N, E), (N, W), (-10.8, W), (-10.8, -27.2), (-11.4, -33), (-22, -33), (-23.4, -27.2), (-23.4, W), (S, W)])
    return {'o': [o], 'p': p, 'v': 240, 'g': g}
