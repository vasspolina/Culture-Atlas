"""Teloglion Foundation of Art, Aristotle University of Thessaloniki: a long flat-roofed gallery behind a colonnade of tall white piers on
its square, with a low pitched skylight laid across the roof at an angle, its open end showing over the front.

Plan: OpenStreetMap's outline (way 133659770), checked against the cadastre's aerial and Esri's, which show the skylight and the roofs.
Heights: solved from four photographs of the front together, scaled by the mapped 64 m front: top of the front 14.2 m, underside of the
deep beam over the piers 11.5, piers 5.1 m apart; good to about 0.4 m. The front tip of the skylight stands at 17.8, which three of the
photographs agree on, at the place the aerial shows it.
Estimated: the roof behind the front (13.6), the lower edges of the skylight (about 15), that its ridge is level, the depth of the
colonnade (4.3; at least 4.2) and of the recess at the north-west end, the entrance box (3.7).
Heights are from the square in front; the ground rises behind. Left out: the metal footbridge and kiosk on the square, the outdoor
theatre, railings, banners.

`along` runs south-east along the front, `out` south-west to the square; 0, 0 is 40.6327, 22.9607.
"""


def draw(h):
    s = h.site(154.5, 40.6327, 22.9607)
    P = h.part
    F, D = 16.9, 12.6           # front of the piers, wall behind them
    A, B = -25.2, 38.9
    p = [P(s.ring([(A, -10.4), (-6.7, -10.4), (1.4, -16.7), (8.2, -11.2), (B, -10.4), (B, 9.5), (A, 9.5)]), 0, 13.6),
         P(s.box(A, B, 9.5, D), 0, 14.2),
         P(s.box(A, B, D, F), 11.5, 14.2),
         P(s.box(-14.9, -2.2, D, F), 0, 11.5), P(s.box(33.9, B, D, F), 0, 11.5)]
    for n in range(1, 7):
        a = -2.25 + 5.1 * n
        p.append(P(s.box(a - .38, a + .38, F - .8, F), 0, 11.5))
    p.append(P(s.box(8.4, 18, D, F - .9), 0, 3.7))
    # the skylight: two slopes falling from a ridge that runs across the building at an angle
    R0, R1 = (1.4, -16.7), (19.5, 14.3)

    def slope(c0, c1, low, face):
        q = P(s.ring([R0, R1, c1, c0]), low - .3, 17.8, 17.8 - low, 'skillion')
        q[5] = face
        return q
    ridge = 154.5 + 59.7        # bearing of the ridge towards the front
    p.append(slope((6.9, -11.9), (25.9, 7.8), 14.9, (ridge - 90) % 360))
    p.append(slope((-6.6, -8.8), (14.9, 16.6), 15.0, (ridge + 90) % 360))
    o = [(A, -10.4), (-6.7, -10.4), (1.4, -16.7), (8.2, -11.2), (B, -10.4), (B, F), (A, F)]
    return {'o': [s.ring(o)], 'p': p, 'v': 45,
            'g': ['......#....',
                  '....#####..',
                  '###########',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#']}
