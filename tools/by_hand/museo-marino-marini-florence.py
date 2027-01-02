"""Museo Marino Marini, Florence: the former church of San Pancrazio, the whole of which the museum fills, with the
Rucellai Chapel in the low range on its street side.

`along` runs up Via della Spada's side of the church (bearing 22 degrees), `out` runs east from the piazza front to the
far end. Ground = the piazza at the foot of the front steps.

Measured: the corners and heights are the Region of Tuscany's surveyed building volumes (read through EUBUCCO, height source
gov-italy-toscana): church 20.3 m, side range 12.7 m and 10.6 m. The one figure for the church falls half way up its
roof: a front photograph, solved from the surveyed 15.2 m width, gives 18.1 m at the eaves, 21.9 m at the ridge and
12.6 m for the side range (survey 12.7), so the eaves are drawn at 18.4 and the ridge at 22.2.
The entrance opening, its two columns and the steps are read from the same photograph.
Estimated: the roof of the side range is in shade in the aerial picture and is drawn flat; the last bay's wider roof is taken to run on
at the same slope, as the aerial picture shows. The cloister and convent to the south are not the museum and are left out.
"""


def draw(h):
    s = h.site(22, 43.77185, 11.24995)
    part = h.part
    e, r, x = 18.4, 22.2, -3.3                        # eaves, ridge, where the ridge runs
    n, so = 4.3, -10.9                                # the nave's two side walls
    f, b, t, z = -13.3, -11.6, 18.3, 28.3             # front, back of the entrance recess, last bay, far end
    fall = (r - e) / (n - x)
    lo_n, lo_s = r - fall * (7.9 - x), r - fall * (x + 15.4)
    a0, a1 = -7.4, 0.8                                # the entrance opening
    p = [
        part(s.ring([(so, b), (n, b), (n, t), (so, t)]), 0, e),
        part(s.ring([(so, f), (a0, f), (a0, b), (so, b)]), 0, e),
        part(s.ring([(a1, f), (n, f), (n, b), (a1, b)]), 0, e),
        part(s.ring([(a0, f), (a1, f), (a1, b), (a0, b)]), 7.5, e),
        part(s.ring([(a0, f), (a1, f), (a1, b), (a0, b)]), 0, 1.2),
        part(s.ring([(so, f), (n, f), (n, t), (so, t)]), e, r, r - e, 'gabled'),
        # the last bay, wider on both sides under the same roof
        part(s.ring([(x, t), (7.9, t), (7.6, z), (x, z)]), 0, round(lo_n, 1)),
        part(s.ring([(-15.4, t), (x, t), (x, z), (-15.4, z)]), 0, round(lo_s, 1)),
        s.slope([(7.9, t), (7.6, z)], [(x, t), (x, z)], round(lo_n, 1), r),
        s.slope([(-15.4, z), (-15.4, t)], [(x, z), (x, t)], round(lo_s, 1), r),
        # the range on Via della Spada, with the Rucellai Chapel
        part(s.ring([(n, f), (11.5, -12.8), (10.7, .4), (n, .4)]), 0, 12.7),
        part(s.ring([(n, .4), (10.7, .4), (8.4, t), (n, t)]), 0, 10.6),
    ]
    for a in (-4.6, -2.0):                            # the two columns in the entrance
        p.append(part(s.circle(a, f + .6, .4, 12), 1.2, 7.5))
    for i in range(3):                                # the steps
        p.append(part(s.box(a0 - .6, a1 + .6, f - 2.1 + .7 * i, f), .4 * i, .4 * (i + 1)))
    o = [s.ring([(so, f), (11.5, -12.8), (10.7, .4), (8.4, t), (7.6, z), (-15.4, z), (-15.4, t), (so, t)])]
    return {'o': o, 'p': p, 'v': 112, 'g': [
        '.......#...',
        '......###..',
        '.....#####.',
        '....#######',
        '###########',
        '######...##',
        '#####.....#',
        '#####.#.#.#',
        '#####.#.#.#',
        '#####.#.#.#',
        '###########']}
