"""Ankara Painting and Sculpture Museum, built 1927-1930 as the headquarters of the Turkish Hearths (Arif Hikmet Koyunoglu):
a marble-faced palace, its tower-like middle over a deep arched porch and a wide stair, a wing on either
side, and behind it the theatre with its stage house.

Plan: OpenStreetMap's outline, about right in place and size; the roofs, the stage house and the recesses of the front are
measured on an aerial photograph (Esri World Imagery) and moved back about 5.5 m, as the photograph leans. The front and
the north side, with its loggia, are drawn from photographs: three from the forecourt and one of the 1930s from the
north-west. Heights are estimated: wings 17 m, middle 21.5 m, read off the frontal photograph against the measured
widths and checked against the old one; the rear from the old photograph and from shadows. The porch is not in the mapped
outline: its depth is estimated. The south loggia is taken from the outline and the aerial, not from a photograph.
`along` runs north down the front (bearing 18.9), `out` runs east, away from it; the front is at out = -37.6, the axis at
along = 21.5. The origin is the record's pin, at the south side of the building.
"""
import math


def draw(h):
    s = h.site(18.9, 39.933056, 32.855833)
    b, part, ring = s.box, h.part, s.ring
    M = 21.55
    W, C = 15.6, 17.0       # roof and parapet of the main block
    p = [
        # The main block: a wing at each end, the recessed bays, the hall behind them.
        part(b(-2.7, 9.2, -37.6, -12.8), 0, W),
        part(b(33.9, 45.8, -37.6, -12.8), 0, W),
        part(b(9.2, 33.9, -35.6, -12.8), 0, W),
        # The low hipped roofs behind the parapets.
        part(b(-2.0, 8.6, -36.9, -13.5), W, 17.2, 1.6, 'hipped'),
        part(b(34.5, 45.1, -36.9, -13.5), W, 17.2, 1.6, 'hipped'),
        # The middle: the tower-like front, its battlements.
        part(b(M - 7.7, M + 7.7, -36.8, -27), 0, 20.2),
        # The theatre: its long roof, lower rooms on either side, the stage house.
        part(b(13.3, 29.8, -27, 2), 0, 17.6, 2.6, 'gabled'),
        part(b(5.8, 13.3, -12.8, 1), 0, 9.6),
        part(b(29.8, 37.3, -12.8, 1), 0, 9.6),
        part(b(14.2, 28.9, 2, 10.2), 0, 18.6),
        part(b(10, 33.1, 1, 10), 0, 8.6),
    ]
    def parapet(a0, a1, o0, o1, z0, z1, t=0.6):
        p.extend([part(b(a0, a1, o0, o0 + t), z0, z1), part(b(a0, a1, o1 - t, o1), z0, z1),
                  part(b(a0, a0 + t, o0 + t, o1 - t), z0, z1), part(b(a1 - t, a1, o0 + t, o1 - t), z0, z1)])
    parapet(-2.7, 9.2, -37.6, -12.8, W, C)
    parapet(33.9, 45.8, -37.6, -12.8, W, C)
    parapet(M - 7.7, M + 7.7, -36.8, -27, 20.2, 21.5)
    # Corner blocks of the wings and of the middle.
    for a in (-2.8, 7.9, 33.8, 44.5):
        p.append(part(b(a, a + 1.4, -37.8, -36.4), 0, 17.6))
    for a in (M - 3.9, M + 2.9):
        p.append(part(b(a, a + 1.0, -37.1, -36.1), 9.6, 22.0))
    p.append(part(b(9.2, M - 7.7, -35.6, -35.0), W, 16.4))
    p.append(part(b(M + 7.7, 33.9, -35.6, -35.0), W, 16.4))
    # The rounded rear below the stage house.
    rear = [(12.6, 10)] + [(16.2 - 3.6 * math.cos(math.radians(t)), 10 + 3.7 * math.sin(math.radians(t))) for t in (30, 60, 90)]
    p.append(part(ring(rear + [(2 * M - a, o) for a, o in reversed(rear)]), 0, 8.6))
    # The porch: round-cornered sides, the square arched bay between them, the balcony wall on top.
    side = [(M - 7.4, -36.8)] + [(M - 4.4 - 3.0 * math.cos(math.radians(t)), -37.6 - 3.0 * math.sin(math.radians(t))) for t in (0, 30, 60, 90)] + [(M - 4.0, -40.6), (M - 4.0, -36.8)]
    for r in (side, [(2 * M - a, o) for a, o in side]):
        p.append(part(ring(r), 0, 10.2))
    p += [
        part(b(M - 4.8, M - 3.4, -42.0, -36.8), 0, 10.4),
        part(b(M + 3.4, M + 4.8, -42.0, -36.8), 0, 10.4),
        part(b(M - 3.4, M + 3.4, -42.0, -36.8), 8.4, 10.4),
        part(b(M - 3.4, M - 2.0, -42.0, -36.8), 7.5, 8.4),
        part(b(M + 2.0, M + 3.4, -42.0, -36.8), 7.5, 8.4),
        part(b(M - 3.4, M + 3.4, -42.0, -36.8), 0, 3.3),
    ]
    # The stair.
    for i in range(6):
        p.append(part(b(M - 4.6, M + 4.6, -42.0 - 0.9 * (i + 1), -42.0 - 0.9 * i), 0, 3.0 - 0.5 * i))
    # The loggias on the two ends: a closed base, posts, and the balcony over them.
    for a0, a1, x in ((45.8, 49.3, 48.6), (-6.3, -2.7, -6.3)):
        p.append(part(b(a0, a1, -32.3, -18.3), 0, 4.2))
        p.append(part(b(a0, a1, -32.3, -18.3), 9.4, 10.8))
        for o in (-32.3, -28.0, -23.3, -19.0):
            p.append(part(b(x, x + 0.7, o, o + 0.7), 4.2, 9.4))
    o = ring([(-2.7, -37.6), (9.2, -37.6), (9.2, -36.8), (14.1, -36.8), (14.1, -39), (16.75, -42), (16.75, -47.4), (26.35, -47.4), (26.35, -42),
              (29, -39), (29, -36.8), (33.9, -36.8), (33.9, -37.6), (45.8, -37.6), (45.8, -32.3), (49.3, -32.3), (49.3, -18.3), (45.8, -18.3),
              (45.8, -12.8), (37.3, -12.8), (37.3, 1), (33.1, 1), (33.1, 10), (30.5, 10), (26.9, 13.7), (16.2, 13.7), (12.6, 10), (10, 10),
              (10, 1), (5.8, 1), (5.8, -12.8), (-2.7, -12.8), (-2.7, -18.3), (-6.3, -18.3), (-6.3, -32.3), (-2.7, -32.3)])
    # The tall middle with its great blind arch over the porch, the wings, the stair.
    mark = ['...#.#.#...',
            '...#####...',
            '...##.##...',
            '#.##...##.#',
            '###########',
            '#.#######.#',
            '####...####',
            '#.##...##.#',
            '####...####',
            '###########',
            '...#####...']
    return {'o': [o], 'p': p, 'v': 109, 'g': mark}
