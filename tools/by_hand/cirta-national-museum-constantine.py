"""Cirta National Museum (Musee public national Cirta), Coudiat Aty, Constantine: a museum in the manner of a Greco-Roman
villa, completed in 1930 by the architect Castelet and opened as the Musee Gustave Mercier (record at MIT's Dome archive).

A two-storey block on a high basement, with a U-shaped plan: two wings hold a court open to the north-east, closed at its
mouth by a lower portico of four columns above a flight of twelve steps. A flat roof with a wide overhang, a glazed lantern
over the rear part, and round engaged columns the height of the wall.

Sources: two photographs of 2006 (rossignolneuf, Flickr), one of the entrance and one of the west corner; five dated Esri
satellite pictures; the outline mapped in OpenStreetMap, which they confirm (40 m by 27 m, court 10.3 m by 14 m). Measured on
the satellite pictures: the lantern. Estimated from the photographs, against the steps and the parked cars: eaves about
12.5 m, portico 7 m, basement floor 1.9 m, the places of the columns. The lantern's height is a guess. The south-east side
is seen only from above and is drawn plain.

`along` runs north-east with the long sides, `out` runs south-east from the street side.
"""


def draw(h):
    s = h.site(36, 36.3628052, 6.606884)
    P, b = h.part, s.box
    L, W, C0, C1, D = 40.0, 27.1, 8.7, 19.0, 26.0
    u = [(0, 0), (L, 0), (L, C0), (D, C0), (D, C1), (L, C1), (L, W), (0, W)]
    e = 0.95
    eaves = [(-e, -e), (L + e, -e), (L + e, C0 + e), (D + e, C0 + e), (D + e, C1 - e), (L + e, C1 - e), (L + e, W + e), (-e, W + e)]
    k = 0.15
    foot = [(-k, -k), (L + k, -k), (L + k, C0 + k), (D + k, C0 + k), (D + k, C1 - k), (L + k, C1 - k), (L + k, W + k), (-k, W + k)]
    p = [P(s.ring(foot), 0, 1.9), P(s.ring(u), 1.9, 12.0), P(s.ring(eaves), 12.0, 12.5)]
    # the engaged columns: corners, the bays of the street side, of the garden side, of the wings' ends
    cols = [(a, 0) for a in (0, 5, 8, 13, 16, 21, L)] + [(0, o) for o in (5, W - 5, W)]
    cols += [(L, C0 - 0.9), (L, C1 + 0.9), (L, W)]
    p += [P(s.circle(a, o, 0.5, 12), 0, 12.0) for a, o in cols]
    # the portico: side walls, frieze over four columns, the steps between their cheeks
    q0, q1, m = L - 5.2, L - 4.2, (C0 + C1) / 2
    p += [P(b(q0, q1, C0, m - 3.3), 0, 7.0), P(b(q0, q1, m + 3.3, C1), 0, 7.0), P(b(q0, q1 + 0.2, m - 3.3, m + 3.3), 5.4, 7.0),
          P(b(D, q1, C0, C1), 0, 1.9)]
    p += [P(s.circle(q1 - 0.4, m + d, 0.27, 10), 1.9, 5.4) for d in (-2.7, -0.9, 0.9, 2.7)]
    p += [P(b(q1, q1 + 0.75 * (i + 1), m - 3.7, m + 3.7), round(1.9 - 0.38 * (i + 1), 2), round(1.9 - 0.38 * i, 2)) for i in range(5)]
    p += [P(b(q1, q1 + 3.9, o, o + 0.7), 0, 1.3) for o in (m - 4.4, m + 3.7)] + [P(b(q1, q1 + 2, o, o + 0.7), 1.3, 2.1) for o in (m - 4.4, m + 3.7)]
    # the lantern over the rear hall, the small skylight behind the court
    la, lo = s.of([6.6071 - 2.2 / s.k, 36.3629 - 6.2 / 111320])
    p += [P(b(la - 3.8, la + 3.8, lo - 6.9, lo + 6.9), 12.5, 13.0), P(b(la - 3.2, la + 3.2, lo - 6.3, lo + 6.3), 13.0, 13.5),
          P(b(la - 2.6, la + 2.6, lo - 5.7, lo + 5.7), 13.5, 13.9), P(b(20.5, 23.3, m - 2, m + 2), 12.5, 13.0)]
    # Mark: the two wings, the portico and its steps between them.
    g = ['####...####',
         '.##.....##.',
         '.##.....##.',
         '.##.....##.',
         '.#########.',
         '.#########.',
         '.##.#.#.##.',
         '.##.#.#.##.',
         '.#########.',
         '.#########.',
         '###########']
    return {'o': [s.ring(u)], 'p': p, 'v': 194, 'g': g}
