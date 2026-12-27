"""Hallwylska museet, the Hallwyl Palace, Hamngatan 4, Stockholm (Isak Gustaf Clason for Walther and Wilhelmina von
Hallwyl, 1893 to 1898).

A town palace between two taller neighbours. The front range on Hamngatan is a flat wall of pink stone with a round
arched gateway, Venetian windows and a balustrade with pinnacles; behind it a roof with large rooflights over the picture
gallery. Two lower wings run back beside a narrow court and end in copper domes where the court widens into a horseshoe,
closed by a low curved range with a balustrade and a stone loggia under a pointed copper roof, before a high end wall.

Sources: OpenStreetMap relation 2440883 (outline and courtyard only); an aerial view (Esri World Imagery), which leans to
the northeast; photographs: gpsmycity.com (the front), Flickr 1434168451 (roofs, wings and domes from behind),
2440617776 and 3218236572 (the court and loggia). Architect and dates: Wikipedia, Hallwyl Museum.
No height is published. Estimated by eye from people, doors and the mapped widths: front cornice 17 m, balustrade
18.4 m, curved range 7.8 m, loggia 13.8 m. Less certain: the wings (13 m), their domes (17.4 m) and the end wall.

`along` runs east down Hamngatan (bearing 87.4), `out` runs south to the street; the front is at out = 12.
"""


def draw(h):
    D = 87.4
    s = h.site(D, 59.33318, 18.07455)
    part, b, ring = h.part, s.box, s.ring

    def slope(a0, a1, o0, o1, base, top, down):
        q = part(b(a0, a1, o0, o1), base, top, top - base, 'skillion')
        q[5] = down % 360
        return q

    W, E = -12.7, 12.2
    p = [part(ring([(W, 12.0), (E, 12.2), (12.2, -3.1), (-13.0, -3.1)]), 0, 17.0)]
    # The cornice, the balustrade and its pinnacles on the street.
    p.append(part(b(W, E, 11.2, 12.5), 16.4, 17.0))
    p.append(part(b(W, E, 11.6, 12.1), 17.0, 18.4))
    for i in range(6):
        a = W + 0.5 + (E - W - 1.0) * i / 5
        p.append(part(b(a - 0.35, a + 0.35, 11.5, 12.2), 17.0, 19.0))
        p.append(part(s.circle(a, 11.85, 0.32, 8), 19.0, 20.4, 1.4, 'cone'))
    # The roof: a shallow slope with the gallery's rooflights, a steeper one to the court.
    p += [slope(W, E, 4.0, 11.0, 17.0, 19.4, D + 90), slope(W, E, -3.1, 4.0, 17.0, 19.4, D - 90)]
    for a in (-8.8, -2.6, 3.4, 9.2):
        p.append(part(b(a - 1.7, a + 1.7, 5.4, 8.8), 18.0, 19.4))
    # The stone frame of the gateway.
    p.append(part(b(-4.2, 0.6, 12.0, 12.4), 0, 6.8))
    # The wings, their copper roofs, and the domes at the corners of the court.
    p.append(part(b(-13.3, -3.1, -17.1, -3.1), 0, 14.6, 1.6, 'hipped'))
    p.append(part(b(4.1, 12.3, -17.1, -3.1), 0, 14.6, 1.6, 'hipped'))
    for a in (-7.4, 8.2):
        p.append(part(s.circle(a, -13.2, 3.9, 8), 0, 14.0))
        p.append(part(s.circle(a, -13.2, 3.9, 24), 14.0, 17.0, 3.0, 'dome'))
        p.append(part(s.circle(a, -13.2, 0.3, 8), 16.8, 18.6, 1.6, 'cone'))
    # The low range round the horseshoe, and its balustrade.
    apse = [(8.0, -17.1), (7.9, -25.6), (6.8, -27.7), (5.5, -29.7), (2.9, -30.6), (0.3, -30.8), (-2.5, -30.5), (-4.6, -29.7), (-6.1, -27.8), (-7.2, -25.5), (-7.2, -17.1)]
    back = [(-7.7, -17.1), (-7.7, -25.6), (-6.5, -28.1), (-4.9, -30.1), (-2.6, -31.0), (0.3, -31.3), (3.0, -31.1), (5.8, -30.1), (7.2, -28.0), (8.4, -25.7), (8.5, -17.1)]
    p.append(part(ring([(12.3, -17.1)] + apse + [(-13.4, -17.1), (-13.7, -33.4), (11.9, -33.8)]), 0, 7.8))
    p.append(part(ring(apse + back), 7.8, 9.0))
    # The loggia in the middle of it.
    p.append(part(b(-3.4, 4.2, -33.0, -30.3), 0, 8.8))
    p.append(part(b(-1.9, 2.7, -33.0, -30.3), 8.8, 11.7))
    p.append(part(b(-2.6, 3.4, -33.4, -29.4), 11.7, 13.8, 2.1, 'pyramidal'))
    # The end wall.
    p += [part(b(-13.6, -1.0, -33.9, -33.3), 0, 16.5), part(b(1.8, 11.9, -33.9, -33.3), 0, 16.5), part(b(-1.0, 1.8, -33.9, -33.3), 0, 15.3)]
    outline = ring([(-13.7, -33.4), (4.4, -33.9), (11.9, -33.8), (12.4, -19.4), (12.2, 12.2), (-12.7, 12.0), (-13.4, -17.1)])
    court = ring([(4.1, -3.1), (4.1, -17.1)] + apse + [(-3.2, -17.2), (-3.0, -3.1)])
    # Its mark: the front, pinnacles, small upper windows, the Venetian windows and the gateway.
    mark = ['#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#..#..#.#',
            '#.#..#..#.#',
            '###########',
            '#.#.#.#.#.#',
            '####...####',
            '####...####']
    # From Berzelii park across Hamngatan, a little from the right, as in the photograph.
    return {'o': [outline, court], 'p': p, 'v': 335, 'g': mark}
