"""Palazzo Mansi, Via Galli Tassi 43, Lucca: a long tall palace on the street, with a lower range behind it that opens on the garden court in a loggia of
arches on the first floor, and a wing across the north end of the court over a ground-floor arcade.

Measured, from Tuscany's open data: the walls (building survey of 2000, front 49.5 m) and the roofs (2021 1 m surface model), counted from the court,
16.2 m above the sea: palace eaves 18.6, ridge 21.6; loggia range and wing 13.7 at the eaves (the survey gives 13.6), 14.7 at the top.
From photographs of the court seen from the south: the loggia, its sill at about 7.7 m and the crowns of its arches at about 11, the wing's arcade.
Estimated: nine loggia bays of 3.1 m, its depth, the size of the arcade openings; the arches are drawn square. The street front is seen only at an
angle (portal and barred windows). Taken as the museum's: the two units of the survey round the palace; no source draws its limits, and the lower
piece at the south end may be another owner's.

`along` runs north, `out` east to the street; the court lies on the side of minus `out`.
"""


def draw(h):
    s = h.site(0, 43.84361, 10.49905)
    r, part = s.ring, h.part

    def lean(ring, base, high, low, falls):
        q = h.part(s.ring(ring), base, high, high - low, 'skillion')
        q[5] = falls
        return q
    outer = lambda a: -9.2 + (a - 12.6) * .158             # court face of the loggia range
    inner = lambda a: -5.4 + (a - 16.1) * .145             # west wall of the palace
    strip = lambda a0, a1, d0, d1: [(a0, outer(a0) + d0), (a1, outer(a1) + d0), (a1, outer(a1) + d1), (a0, outer(a0) + d1)]
    palace = [(27.6, 9.9), (-21.9, 9.7), (-22.2, 6.4), (-19.2, 5.7), (-17, -2.5), (-15, -9.9), (18.4, -5), (29, -3.8)]
    E, F = 18.6, 13.7
    p = [part(r(palace), 0, E),
         lean([(28, 10.8), (-22, 10.6), (-22.3, 6.2), (-19.4, 5.5), (-17.4, -1.2), (28.8, 1.6)], E, 21.6, E, 90),
         lean([(28.8, 1.6), (-17.4, -1.2), (-15.2, -10.7), (18.4, -5.8), (29.2, -4.6)], E, 21.6, E, 270)]
    # loggia range: closed below, open arches on the first floor, attic above
    n0, n1 = 12.6, -15.3
    w = (n0 - n1) / 9
    p += [part(r([(n0, outer(n0)), (n1, outer(n1)), (n1, inner(n1)), (n0, inner(n0))]), 0, 7.7)]
    p += [part(r(strip(n1, n0, 3.4, 4.2)), 7.7, 11)]
    p += [part(r(strip(n0 - i * w - .22, n0 - i * w + .22, 0, .45)), 7.7, 11) for i in range(1, 9)]
    p += [lean([(n0, outer(n0) - .7), (n1, outer(n1) - .7), (n1, inner(n1)), (n0, inner(n0))], 11, 14.7, F, 278.5)]
    # the south end, closed
    p += [part(r([(n1, outer(n1)), (-25.4, -15.2), (-25.8, -11.9), (-31.5, -12.8), (-32.2, -6.7), (-20.5, -4.7), (-16.4, -4.5), (n1, inner(n1))]), 0, 13.4),
          lean([(n1, outer(n1) - .7), (-25.4, -15.9), (-25.8, -11.7), (n1, -10.3)], 13.4, 14.8, F, 278.5),
          lean([(n1, -10.3), (-25.8, -11.7), (-31.6, -12.6), (-32.3, -6.2), (-20.5, -4.3), (-16.4, -4.3)], 13.4, 14.8, 13.4, 98.5)]
    # north wing on its arcade; its ridge runs across the court's end
    k = lambda o, d: (12.6 - (o + 9.2) * .138 + d, o)       # d metres north of its court face
    p += [part(r([k(-9.2, 2.5), k(-22.8, 2.5), (20.9, -21.3), (20, -17.1), (18.9, -8.8), (18.4, -5), (12.6, inner(12.6))]), 0, 6.6),
          part(r([k(-9.2, 0), k(-23, 0), (20.9, -21.3), (20, -17.1), (18.9, -8.8), (18.4, -5), (12.6, inner(12.6))]), 6.6, F)]
    p += [part(r([k(o, 0), k(o - .5, 0), k(o - .5, .5), k(o, .5)]), 0, 6.6) for o in (-9.2, -13.5, -18, -22.5)]
    g = part(r([k(-9.2, -.6), k(-23, -.6), (21.3, -21.6), (19.2, -9.2)]), F, 14.7, 1, 'gabled')
    g[5] = 172
    p += [g, part(r([(18.8, -7.8), (18.4, -5), (16.1, -5.4), (16.5, -8.1)]), F, 15.8)]
    court = [(27.6, 9.9), (-21.9, 9.7), (-22.2, 6.4), (-19.2, 5.7), (-16.4, -4.5), (-20.5, -4.7), (-32.2, -6.7), (-31.5, -12.8), (-25.8, -11.9), (-25.4, -15.2),
             (12.6, -9.2), (14.5, -23), (20.9, -21.3), (18.4, -5), (29, -3.8)]
    return {'o': [r(court)], 'p': p, 'v': 45,
            'g': ['...########',
                  '...########',
                  '###########',
                  '#.##.#.#.##',
                  '###########',
                  '#.##.#.#.#.',
                  '####.#.#.#.',
                  '###########',
                  '#.#.###.###',
                  '#.#.#.#.#.#',
                  '#.#.#.#.###']}
