"""Museum of Aviation (Muzej vazduhoplovstva), Belgrade airport (Ivan Štraus; opened 21 May 1989).

A ring of mirrored glass, bulging like a tyre, carried on flaring concrete ribs over a small glazed ground floor.

Measured: the ring's place and its 71 m width (OpenStreetMap, way 23926095, a circle); the roof's rings, its middle plate,
the glass cap and the brick terrace on the north-east (Esri World Imagery aerial photograph).
Estimated: every height. The glass runs from about 9 to 25.5 m, scaled from two photographs taken from the ground
(architectuul.com and the Belgrade tourist office) with the width as the measure, give or take 2 to 3 m. The number of
ribs (12), the width of the ground floor and the terrace's 1.5 m are read by eye. No published dimensions were found.
The aircraft in the grounds are left out.

`along` runs north and `out` east, from the middle of the ring.
"""
import math


def draw(h):
    s = h.site(0, 44.81905, 20.285507)
    part = h.part
    p = []

    def ring(r_out, r_in, z0, z1):  # a band with a hole in it
        return [[s.circle(0, 0, r_out, 48), s.circle(0, 0, r_in, 48)[::-1]], z0, z1, 0, '', None, 0]

    # The brick terrace in front of the entrance.
    terrace = [(39.3, 68.1), (72.3, 25.5), (53.3, 13.5), (37.3, 14.5), (28, 26), (24.3, 38.5), (26.3, 49.5)]   # east, north
    p.append(part(s.ring([(n, e) for e, n in terrace]), 0, 1.5))
    # The glazed ground floor, and the ribs that open outwards under the ring.
    p.append(part(s.circle(0, 0, 17, 36), 0, 8.4))
    for i in range(12):
        t = 2 * math.pi * (i + .5) / 12
        c, n = math.cos(t), math.sin(t)

        def rib(r0, r1, w):
            return s.ring([(r0 * c - w * n, r0 * n + w * c), (r1 * c - w * n, r1 * n + w * c),
                           (r1 * c + w * n, r1 * n - w * c), (r0 * c + w * n, r0 * n - w * c)])
        p.append(part(rib(16, 20.5, .8), 0, 5.4))
        p.append(part(rib(16, 25.5, 1.6), 5.4, 7.4))
    p.append(part(s.circle(0, 0, 28.5, 48), 7.4, 8.4))
    # The glass: bands whose radius follows the bulge, widest a little under the middle.
    z0, z1, n = 8.4, 25.4, 9
    for i in range(n):
        a, b = z0 + (z1 - z0) * i / n, z0 + (z1 - z0) * (i + 1) / n
        u = ((a + b) / 2 - 16.4) / 9
        p.append(part(s.circle(0, 0, round(28.6 + 6.9 * math.sqrt(max(0, 1 - u * u)), 2), 48), round(a, 2), round(b, 2)))
    # The roof: the ribs' ends round the edge, the sloping ring inside them, the middle plate and its glass cap.
    p.append(ring(30.6, 25.8, 25.4, 26.4))
    p.append(ring(25.8, 15.5, 25.4, 25.8))
    p.append(part(s.circle(0, 0, 4.4, 16), 25.4, 27.6, 1.6, 'cone'))
    mark = ['...........',
            '..#######..',
            '.#.#.#.#.#.',
            '#.#.#.#.#.#',
            '##.#.#.#.##',
            '#.#.#.#.#.#',
            '.#########.',
            '...#.#.#...',
            '...#.#.#...',
            '..#######..']
    return {'o': [s.circle(0, 0, 35.5, 36)], 'p': p, 'v': 215, 'g': mark}
