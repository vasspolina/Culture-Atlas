"""Musee des Beaux-Arts, 40 place Saint-Corentin, Quimper: an Italianate stone front by Joseph Bigot, opened 1872, on the
cathedral square; the galleries behind were rebuilt and enlarged in 1993 and the front kept.

Two storeys of round-arched windows, a balustrade between them and a curved gable over the middle bay. Behind, flat and
glazed gallery roofs: a hall across the plot, then one long raised gallery running back with rows of north-lit roofs on both sides.

Sources: the ministry's photograph and street pictures of 2025 (Panoramax); OpenStreetMap; IGN aerial and LiDAR HD.
Measured: front 12.6 m, roofs behind it 14.4, hall 12, long gallery 13.2, north-lit roofs 9.4 to 11.2; all plan positions.
Estimated: the curved gable. The map draws the museum and the town hall beside it as one building; the
line between them (at 0 along) and the depth of the museum are read from the photographs and the matching roofs in the aerial.
Left out: the town hall, and the plant on the roof.

Frame: h.site(98) at 47.99637, -4.10215: `along` runs east with the front, `out` south to the square, in metres.
"""


def draw(h):
    b = 98
    s = h.site(b, 47.99637, -4.10215)
    P, x, r = h.part, s.box, s.ring

    def lean(ring, base, top, roof, way):
        q = P(ring, base, top, roof, 'skillion')
        q[5] = (b + way) % 360
        return q
    crown = P(x(-13.6, -9, 17.4, 18.3), 12.6, 14.2, 1.6, 'round')
    crown[6] = 1
    p = [
        P(x(-23.4, 0, 2.6, 18.2), 0, 12.6),
        P(x(-20.6, -.8, 12.5, 16), 12.6, 14.6, 1, 'gabled'),
        P(x(-23.4, 0, 2.8, 10), 12.6, 14.4),
        P(r([(-22.7, 18.2), (0, 17.6), (0, 18.2), (-22.7, 18.9)]), 11.9, 12.6),
        P(r([(-22.7, 18.2), (0, 17.6), (0, 18.2), (-22.7, 18.9)]), 5.9, 6.7),
        crown,
        P(x(-24.4, 0, -7.4, 2.6), 0, 12.2),
        P(x(-15.6, -11.3, -46.6, -7.4), 0, 13.2),
        P(x(-11.3, 0, -46, -7.4), 0, 9.4),
        P(x(-11.3, -7.4, -44, -7.4), 9.4, 10.6),
        P(x(-1.4, 0, -46, -7.4), 9.4, 12.6),
        P(r([(-27.4, -36), (-25.6, -18), (-15.6, -18.8), (-15.6, -45.2), (-28, -45.6)]), 0, 9.3),
        *[lean(x(-24, -15.6, o, o + 5), 9.3, 11.2, 1.9, 90) for o in (-44.6, -39.4, -34.2, -29, -23.8)],
        *[lean(x(-7.4, -1.4, o, o + 5), 9.4, 11.4, 1.9, 90) for o in (-33.4, -28.2, -23, -17.8, -12.6)],
        P(x(-11.3, -1.4, -46, -33.6), 9.4, 12),
    ]
    return {'o': [r([(-23.4, 18.9), (0, 18.2), (0, -46), (-11.3, -46.6), (-15.6, -46.6), (-28, -45.6), (-27.4, -36), (-25.6, -18), (-15.6, -18.8), (-15.6, -7.4), (-24.4, -7.4), (-24.4, 2.6), (-23.4, 2.6)])],
            'p': p, 'v': 8, 'g': [
        '....###....',
        '###########',
        '#.##...##.#',
        '#.##...##.#',
        '#.##...##.#',
        '###########',
        '###########',
        '#.##...##.#',
        '#.##...##.#',
        '#.##...##.#',
        '####...####']}
