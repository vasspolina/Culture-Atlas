"""Negev Museum of Art, the Governor's House, 60 Ha'atzmaut Street, Beersheba (built 1906; reopened as the art museum in 2004).

A two-storey stone house under a hipped tile roof with deep eaves; a narrower wing under its own hipped roof stands out
from the northeast side; an open arched porch at the west end of the front that faces the mosque; a glass lift tower and
a low plant room behind. From the museum's own 1948 view from the minaret (the whole front, the roofs and the porch), two
Flickr photographs (the north corner; the back with the tower) and satellite imagery of two dates (Esri, Esri Wayback).
Measured: the footprint, about 19 by 13 m (OpenStreetMap and the satellite views, which also give the ridge and the
wing). Estimated: the heights (eaves 9.2 m, ridge 12.5 m, scaled from the 1948 front), the porch's depth, the southwest
side, not seen, and the size and exact place of the tower. The record's pin stands on the Great Mosque beside it, so
the frame has its own origin. `along` runs northeast; `out` runs southeast, from the mosque's lawn to the street.
"""


def draw(h):
    s = h.site(39, 31.24158611, 34.78838611)
    part, box = h.part, s.box
    a0, a1, o0, o1 = -1.3, 14.3, 58.2, 70.6
    w1, wa, wb = 17.4, 61.6, 67.8             # the wing's end and its two sides
    p = []
    # ground floor, cut away for the porch at the west end of the front
    q0, q1, q = a0 + 1.2, a0 + 4.7, o0 + 3.6
    p.append(part(s.ring([(q1, o0), (a1, o0), (a1, o1), (a0, o1), (a0, q), (q1, q)]), 0, 4.8))
    p.append(part(box(a0, q0, o0, q), 0, 4.8))
    p.append(part(box(q0, q1, o0, q), 4.0, 4.8))
    for x, y in ((q0, q0 + .6), (q1 - .6, q1)):        # the arch's shoulders
        p.append(part(box(x, y, o0, o0 + .6), 3.2, 4.0))
    p.append(part(box(a0 - .2, q1 + .4, o0 - 1.2, q), 0, .3))
    # the string course, the upper floor and the roof on its eaves
    p.append(part(box(a0 - .12, a1 + .12, o0 - .12, o1 + .12), 4.8, 5.1))
    p.append(part(box(a0, a1, o0, o1), 5.1, 9.2))
    p.append(part(box(a0 - .8, a1 + .8, o0 - .8, o1 + .8), 9.2, 12.5, 3.1, 'hipped'))
    # the wing
    p.append(part(box(a1, w1, wa, wb), 0, 4.8))
    p.append(part(box(a1, w1 + .12, wa - .12, wb + .12), 4.8, 5.1))
    p.append(part(box(a1, w1, wa, wb), 5.1, 9.2))
    p.append(part(box(a1 - 5.5, w1 + .8, wa - .8, wb + .8), 9.2, 11.2, 1.8, 'hipped'))
    # behind: the glass tower, set cornerwise, with its louvred head, and the low plant room
    ta, to = 3.9, 74.0
    def turned(r):
        return s.ring([(ta - r, to), (ta, to - r), (ta + r, to), (ta, to + r)])
    p.append(part(turned(3.0), 0, 9.4))
    p.append(part(turned(3.1), 9.4, 10.5))
    p.append(part(box(8.6, 12.6, o1, o1 + 3.4), 0, 2.9))
    p.append(part(box(8.8, 12.4, o1 + .2, o1 + 3.2), 2.9, 4.2))
    o = [s.ring([(a0, o0), (a1, o0), (a1, wa), (w1, wa), (w1, wb), (a1, wb), (a1, o1), (12.6, o1), (12.6, o1 + 3.4),
                 (8.6, o1 + 3.4), (8.6, o1), (ta + 3, to), (ta, to + 3), (ta - 3, to), (ta - .2, o1), (a0, o1)])]
    mark = ['...#####...',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.###...#.',
            '.#.###...#.',
            '.#####...#.']
    return {'o': o, 'p': p, 'v': 145, 'g': mark}
