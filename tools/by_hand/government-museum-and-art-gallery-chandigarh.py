"""Government Museum and Art Gallery, Sector 10, Chandigarh.

A square brick box lifted on round columns, with a balcony off the middle of its front, eight long roof lanterns that
run parallel to the front and a deep concrete gutter down each side. Sources: photographs from the plaza on Flickr (the
front square on, both front corners, the entrance side), Esri World Imagery from above and OpenStreetMap's outline.

Measured from the aerial view: the box (about 55 by 54 m), the eight lanterns and their 7 m spacing, the lecture hall at the
north-west. Heights are read off the square-on photograph against the width of the front: columns to 3.3 m, brick
from 4 to 9.8 m, lanterns to 12.4 m. Estimated: the ground floor's set-back walls, the lecture hall's height (8.5 m).
The aerial view and OpenStreetMap differ here by some 4 m; the drawing follows OpenStreetMap, as the street map does. The
museum of architecture across the plaza is a separate building and is left out.
`along` runs from the plaza front (at -27.7) toward the north-east; `out` runs south-east.
"""


def draw(h):
    w = h.site(58, 30.74905, 76.78752)
    lon, lat = w.at(-10.4, 6.2)
    s = h.site(55, lat, lon)
    part = h.part
    a0, a1, o0, o1 = -27.7, 27.7, -27.0, 27.0
    p = []
    # The ground floor, set back under the box on the two sides that show, and the round columns.
    p.append(part(s.box(a0 + 8, a1, o0 + 7, o1 - 7), 0, 3.3))
    for i in range(8):
        p.append(part(s.circle(a0 + 1.3, o0 + 3.0 + i * 6.95, 0.45, 10), 0, 3.3))
    for i in range(1, 7):
        for o in (o0 + 1.5, o1 - 1.5):
            p.append(part(s.circle(a0 + 1.3 + i * 7, o, 0.45, 10), 0, 3.3))
    # The box: the floor slab, the brick walls a little behind it, the concrete band and the roof deck.
    p.append(part(s.box(a0, a1, o0, o1), 3.3, 4.0))
    p.append(part(s.box(a0 + 0.2, a1 - 0.2, o0 + 0.2, o1 - 0.2), 4.0, 9.8))
    p.append(part(s.box(a0, a1, o0, o1), 9.8, 10.7))
    # The balcony on the front, right of the middle.
    p.append(part(s.box(a0 - 1.9, a0, 5.0, 13.6), 3.4, 5.6))
    # Eight lanterns, the first along the front edge, each under a thin roof that reaches forward.
    for i in range(8):
        a = a0 + 0.4 + 7 * i
        p.append(part(s.box(a, a + 3.6, o0 + 0.6, o1 - 0.6), 10.7, 12.1))
        p.append(part(s.box(a - 0.6, a + 3.9, o0 + 0.2, o1 - 0.2), 12.1, 12.4))
    # The gutters down the two sides.
    p.append(part(s.box(a0 + 0.5, a1 - 0.5, o0 - 2.6, o0), 9.2, 10.5))
    p.append(part(s.box(a0 + 0.5, a1 - 0.5, o1, o1 + 2.2), 9.2, 10.5))
    # The lecture hall beside the entrance, wider toward its far end.
    hall = [w.at(a, o - 4) for a, o in [(-24.5, -20.5), (-9, -21.5), (-4.5, -38), (-15, -45)]]
    hall.append(hall[0])
    p.append(part(hall, 0, 8.5))
    mark = ['###########',
            '#.#.#.#.#.#',
            '###########',
            '######.####',
            '######.####',
            '#####...###',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.']
    return {'o': [s.box(a0, a1, o0, o1), hall], 'p': p, 'v': 55, 'g': mark}
