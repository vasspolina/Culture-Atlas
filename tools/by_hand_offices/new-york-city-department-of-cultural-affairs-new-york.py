"""Surrogate's Courthouse, 31 Chambers Street, New York (John R. Thomas, then Horgan and Slattery, 1907): the Department of
Cultural Affairs has its second floor.

The plan is OpenStreetMap's outline, about 59 by 46 m, which agrees with the 191 by 152 ft on Wikipedia. Published there:
seven storeys, the figures on the roof nearly 150 ft (46 m) up; a two-storey rusticated base, three storeys behind Corinthian
colonnades on Chambers and Reade Streets (four single columns between two pairs), a cornice above the fifth storey and one
above the sixth, the seventh in a mansard with dormers in all but the end bays. Photographs: Wikimedia Commons, "31 Chambers
cloudy jeh", "Chambers St Centre St td (2022-03-04) 24": tall chimneys, the larger middle dormer, three doors.
Estimated: storey heights, the depth of the cornices, the size of the columns, dormers and chimneys.
Not drawn: the small light court in the middle, which the roof covers here; the sculpture.
`along` runs southeast with Chambers Street from the west corner, `out` runs towards the street.
"""


def draw(h):
    s = h.site(121, 40.713541, -74.004676)
    part, W, D = h.part, 58.9, 46.0
    ring = h.mapped['o'][0]
    p = []
    for lo, hi in ((0, 6.2), (6.2, 11.4), (11.4, 12.2), (26.6, 28.2), (28.2, 32.4)):
        p.append(part(ring, lo, hi))
    for lo, hi in ((12.2, 17.2), (17.2, 22.0), (22.0, 26.6)):       # the wall stands back behind the columns
        p.append(part(s.box(0, W, -D, 0), lo, hi))
    def wide(d, lo, hi):
        return part(s.box(-d, W + d, -D - d, d), lo, hi)
    p += [wide(0.5, 26.6, 27.4), wide(1.0, 27.4, 28.2), wide(0.7, 32.4, 32.9), wide(1.3, 32.9, 33.6)]
    p.append(part(s.box(0.6, W - 0.6, -D + 0.6, -0.6), 33.6, 41.6, 8.0, 'mansard'))
    # The colonnades, on Chambers Street and on Reade Street behind.
    mid = W / 2
    cols = [-13.4, -11.6, -6.9, -2.3, 2.3, 6.9, 11.6, 13.4]
    for sign, face in ((1, 0.0), (-1, -D)):
        o = lambda x: face + sign * x
        box = lambda a0, a1, x0, x1: s.box(a0, a1, *sorted((o(x0), o(x1))))
        p.append(part(box(mid - 14.9, mid + 14.9, -1.2, 2.3), 27.4, 28.2))
        p.append(part(box(mid - 14.9, mid + 14.9, -1.2, 2.5), 32.9, 33.6))
        for c in cols:
            p.append(part(s.circle(mid + c, o(0.9), 0.62, 10), 12.2, 26.6))
        for c in (-6.0, 0, 6.0):                 # the three doors
            p.append(part(box(mid + c - 1.7, mid + c + 1.7, -1.2, 2.3), 0, 7.4, 1.7, 'round'))
        for c, w, t in ((-17.6, 1.4, 38.2), (-11.4, 1.4, 38.2), (-5.7, 1.4, 38.2), (0, 2.9, 41.4), (5.7, 1.4, 38.2), (11.4, 1.4, 38.2), (17.6, 1.4, 38.2)):
            p.append(part(box(mid + c - w, mid + c + w, -4.2, -0.4), 33.6, t, 1.6 if w < 2 else 2.4, 'gabled'))
        for c in (-20.6, 20.6):
            p.append(part(box(mid + c - 0.9, mid + c + 0.9, -7.2, -4.8), 33.6, 44.4))
    for a0, a1 in ((0.4, 4.2), (W - 4.2, W - 0.4)):
        for c in (-12, -6, 0, 6, 12):
            w = 2.4 if not c else 1.4
            p.append(part(s.box(a0, a1, -D / 2 + c - w, -D / 2 + c + w), 33.6, 40.6 if not c else 38.2, 1.8, 'gabled'))
    mark = ['..#..#..#..',
            '.#########.',
            '#.#.#.#.#.#',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '####.#.####',
            '####.#.####']
    return {'o': [ring], 'p': p, 'v': 350, 'g': mark}
