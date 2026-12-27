"""Borneo Cultures Museum, Kuching (opened 2022; architects Arkitek KDI, John Lau).

A block of galleries clad in gold lozenges, inside a colonnade of tall columns that spread into pointed arches. Every arch
runs back into the gold roof as a ridge; the wide arch in the middle of each side is the tallest, and its ridge climbs to
the peak at the centre. A lower office annexe with an overhanging roof stands behind, to the north-west.

Published: 5 storeys and 42.9 m for the museum, 3 storeys and 19.7 m for the annexe (Construction Plus Asia's project page).
Measured: the columns' feet, which give the plan, and the arches' number and width, from Esri's aerial view; its lean was
taken from the columns. The annexe is OpenStreetMap's (way 1057942825). OpenStreetMap's outline of the museum
(way 835977956) lies about 5 m to the west of it and is not used.
Estimated: the arches, scaled from people and from a view straight on across the Padang: wide ones 34 m, narrow ones 28 m,
columns to 20 m. The wide arches of the two short sides are half hidden in the photographs. The flat wells in the roof and
the covered footbridge are left out.
Seen: the north-east front, twice at an angle and from afar; the south-east side; the underside of the arches; an aerial view.

`along` runs south-east with the front, `out` runs south-west; the front faces north-east.
"""


def draw(h):
    s = h.site(120.4, 1.555477, 110.342366)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, across=0):
        p.append([[ring], base, top, rise, shape, None, across])

    def edge(a):                                # the bowed line of the two long colonnades
        return 36.5 - 9.5 * (a / 40.5) ** 2

    def end(o):                                 # and of the two short ones
        return 38.3 + .083 * abs(o)

    cols = [10.3, 18, 25.5, 33, 40.5]
    ends = [5.5, 12.3, 19.2, 27]
    # The galleries, and the roof's edge over them.
    inner = [(a, -edge(a) + 5) for a in (-34, -25, -12, 12, 25, 34)]
    inner += [(a, -o) for a, o in reversed(inner)]
    p.append(part(s.ring(inner), 0, 24))
    # The glass bays behind the two wide arches of the long sides.
    for q in (-1, 1):
        p.append(part(s.ring([(-8, q * 31), (0, q * 34.5), (8, q * 31)]), 4, 28))
    # Columns.
    for q in (-1, 1):
        for r in (-1, 1):
            for a in cols:
                o = edge(a)
                p.append(part(box(*sorted((r * a - .6, r * a + .6)), *sorted((q * o, q * (o - 1.6)))), 0, 20.5))
            for o in ends[:-1]:
                a = end(o)
                p.append(part(box(*sorted((r * a, r * (a - 1.6))), q * o - .6, q * o + .6), 0, 20.5))
    # Narrow arches, each a pointed ridge that runs back into the roof.
    for q in (-1, 1):
        for r in (-1, 1):
            for a0, a1 in zip(cols, cols[1:]):
                roof(s.ring([(r * a0, q * edge(a0)), (r * a1, q * edge(a1)), (r * a1, q * (edge(a1) - 12)), (r * a0, q * (edge(a0) - 12))]),
                     20, 28, 7.6, 'gabled')
            for o0, o1 in zip(ends, ends[1:]):
                roof(s.ring([(r * end(o0), q * o0), (r * end(o1), q * o1), (r * (end(o1) - 11), q * o1), (r * (end(o0) - 11), q * o0)]),
                     20, 28, 7.6, 'gabled')
    # The wide arches, and the peak their ridges climb to.
    for q in (-1, 1):
        roof(box(-10.3, 10.3, *sorted((q * edge(10.3), q * 9))), 20, 34, 13.6, 'gabled')
        roof(box(*sorted((q * 38.7, q * 8)), -5.5, 5.5), 20, 32, 11.6, 'gabled')
    roof(box(-29, 29, -25, 25), 24, 42.9, 17, 'pyramidal')

    # The annexe: storeys under a wide, shallow roof.
    w = h.site(90, 1.5554949, 110.3423299)
    def quad(k):
        c = (-75.2, 51.7)
        return w.ring([(c[0] + (e - c[0]) * k, -(c[1] + (n - c[1]) * k)) for e, n in ((-41.2, 64.7), (-53.2, 22.5), (-109.5, 38.9), (-97, 80.7))])
    p.append(part(quad(.92), 0, 16))
    roof(quad(1), 16, 19.7, 3.2, 'hipped')

    outline = [s.ring([(a, -edge(a)) for a in (-40.5, -25, -10, 10, 25, 40.5)] + [(38.3, 0)] + [(a, edge(a)) for a in (40.5, 25, 10, -10, -25, -40.5)] + [(-38.3, 0)]),
               quad(.92)]
    # The front: the wide pointed arch between the narrow ones.
    mark = ['.....#.....',
            '....###....',
            '.#.##.##.#.',
            '####...####',
            '#.##...##.#',
            '#.#.....#.#',
            '#.#.....#.#',
            '#.#.....#.#',
            '#.#.....#.#',
            '###########']
    return {'o': outline, 'p': p, 'v': 215, 'g': mark}
