"""Röhsska museet, Gothenburg, by Carl Westman (built 1912-13, opened 1916).

A long red brick house on Vasagatan under one great two-slope tiled roof between gables, with a stair tower and a lower
gabled wing behind it round a courtyard, and a flat concrete-faced hall on Chalmersgatan (1937, raised in 1964).

Measured: plans and all four elevations in the 2021 care plan by the owner, Higab, scaled so that the front is the 54.2 m
OpenStreetMap maps. The elevations differ from one another by up to a tenth in height, so heights are means of them, good
to about a metre. The set-backs of the wing's upper roof are estimated. Photographs in the same plan (all sides) and on
Wikimedia Commons agree. The school building across the end of the courtyard is left out.

`along` runs north-east with the front on Vasagatan, `out` south-east from that front into the courtyard.
"""


def draw(h):
    b = 52
    # Origin on the front wall, below the record's own point.
    lat0, lon0 = h.site(b, 57.7, 11.97333).at(0, 4.7)[::-1]
    s = h.site(b, lat0, lon0)
    part, box = h.part, s.box
    front, rear = b + 270, b + 90
    p = []

    def slope(a0, a1, o0, o1, base, top, down):
        q = part(box(a0, a1, o0, o1), base, top, round(top - base, 2), 'skillion')
        q[5] = down
        p.append(q)

    def gable(a0, a1, o0, o1, base, top, roof, down):
        q = part(box(a0, a1, o0, o1), base, top, roof, 'gabled')
        q[5] = down
        p.append(q)

    # The main house: the two end bays, and a middle that is deeper to the rear and a little higher.
    for a0, a1, deep, ridge in ((-27.9, -19.2, 15.4, 21.9), (-19.2, 17.2, 17.7, 22.8), (17.2, 26.3, 15.4, 21.9)):
        p.append(part(box(a0, a1, 0, deep), 0, 14.0))
        p.append(part(box(a0, a1, 2, deep - 2), 14.0, 17.9))
        slope(a0, a1, 0, 2, 14.0, 17.9, front)
        slope(a0, a1, deep - 2, deep, 14.0, 17.9, rear)
        slope(a0, a1, 2, 7.7, 17.9, ridge, front)
        slope(a0, a1, 7.7, deep - 2, 17.9, ridge, rear)
    # Two chimneys where the bays meet the middle, on the rear slope.
    for a in (-19.2, 17.2):
        p.append(part(box(a - .5, a + .6, 7.7, 10.8), 17.9, 24.4))
    # The gabled dormer over the entrance, the steps, the corner porch and the bay window.
    gable(-2.9, .9, -.1, 4, 14.0, 18.3, 1.9, b)
    p.append(part(box(-4, 2, -3.2, 0), 0, .6))
    p.append(part(box(-3.4, 1.4, -2.2, 0), .6, 1.2))
    gable(-24.3, -21, -2.1, 0, 0, 4.5, 1.7, b)
    p.append(part(s.ring([(18.4, 0), (19.2, -1.1), (20.7, -1.1), (21.5, 0)]), 1.7, 6.6))
    # The stair tower on the courtyard.
    gable(-4, 4.6, 12, 23.6, 0, 20.4, 2.9, b)
    # The wing on Teatergatan: a low range with a set-back upper floor, then a gabled house across its end.
    p.append(part(box(14.2, 25.4, 15.4, 28.5), 0, 6.2))
    slope(23.6, 25.4, 15.4, 28.5, 6.2, 7.5, b)
    gable(14.6, 23.6, 15.4, 32, 6.2, 12.4, 3.4, b)
    gable(10.7, 25.4, 28.5, 36.8, 0, 12.8, 3.8, rear)
    p.append(part(box(18.6, 20.2, 21, 22.6), 11, 14.3))
    p.append(part(box(17.2, 19, 32, 33.6), 11.5, 14.6))
    # The hall on Chalmersgatan with its raised roof strip.
    p.append(part(box(-27.6, -18.7, 15.4, 41.5), 0, 8.4))
    slope(-26, -18.7, 18.4, 38.6, 8.4, 9.7, b + 180)
    outer = s.ring([(-27.9, 0), (26.3, 0), (26.3, 15.4), (25.4, 15.4), (25.4, 36.8), (10.7, 36.8), (10.7, 28.5), (14.2, 28.5), (14.2, 17.7),
                    (4.6, 17.7), (4.6, 23.6), (-4, 23.6), (-4, 17.7), (-18.7, 17.7), (-18.7, 41.5), (-27.6, 41.5), (-27.6, 15.4), (-27.9, 15.4)])

    # Its mark: the long front under its great roof, two chimneys, the little dormer over the door.
    mark = ['..#.....#..',
            '###########',
            '###########',
            '#####.#####',
            '####...####',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####']
    # From Vasagatan, looking south-east.
    return {'o': [outer], 'p': p, 'v': 120, 'g': mark}
