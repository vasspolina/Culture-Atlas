"""Ford Foundation Center for Social Justice, 320 East 43rd Street, New York (Kevin Roche John Dinkeloo, 1968).

The plan is OpenStreetMap's outline, 54 by 52 m, which agrees with the 180 by 174 ft of the building's Wikipedia article.
Published there: 12 storeys, 53 m; office wings north and west of a garden court 30 m square and 49 m high, open in glass
to 42nd Street and to the east; the top two storeys hung from girders and running round all four sides over the court; a
sawtooth glass roof; granite piers turned 45 degrees at the middle of the south side, at the southeast corner and in the
middle of the east side; four narrow piers on 43rd Street with three bays between them.
Estimated: the size of the piers, how far the glass stands back, the depth of the storeys hung over the court, the number
of teeth in the roof. The drop of the ground from 43rd Street to 42nd is not drawn: the page's ground is level.
`along` runs west with 42nd Street from the southeast corner, `out` runs north to 43rd Street.
"""


def draw(h):
    s = h.site(299, 40.749524, -73.971051)
    part = h.part
    W, D, court = 54.0, 52.2, 31.0
    lower, hung, top = 42.0, 43.4, 53.0
    p = []
    # Ten storeys of offices, west and north of the court; on 43rd Street the bays stand back between four piers.
    wings = s.ring([(court, 1.2), (W, 1.2), (W, D - 1.6), (1.2, D - 1.6), (1.2, court), (court, court)])
    for i in range(10):         # one part to a storey, so the offices read as floors beside the court's one tall pane
        p.append(part(wings, round(i * lower / 10, 1), round((i + 1) * lower / 10, 1)))
    for a in (0, 17.2, 34.4, 51.6):
        p.append(part(s.box(a, a + 2.4, D - 1.6, D), 0, hung))
    # The court's glass, set back from the line of the storeys above it.
    p.append(part(s.box(2.2, court, 2.2, court), 0, lower))
    # The piers at 45 degrees: the middle of 42nd Street, the corner, the middle of the east side.
    def pier(a, o, long=5.2, wide=2.4):
        c = 0.70711
        at = lambda x, y: (a + (x - y) * c, o + (x + y) * c)
        return s.ring([at(-long / 2, -wide / 2), at(long / 2, -wide / 2), at(long / 2, wide / 2), at(-long / 2, wide / 2)])
    for a, o in ((court, 2.4), (2.4, 2.4), (2.4, court)):
        p.append(part(pier(a, o), 0, hung))
    # The girders, a shadowed step in, and the two hung storeys round all four sides, one a little proud of the other.
    hole = lambda d: s.box(9.0 - d, court - 2 + d, 9.0 - d, court - 2 + d)
    p.append([[s.box(1.2, W - 0.6, 1.2, D - 1.2), hole(0)], lower, hung, 0, '', None, 0])
    p.append([[s.box(0.5, W, 0.5, D - 0.5), hole(0)], hung, 48.2, 0, '', None, 0])
    p.append([[s.box(0, W, 0, D), hole(0)], 48.2, top, 0, '', None, 0])
    # The glass roof over the court: sawteeth.
    n, a0, a1 = 6, 9.0, court - 2
    step = (a1 - a0) / n
    for i in range(n):
        p.append(part(s.box(a0 + i * step, a0 + (i + 1) * step, a0, a1), lower, 50.6, 2.4, 'gabled'))
    mark = ['###########',
            '#.........#',
            '###########',
            '#####.#.#.#',
            '#####.#.#.#',
            '#####.#.#.#',
            '#####.#.#.#',
            '#####.#.#.#',
            '#####.#.#.#']
    # From the southeast, over 42nd Street, where the court shows its two glass sides.
    return {'o': [s.box(0, W, 0, D)], 'p': p, 'v': 330, 'g': mark}
