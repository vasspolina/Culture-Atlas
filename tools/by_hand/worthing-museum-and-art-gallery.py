"""Worthing Museum and Art Gallery: Crouch, Butler and Savage, opened 14 December 1908 as the town's library (south half)
and museum (north half); Historic England list entry 1429753.

A two-storey brick range along Chapel Road under one hipped roof, with two stone entrance bays that end in pediments, a
round columned porch at the museum's door and an open lantern on the ridge; two more ranges run back from its ends, with
low top-lit rooms between them.

Measured: the outline (OpenStreetMap way 90975001) and all roof levels (Environment Agency 1 m lidar, moved 2.6 m east and
1.3 m south to fit the outline). Estimated from photographs: the pediments, the porch, the lantern's stages. The library's
door had a porch like the museum's in an old photograph; it is gone in the recent one and is not drawn. The back is known
from above only. Seen: the front from the north-east and south-east, the south end.

`along` runs towards Chapel Road (bearing 76), `out` south.
"""
from math import cos, pi, sin


def draw(h):
    s = h.site(76, 50.81422, -.37171)
    part, box = h.part, s.box
    p = []

    def roof(a0, a1, o0, o1, base, top, rise, shape, across=0):
        p.append([[box(a0, a1, o0, o1)], base, top, rise, shape, None, across])

    # The front range, and the ranges behind its two ends.
    roof(9.6, 18, -15.5, 21.2, 0, 11.4, 2.7, 'hipped')
    roof(-19, -7, -14, -4.4, 0, 11, 2.1, 'hipped')
    roof(-8.5, 11, -14, -4.4, 0, 11.1, 2.1, 'mansard')
    roof(-6.4, 11, 12.9, 20, 0, 11.2, 2.1, 'hipped')
    # Low rooms between them: flat, one with a long ridged skylight, one a storey higher.
    p.append(part(box(-18.3, -6.4, -4.4, 2.2), 0, 4.9))
    p.append(part(box(-6.4, 9.6, -4.4, 12.9), 0, 5))
    roof(-3.6, 8, 2.4, 7.4, 5, 7.6, 2, 'gabled')
    p.append(part(box(2, 9.6, 8.2, 12.9), 5, 8.3))
    # The two stone entrance bays: pediment in front, a short attic block behind it.
    for m in (-4.8, 10):
        p.append(part(box(14.5, 18.5, m - 2.4, m + 2.4), 0, 8.7))
        roof(15.5, 18.9, m - 2.8, m + 2.8, 8.7, 10.3, 1.6, 'gabled', 1)
        roof(12.6, 16.6, m - 2.2, m + 2.2, 8.7, 11.7, .5, 'gabled', 1)
    # The museum's round porch: steps, four columns, entablature, balcony parapet.
    m = -4.8

    def half(r, a=18.5):
        return [(a, m - r)] + [(a + r * sin(pi * i / 16), m - r * cos(pi * i / 16)) for i in range(1, 16)] + [(a, m + r)]
    p.append(part(s.ring(half(2.3)), 0, .3))
    p.append(part(s.ring(half(2.2)), 3.7, 4.6))
    p.append([[s.ring(half(2.1)), s.ring(half(1.85, 18.6))], 4.6, 5.6, 0, '', None, 0])
    for t in (.14, .36, .64, .86):
        p.append(part(s.circle(18.5 + 1.85 * sin(pi * t), m - 1.85 * cos(pi * t), .22, 12), .3, 3.7))
    # The lantern on the ridge.
    a, o = 14.2, 2.4
    p.append(part(box(a - 1.1, a + 1.1, o - 1.1, o + 1.1), 9.5, 12.2))
    for i in range(8):
        t = pi * (i + .5) / 4
        p.append(part(s.circle(a + .88 * cos(t), o + .88 * sin(t), .11, 6), 12.2, 13.7))
    p.append(part(s.circle(a, o, 1.25, 16), 13.7, 13.95))
    p.append([[s.circle(a, o, 1.05, 24)], 13.95, 14.9, .95, 'dome', None, 0])

    outline = s.ring([(-19, -14), (9.6, -14), (9.6, -15.5), (18, -15.5), (18, 21.2), (9.6, 21.2), (9.6, 20), (-6.4, 20),
                      (-6.4, 2.2), (-18.3, 2.2), (-18.3, -4.4), (-19, -4.4)])
    # Lantern, pedimented bay and round porch.
    mark = ['.#.........',
            '###....#...',
            '#.#...###..',
            '###..#####.',
            '###########',
            '#.#.##.##.#',
            '#.#.##.##.#',
            '###########',
            '#.#.#####.#',
            '#.#.#.#.#.#',
            '#####.#.###']
    return {'o': [outline], 'p': p, 'v': 235, 'g': mark}
