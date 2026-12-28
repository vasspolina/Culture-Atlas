"""Earth and Man National Museum, bul. Cherni vrah 4, Sofia: a hall of the former Sofia arsenal, built in 1896 to 1898 and
open as a museum since 1987. A long low-pitched roof with a glazed ridge running along it and five small glazed roofs down
each side; the north-east front has a raised middle bay stepping up to a clock and a small pediment, and the south-west
end a later block with tall glazed slots.

Measured: the plan, from OpenStreetMap (way 157691260), which matches Esri's aerials of three dates. No survey heights
are open for Sofia; these were solved from four photographs together (the front from two sides and straight on, the rear
from a high window), against that plan: eaves 7.9 m, shoulders of the middle bay 9.7 m, base of the pediment 12.5 m, its
top 13.5 m, glazed ridge 13.4 m, corners of the rear block 10.3 m, to 0.3 to 0.5 m, above the door on the front. The
ground at the rear is about half a metre lower. The big outdoor steps before the front are left out.
Estimated: the small glazed roofs' heights (scaled from the rear photograph) and the peak of the rear block.
Dates and use: the English Wikipedia article as quoted in a search result.

`along` runs south-east down the entrance front (bearing 125), `out` runs south-west, from the front to the rear.
"""


def draw(h):
    s = h.site(125, 42.67972222, 23.32055556)
    b, part = s.box, h.part
    c = -5.9            # the middle of the hall

    def across(q):      # the ridge runs over the short side
        q[6] = 1
        return q

    p = [
        # The hall and its roof.
        part(b(-22, 10.3, -47.8, 45.3), 0, 7.6),
        part(b(-22.8, 11.1, -48.4, 45.6), 7.6, 10.4, 2.6, 'gabled'),
        # The front: the middle bay, the scrolled shoulders, the clock and the pediment.
        part(b(-14.1, 2.3, -48.7, -47.6), 0, 10.4, .8, 'gabled'),
        part(b(c - 3.7, c + 3.7, -48.7, -47.6), 9.5, 10.9),
        part(b(c - 2.9, c + 2.9, -48.7, -47.6), 10.9, 11.5),
        part(b(c - 1.9, c + 1.9, -48.7, -47.6), 11.5, 12.4),
        part(b(c - 2.4, c + 2.4, -48.9, -47.4), 12.4, 13.5, 1, 'gabled'),
        # The glazed ridge, and the short one over the rear part beyond the fire wall.
        part(b(c - 3, c + 3, -41.8, 22.3), 9.5, 13.4, 3.3, 'gabled'),
        part(b(c - 1.7, c + 1.7, 31.5, 41.5), 9.8, 12.4, 1.8, 'gabled'),
        part(b(-22.4, 10.7, 28.7, 29.3), 7.9, 10.9, 2.5, 'gabled'),
        # The rear block.
        across(part(b(-13.7, 1.8, 44.6, 48.2), 0, 11.6, 1.3, 'gabled')),
    ]
    for i in range(5):
        o = -31.5 + 12.75 * i
        p.append(part(b(3.6, 9.4, o - 1.6, o + 1.6), 7.8, 10.5, 1.8, 'hipped'))
        p.append(part(b(-21.2, -15.4, o - 1.6, o + 1.6), 7.8, 10.5, 1.8, 'hipped'))
    for q in p[2:3] + p[6:7] + p[9:10]:     # gables facing the front: the ridge runs along `out`
        q[6] = 1
    return {
        'o': [s.ring([(-22, -47.8), (-14.1, -48.7), (2.3, -48.7), (10.3, -47.8), (10.3, 45.3), (1.8, 45.3), (1.8, 48.2), (-13.7, 48.2), (-13.7, 45.3), (-22, 45.3)])],
        'p': p,
        'v': 200,
        'g': ['.....#.....',
              '....###....',
              '....#.#....',
              '...#####...',
              '.#########.',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '#####.#####'],
    }
