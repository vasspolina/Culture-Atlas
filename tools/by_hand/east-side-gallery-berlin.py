"""East Side Gallery, Muehlenstrasse, Berlin: 1.3 km of the Berlin Wall's inner wall along the Spree, painted in 1990.

There is no building but the wall itself: a thin concrete screen on a sloping foot, with a round pipe along its top. It is
drawn in the lengths that still stand, with the gaps cut through it, the length that stands apart nearer the river, and
the small white gatehouse behind it that is the visitor information.

Measured: the course, the gaps and the thickness from OpenStreetMap's outlines of the wall (relation 6807791, seven
pieces; the city monument office's map shows the same course); the gatehouse's height, 3.6 m, from Berlin's building
model (LoD2, basemap.de). Published: the wall's height, 3.6 m, and its length, 1316 m (deutschland.de, Wikipedia).
Estimated from photographs on the Berlin Wall Foundation's site: the pipe (0.4 m) and the foot (0.45 m high, 1.1 m wide).
Left out: a side length at the far north-west end that the monument map marks but no photograph found shows.

`along` runs north-west down Muehlenstrasse from the Oberbaum Bridge (bearing 302), `out` towards the street, away from
the Spree.
"""
import math

# The middle of each standing length, (along, out).
LENGTHS = [
    [(-99.4, 19.2), (-91.3, 18.4), (-80.9, 16.9), (-71.3, 15.8)],
    [(-57.4, 14.5), (-45.1, 13.8), (-26.4, 12.3), (-7.9, 11.1), (6.3, 10.7), (22.3, 10)],
    [(43.8, 9.5), (68.3, 8.6), (92, 7.9), (122.6, 6.8), (152.7, 6), (186.1, 5.1), (218.9, 4.1)],
    [(258.6, 3), (276.1, 2.7), (299.2, 2.7), (322.2, 2.6), (348.4, 2.7), (377.6, 2.8), (397.8, 3.2), (407.9, 3.4), (427, 4.3),
     (444.8, 5.5), (464.5, 7.5), (484.3, 9.8), (504.1, 13.2), (532.2, 19.3), (546.3, 22.6), (560.3, 26.2)],
    [(566.2, 27.9), (574.1, 30.5), (592, 36), (602.3, 39.6), (626, 47.7)],
    [(632.4, 49.7), (648.6, 56), (664, 62), (681.3, 68.2), (707.8, 77.5), (736.9, 88.6), (758.8, 96.5), (781.4, 104.6), (808.6, 114.7),
     (822, 119.4), (834.2, 122.5), (844, 124), (861.6, 126.6), (880.4, 129.4), (895.6, 131.4)],
]


def draw(h):
    s = h.site(302, 52.503055555, 13.444722222)
    part = h.part

    def strip(line, w):
        """A band of width w along a line."""
        left, right = [], []
        for i, (a, o) in enumerate(line):
            (a0, o0), (a1, o1) = line[max(i - 1, 0)], line[min(i + 1, len(line) - 1)]
            d = math.hypot(a1 - a0, o1 - o0)
            na, no = -(o1 - o0) / d * w / 2, (a1 - a0) / d * w / 2
            left.append((a + na, o + no))
            right.append((a - na, o - no))
        return s.ring(left + right[::-1])

    p, outline = [], []
    # One length stands on its own, nearer the river, behind the rest.
    for line in LENGTHS + [[(285.6, -7.2), (325.6, -7.7)]]:
        p.append(part(strip(line, 1.1), 0, .45))
        p.append(part(strip(line, .3), .45, 3.2))
        p.append(part(strip(line, .45), 3.2, 3.6))
        outline.append(strip(line, 1.1))
    # The gatehouse behind the wall.
    p.append(part(s.box(33.6, 43.6, 5.7, 9.3), 0, 3.6))
    outline.append(s.box(33.6, 43.6, 5.7, 9.3))
    # A length of wall in its panels, the pipe on top and the foot below.
    mark = ['###########',
            '###########',
            '...........',
            '###.###.###',
            '###.###.###',
            '###.###.###',
            '###.###.###',
            '###########']
    return {'o': outline, 'p': p, 'v': 212, 'g': mark}
