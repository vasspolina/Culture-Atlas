"""Reggia di Monza, the Villa Reale: a long main block with a higher centre and ends, two wings of the same height round a court open to the west, and at
the tip of each wing a lower square pavilion.

Outline: the region's town map, checked against the aerials of 2015 and 2021 (OpenStreetMap makes the villa about 4 m too long).
Measured by the town map, above the court: main block and wings 21.7 m at the top of the parapet, raised centre 25.2 m, pavilions 13.3 m (north) and
13.5 m (south). Two photographs taken square to the court front give 22 m and 24.7 m from the width of the centre. The ridge of the main roof (25 m), the
raised ends (24.5 m) and the terraces of the two outside stairs (about 3.8 m) are read off photographs in the same way.
Read off the aerials: the hips and ridges, the stairs. Estimated: slopes of the roofs on the centre, ends, wings and pavilions, number of steps.
Not drawn: the low service ranges that run on from the pavilions (one holds a school), the pediments of the pavilions, balustrades, urns, chimneys.

`along` runs south with the main block, `out` west across the court.
"""


def draw(h):
    s = h.site(169, 45.59352, 9.27445)
    r, box, part = s.ring, s.box, h.part

    def lean(ring, low, high, falls):
        q = part(r(ring), low, high, high - low, 'skillion')
        q[5] = (falls + 169) % 360               # 0 falls south (along), 90 to the court (out)
        return q
    P, W = 21.7, 24.7
    main = [(-40.5, -32.6), (-4.7, -32.9), (-4.7, -35.3), (15.4, -35.3), (15.4, -33.1), (51.2, -33.4), (51.4, -9.9), (-40.8, -9.6)]
    north = [(-51.6, -12.7), (-40.6, -12.9), (-33.9, -9.6), (-34, 41), (-40.7, 41), (-41, 45.5), (-51.3, 45.4)]
    south = [(44.8, -9.8), (51.4, -13.8), (63.2, -13.7), (63.2, 44.4), (52.9, 44.3), (52.7, 40.3), (45.4, 40.2)]
    np, sp = box(-40.9, -23.2, 40.8, 57.9), box(35, 53.2, 40.5, 57.5)
    p = [part(r(main), 0, P), part(r(north), 0, P), part(r(south), 0, P), part(np, 0, 13.3), part(sp, 0, 13.5)]
    # main roof, then the raised ends and centre
    p += [lean([(-31, -31.8), (41, -32.2), (41, -21.4), (-31, -21.4)], P, 25, 270), lean([(-31, -21.4), (41, -21.4), (41, -10.8), (-31, -10.6)], P, 25, 90)]
    for a, b in ((-40.6, -29.9), (40.6, 51.3)):
        p += [part(box(a, b, -33, -9.7), P, 24.5), part(box(a + .6, b - .6, -32.4, -10.3), 24.5, 26.4, 1.9, 'hipped')]
    p += [part(box(-4.7, 15.4, -35.3, -9.4), P, 25.2), part(box(-4, 14.7, -34.6, -10.1), 25.2, 28.6, 3.4, 'hipped')]
    # wings: hipped, the inner corner cut back for the pavilion
    for m, x, y, end, cut in ((-42.8, -50.9, -34.7, 44.7, 40.3), (54.2, 62.5, 45.9, 43.6, 39.6)):
        t, w = (m, -4.8), (m, end - 8)
        f = 180 if x < m else 0
        p += [lean([(x, -12.9), t, w, (x, end)], P, W, f), lean([(y, -9.6), (y, cut), w, t, (m, -9.6)], P, W, 180 - f),
              lean([(x, -12.9), (y, -12.9), t], P, W, 270), lean([(x, end), (m, end), w], P, W, 90), lean([(m, cut), (y, cut), w], P, W, 90)]
    p += [part(box(-40.2, -23.9, 41.5, 57.2), 13.3, 16.5, 3.2, 'pyramidal'), part(box(35.7, 52.5, 41.2, 56.8), 13.5, 16.7, 3.2, 'pyramidal')]
    # outside stairs: two flights meeting before a terrace, on the court and on the park
    T, n = 3.8, 8
    for o0, o1, a0, a1, b0, b1 in ((-1.6, 1.8, -8, -1.2, 18.8, 11.9), (-45.4, -42.5, -8.5, -.5, 18.1, 10.4)):
        for i in range(n):
            z = T * (i + .5) / n
            p += [part(box(a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n, o0, o1), 0, z),
                  part(box(b0 + (b1 - b0) * (i + 1) / n, b0 + (b1 - b0) * i / n, o0, o1), 0, z)]
    p += [part(box(-1.2, 3.9, -1.6, 1.8), 0, T), part(box(6.9, 11.9, -1.6, 1.8), 0, T),
          part(box(-4, -.9, -9.7, -1.6), 0, T), part(box(10.6, 14, -9.7, -1.6), 0, T), part(box(-.9, 10.6, -9.7, -6.2), 0, T),
          part(box(-.5, 10.4, -45.4, -42.5), 0, T), part(box(-4.7, 13.8, -42.5, -35.3), 0, T)]
    o = [r([main[0], main[1], (-4.7, -42.5), (-8.5, -42.5), (-8.5, -45.4), (18.1, -45.4), (18.1, -42.5), (13.8, -42.5), (13.8, -35.3), main[3], main[4], main[5],
            (51.4, -13.8), (63.2, -13.7), (63.2, 44.4), (53.2, 44.3), (53.2, 57.5), (35, 57.5), (35, 40.5), (45.4, 40.2), (44.8, -9.8), (14, -9.7), (14, -1.6),
            (18.8, -1.6), (18.8, 1.8), (-8, 1.8), (-8, -1.6), (-4, -1.6), (-4, -9.7), (-33.9, -9.6), (-34, 40.8), (-23.2, 40.8), (-23.2, 57.9), (-40.9, 57.9), (-41, 45.5),
            (-51.3, 45.4), (-51.6, -12.7), (-40.6, -12.9)])]
    return {'o': o, 'p': p, 'v': 79,
            'g': ['.....#.....',
                  '#...###...#',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '##.......##',
                  '##...#...##',
                  '##..###..##']}
