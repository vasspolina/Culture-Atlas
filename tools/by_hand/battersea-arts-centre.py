"""Battersea Arts Centre: the former Battersea Town Hall, E. W. Mountford, 1892-3; Grand Hall behind it, burnt in 2015 and
given a new roof by Haworth Tompkins (2018).

A brick and stone front on Lavender Hill between two pavilions with rounded corners, a round columned porch, a balustrade
all along, and a lantern on the ridge; office ranges round a light-well behind; then a low foyer with an eight-sided glass
dome; then the Grand Hall, a steep slate roof over low side corridors, set 4 degrees off the line of the front.

Measured: the outlines (OpenStreetMap ways 28671469 and 182721451); all roof levels (Environment Agency 1 m lidar, flown
after the new hall roof), checked against the architects' published plan, long section and east elevation of 2018. The
levels are above the pavement of Lavender Hill; the ground drops about 5 m to the back of the hall, which the model does
not show, so the hall stands lower here than from the side street. Estimated from the elevation and one photograph:
cornice, balustrade, porch, lanterns. Seen: the front from the south-east; sides and back from the drawings and the air.

`along` runs east with Lavender Hill (bearing 78), `out` south, towards that street.
"""
from math import cos, pi, radians, sin


def draw(h):
    s = h.site(78, 51.4653, -.16074)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, across=0):
        p.append([[ring], base, top, rise, shape, None, across])

    def rim(outer, inner, base, top):
        p.append([[outer, inner], base, top, 0, '', None, 0])

    # --- The front block. Its street line: two pavilions with rounded outer corners, the middle set back.
    def front(d, back=45.5):
        """The front range's outline, grown by d."""
        w, e, r = -27.3 - d, 5.6 + d, 1.8
        q = [(w, back)]
        q += [(w + r - r * cos(radians(t)), 59.5 + d - r + r * sin(radians(t))) for t in range(0, 91, 18)]
        q += [(-19.3 + d, 59.5 + d), (-19.3 + d, 57.7 + d), (-2.4 - d, 57.7 + d), (-2.4 - d, 59.5 + d)]
        q += [(e - r + r * sin(radians(t)), 59.5 + d - r + r * cos(radians(t))) for t in range(0, 91, 18)]
        return s.ring(q + [(e, back)])
    p += [part(front(0), 0, 11), part(front(.25), 5.5, 6), part(front(.45), 10.4, 11)]
    rim(front(.1), front(-.35, 45.9), 11, 12.6)
    roof(box(-26.6, 4.9, 45.5, 56), 11, 16.1, 5.1, 'hipped')
    for m in (-23.2, 1.5):
        roof(box(m - 3.4, m + 3.4, 50.5, 58.4), 11, 15.2, 4.2, 'pyramidal')
        for a in (-2.9, -2, 2, 2.9):
            p.append(part(s.circle(m + a, 59.75, .28, 10), 6, 10.4))
        roof(box(m - 3, m + 3, 59.2, 60), 11, 12.9, 1.9, 'round', 1)
    roof(box(-13.6, -8, 57.3, 58.2), 11, 12.9, 1.9, 'round', 1)
    # The porch and its balcony.
    m = -10.8

    def half(r):
        return s.ring([(m + r * cos(pi * i / 14), 57.7 + r * sin(pi * i / 14)) for i in range(15)])
    p.append(part(half(2.6), 4.7, 5.6))
    rim(half(2.5), half(2.2), 5.6, 6.5)
    for t in (38, 142):
        p.append(part(s.circle(m + 2.2 * cos(radians(t)), 57.7 + 2.2 * sin(radians(t)), .3, 12), 0, 4.7))
    # The lantern on the ridge: slated base, open stage, dome.
    o = 50.7
    p.append(part(box(m - 1.3, m + 1.3, o - 1.3, o + 1.3), 14, 17))
    for a in (-.85, .85):
        for b in (-.85, .85):
            p.append(part(box(m + a - .22, m + a + .22, o + b - .22, o + b + .22), 17, 19))
    p.append(part(box(m - 1.25, m + 1.25, o - 1.25, o + 1.25), 19, 19.3))
    p.append([[s.circle(m, o, 1, 24)], 19.3, 20.4, 1.1, 'dome', None, 0])
    # Side ranges, rear range, and the lower parts round the light-well.
    roof(box(-27.3, -19.3, 12.8, 46.5), 0, 13, 4.1, 'mansard')
    roof(box(-2, 5.6, 12.8, 46.5), 0, 13, 4.1, 'mansard')
    p.append(part(box(-19.3, -2, 13, 22.8), 0, 12.7))
    p.append(part(box(-19.3, -14.8, 22.8, 32), 0, 9.7))
    p.append(part(box(-5.4, -2, 22.8, 32), 0, 9.8))
    p.append(part(box(-19.3, -2, 32, 45.5), 0, 9.7))
    roof(box(-16.6, -4, 35.5, 45.5), 9.7, 11.8, 2.1, 'gabled')

    # --- The foyer and the Grand Hall, turned with the hall.
    g = h.site(82, 51.4653, -.16074)
    b = g.box
    p.append(part(g.ring([(-20.2, 1.5), (7.2, 1.5), (7.2, 13.4), (-20.2, 14.8)]), 0, 3))
    p.append(part(g.ring([(-15.3, 1.5), (7.2, 1.5), (7.2, 13.4), (-15.3, 14.6)]), 3, 4.3))
    p.append([[g.circle(-3, 6.8, 3.9, 8)], 4.3, 8, 3.6, 'dome', None, 0])
    roof(b(-14, -8.6, 3.6, 9), 4.3, 5.8, 1.4, 'pyramidal')
    # Corridors, the cross wing with shaped gables, the hall, and the lower roof over the stage.
    p.append(part(b(-19.8, 6.6, -34.3, 1.5), 0, 2.8))
    roof(b(-20, 7.2, -3, 1.6), 0, 8.8, 2.4, 'gabled')
    roof(b(-16.1, 2.6, -29, 1.6), 0, 15.2, 8.5, 'gabled')
    roof(b(-12.6, -.9, -34.3, -24), 0, 11.2, 5, 'hipped')
    p.append(part(g.circle(-6.8, -12.4, 1.3, 8), 13.5, 17.9))
    p.append([[g.circle(-6.8, -12.4, 1.5, 8)], 17.9, 19.4, 1.4, 'pyramidal', None, 0])

    back = [s.of(g.at(a, c)) for a, c in ((7.2, 13), (7.2, -34.3), (-20.2, -34.3), (-20.2, 13))]
    outline = s.ring([(-27.3, 12.8), (-27.3, 59.5), (-19.3, 59.5), (-19.3, 57.7), (-2.4, 57.7), (-2.4, 59.5), (5.6, 59.5),
                      (5.6, 12.8)] + back)
    # The lantern over the long front, its two pavilions and the porch.
    mark = ['.....#.....',
            '....###....',
            '....#.#....',
            '.#..###..#.',
            '###########',
            '#.#######.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': [outline], 'p': p, 'v': 325, 'g': mark}
