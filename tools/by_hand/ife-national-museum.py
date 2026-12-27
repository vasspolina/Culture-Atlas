"""Ife National Museum, Enuwa Square, Ile-Ife: a one-storey colonial building of 1948, opened as a museum in 1954 (Wikipedia).

Four ranges round an open court. The front range is curved, bowed towards the square, with the arched entrance in a pier at
its middle, up four steps; two straight wings run back from it to a deeper range across the rear. Low verandas run along
the court on three sides. Low-pitched metal roofs.

Sources: two photographs of the entrance (Wikimedia Commons, 2013; itravelanddance, Flickr, 2017), four dated Esri satellite
pictures, and the outline and court mapped in OpenStreetMap, which the pictures confirm. Measured on the map: about 29 m
wide and 31 m deep, court 13 m by 12 to 14 m. Estimated from the photograph against the door: eaves 4.7 m, floor 1 m, the pier 4.5 m
wide. Guesses: the pitch of the roofs, the height of the verandas (their roofs are seen from above, their columns through the
door), and that the entrance stands exactly at the middle of the curve. The rear is seen only from above.

`along` runs south-east with the rear range, `out` runs south-west, away from the square, so the front lies at out = -31.
"""


def draw(h):
    s = h.site(124, 7.4825829, 4.559756)
    P, b = h.part, s.box
    outer = [(0, -7.5), (-0.6, -26.2), (6.5, -29.4), (14.3, -31.1), (21.6, -30.0), (27.8, -26.6), (28.8, -7.5)]
    inner = [(5, -7.5), (4.8, -22.6), (8.0, -23.9), (14.3, -25.2), (20.6, -24.4), (23.2, -22.6), (23.8, -7.5)]
    court = [(7.8, -7.5), (7.6, -19.0), (10.6, -20.2), (14.2, -20.9), (17.8, -20.2), (20.6, -19.0), (20.8, -7.5)]

    def band(f0, f1):
        """The strip of the three front ranges between two fractions of their depth, 0 outside, 1 on the court side."""
        mix = lambda f: [(o[0] + (i[0] - o[0]) * f, o[1] + (i[1] - o[1]) * f) for o, i in zip(outer, inner)]
        return s.ring(mix(f0) + mix(f1)[::-1])

    p = [P(band(-0.03, 1), 0, 1.0), P(band(0, 1), 1.0, 4.6)]
    n = 6
    p += [P(band(-0.1 + 0.6 * i / n, 1.1 - 0.6 * i / n), round(4.6 + 0.25 * i, 2), round(4.85 + 0.25 * i, 2)) for i in range(n)]
    # the verandas on the court: a floor, columns, a lean-to roof
    p.append(P(s.ring(inner + court[::-1]), 0, 0.8))
    for i in range(3):
        edge = [(c[0] + (q[0] - c[0]) * i / 3, c[1] + (q[1] - c[1]) * i / 3) for q, c in zip(inner, court)]
        p.append(P(s.ring(inner + edge[::-1]), round(3.4 + 0.3 * i, 2), round(3.7 + 0.3 * i, 2)))
    posts = [(7.8, -8.6), (7.75, -12), (7.7, -15.5), (7.9, -18.8), (11.2, -20.1), (14.2, -20.6), (17.2, -20.1), (20.3, -18.8), (20.5, -15.5), (20.6, -12), (20.6, -8.6)]
    p += [P(s.circle(a, o, 0.2, 8), 0.8, 3.4) for a, o in posts]
    # the rear range
    p += [P(b(0, 28.9, -7.5, 0), 0, 4.6), P(b(-0.5, 29.4, -8.0, 0.5), 4.6, 6.8, 2.0, 'hipped')]
    # the entrance pier and its steps
    p += [P(b(12.05, 16.55, -31.5, -29.0), 0, 4.6), P(b(11.6, 17.0, -32.0, -30.0), 4.6, 4.85)]
    p += [P(b(11.9 - 0.12 * i, 16.7 + 0.12 * i, -32.0 - 0.4 * i, -31.0), round(0.75 - 0.25 * i, 2), round(1.0 - 0.25 * i, 2)) for i in range(4)]
    # Mark: the arched door in its pier, the low roofs to each side.
    g = ['...#####...',
         '.#########.',
         '###########',
         '.#########.',
         '.###...###.',
         '.##.....##.',
         '.##.....##.',
         '.##.....##.',
         '.##.....##.',
         '.#########.',
         '..#######..']
    o = [(0, 0)] + outer[1:-1] + [(28.9, 0)]
    return {'o': [s.ring(o), s.ring(court)], 'p': p, 'v': 200, 'g': g}
