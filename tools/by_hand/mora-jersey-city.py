"""MORA, Museum of International Art (until lately the Museum of Russian Art), 80 Grand Street, Jersey City.

A free-standing brownstone corner house of three storeys over a high basement, in Paulus Hook. Sources: OpenStreetMap's
outline, Esri's aerial view (a square white hipped roof with a small raised light in the middle, a low wing behind) and
a photograph from the corner (Wikimedia Commons, "Museum of Russian Art (MoRA).jpg").
Measured: the plan, 13 by 15 m. No published height was found: the 13 m to the cornice is counted from the storeys in the
photograph, and the hipped roof, the roof light and the low wing (4 m) are estimated too. The entrance is drawn in the
middle of the front, as the photograph suggests. OpenStreetMap's outline also takes in the narrow row house to the east;
the aerial view shows a gap between the two, so that house is left out.
`along` runs along Grand Street from west to east; `out` runs from the house to the street, southwards.
"""


def draw(h):
    s = h.site(98.7, 40.715266, -74.037002)
    part = h.part
    a0, a1, o0, o1 = -16.4, -3.4, -23.3, -8.4
    m, c = (a0 + a1) / 2, (o0 + o1) / 2
    p = []
    p.append(part(s.box(a0 - 0.15, a1 + 0.15, o0, o1 + 0.15), 0, 2.4))                        # the basement and its band
    p.append(part(s.box(a0, a1, o0, o1), 2.4, 12.2))                                          # three storeys
    p.append(part(s.box(a0 - 0.6, a1 + 0.6, o0 - 0.2, o1 + 0.6), 12.2, 13.0))                 # the cornice
    p.append(part(s.box(a0 + 0.2, a1 - 0.2, o0 + 0.2, o1 - 0.2), 13.0, 14.4, 1.4, 'hipped'))  # the low roof
    p.append(part(s.box(m - 1.3, m + 1.3, c - 1.6, c + 1.6), 13.6, 14.9))                     # the light on top
    p.append(part(s.box(a0 + 1.8, a0 + 9.2, o0 - 3.6, o0), 0, 4.0))                           # the low wing behind
    p.append(part(s.box(m - 1.3, m + 1.3, o1, o1 + 0.5), 2.4, 6.2))                           # the door's frame
    for i in range(6):                                                                        # the stoop
        p.append(part(s.box(m - 1.2, m + 1.2, o1, o1 + 3.0 - 0.4 * i), 0.4 * i, 0.4 * (i + 1)))
    mark = ['###########',
            '.#########.',
            '.#.##.##.#.',
            '.#########.',
            '.#.##.##.#.',
            '.#.##.##.#.',
            '.#########.',
            '.#.##.##.#.',
            '.#.##.##.#.',
            '.####.####.',
            '.###...###.']
    o = s.ring([(a0, o1), (a0, o0), (a0 + 1.8, o0), (a0 + 1.8, o0 - 3.6), (a0 + 9.2, o0 - 3.6), (a0 + 9.2, o0), (a1, o0), (a1, o1)])
    return {'o': [o], 'p': p, 'v': 40, 'g': mark}
