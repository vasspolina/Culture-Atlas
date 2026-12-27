"""Museo Maritimo y del Presidio de Ushuaia: the former prison, five two-storey pavilions fanning out from one hall.

Measured: the plan, from OpenStreetMap's outline, which the five arms fit to within a metre as one repeated shape
(45 m of cells, then a cross bar 26 m long that ends in two round-ended pavilions); Esri World Imagery and an aerial
photograph on Wikimedia Commons show how the outline divides into roofs: the raised skylight down each arm, the tall
hall in the middle, the six-sided building with its lantern and the small pink pavilion between the arms.
Estimated: every height, from two storeys of windows, doors and parked cars in photographs taken at the round end of one
pavilion and at the entrance (Flickr). The wooden sheds and the hoarding beside the hall are left out.
In each arm's own frame `along` runs outward from the hall, `out` to its right; the rest is in metres north and east of
-54.80346, -68.29694.
"""

LAT, LON = -54.80346, -68.29694
ARMS = [((0.6, 29.5), 64.5), ((2.5, 17.0), 93.6), ((-4.6, 9.0), 154.9), ((-13.8, 9.9), 211.8), ((-20.4, 20.0), 243.9)]


def draw(h):
    m = h.site(0, LAT, LON)      # along = north, out = east
    part = h.part
    p, o = [], []
    for (e, n), bearing in ARMS:
        s = h.site(bearing, LAT + n / 111320, LON + e / m.k)
        p.append(part(s.box(-1, 23, -4.5, 4.7), 0, 8.0, 1.6, 'gabled'))
        p.append(part(s.box(23, 46, -5.6, 6.0), 0, 8.2, 1.8, 'gabled'))
        p.append(part(s.box(0, 46.5, -1.7, 1.7), 6.8, 9.6, .7, 'gabled'))
        p.append(part(s.box(45.6, 52.6, -8.8, 9.0), 0, 9.2, 1.8, 'gabled'))
        for sign in (-1, 1):
            b0, b1 = sorted((8.7 * sign, 13.3 * sign))
            p.append(part(s.box(43.6, 54.0, b0, b1), 0, 9.6, 1.9, 'hipped'))
            p.append(part(s.circle(49.2, 13.0 * sign, 3.7, 20), 0, 8.6, 1.0, 'cone'))
        o.append(s.ring([(-1, -4.5), (23, -4.5), (23, -5.6), (45.6, -5.6), (43.6, -8.7), (43.6, -13.3), (46, -13.3),
                         (47, -16), (49.2, -16.7), (51.4, -16), (52.5, -13.3), (54, -13.3), (54, -8.7), (52.6, -8.7),
                         (52.6, 8.7), (54, 8.7), (54, 13.3), (52.5, 13.3), (51.4, 16), (49.2, 16.7), (47, 16),
                         (46, 13.3), (43.6, 13.3), (43.6, 8.7), (45.6, 6.0), (23, 6.0), (23, 4.7), (-1, 4.7)]))
    en = lambda pts: m.ring([(n, e) for e, n in pts])
    # The hall in the middle, taller than the arms.
    hall = en([(-20.6, 36.3), (-13.1, 39.9), (-3.0, 34.9), (2.8, 26.2), (0.4, 15.3), (-7.4, 10.9), (-16.1, 14.5), (-20.9, 23.3)])
    p.append(part(hall, 0, 13.0, 3.0, 'hipped'))
    p.append(part(en([(-26, 21), (-20, 24), (-18, 20), (-24, 17)]), 0, 6.5))
    # The six-sided building between two arms, its lantern and chimney, and the passage to the arm.
    six = en([(14.9, -7.2), (23.7, 5.1), (36.5, 4.4), (42.6, -8.0), (32.5, -18.1), (20.9, -17.2)])
    p.append(part(six, 0, 7.6, 3.2, 'pyramidal'))
    p.append(part(m.circle(-8.2, 27.0, 4.1, 6), 5.0, 11.2, 1.8, 'pyramidal'))
    p.append(part(m.box(-11.5, -10.1, 20.6, 22.0), 0, 12.2))
    p.append(part(en([(12.9, -15.2), (17.4, -12.2), (18.3, -13.8), (13.9, -16.5)]), 0, 3.0))
    # The small pink pavilion.
    pink = en([(-12.4, -22.2), (-17.8, -18.3), (-16.6, -13.2), (-9.8, -11.7), (-6.7, -19.1)])
    p.append(part(pink, 0, 5.0, 2.4, 'pyramidal'))
    mark = ['....###....',
            '....###....',
            '##.#####.##',
            '.#########.',
            '##..###..##',
            '...##.##...',
            '..##...##..',
            '.##.....##.',
            '####...####',
            '##.......##']
    return {'o': [hall] + o + [six, pink], 'p': p, 'v': 272, 'g': mark}
