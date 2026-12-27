"""State Art Museum of Adjara, 8 Zurab Gorgiladze Street, Batumi (1949; Kakha Javakhishvili, as travel pages on the museum give it).

A white stone hall on a dark plinth: a middle front of five bays between six pilasters stands a little forward and
higher than the flanks, with a wide stair before it; pilasters down both long sides; a low red hipped roof with a long
skylight over the stair hall. From photographs of the street front, the front seen from both corners and the southwest
side (advantour.com, eurasia.travel, georgiantravelguide.com, Flickr), and satellite imagery (Esri).
Measured: the footprint (OpenStreetMap, 21 by 28 m). Estimated: every height (flanks 12.6 m and middle 13.8 m, scaled
from the bays in the photographs), the rise of the roof, which cannot be seen from the street, and the rear wall, not seen.
`along` runs beside the street, to the east-northeast; `out` runs to the street; the front is at out = 10.
"""


def draw(h):
    s = h.site(60, 41.6486, 41.6339)
    part, box = h.part, s.box
    a0, a1, o0, o1 = -12.0, 9.2, -18.2, 9.4
    m = (a0 + a1) / 2
    c0, c1 = m - 8.2, m + 8.2                 # the middle front
    p = [part(box(a0 - .4, a1 + .4, o0 - .4, o1 + .4), 0, 1.3),
         part(box(c0 - .4, c1 + .4, o1, o1 + 1.2), 0, 1.3),
         part(box(a0, a1, o0, o1), 1.3, 11.9),
         part(box(a0 - .7, a1 + .7, o0 - .7, o1 + .7), 11.9, 12.6)]
    # the middle front: its wall, six pilasters, cornice and the raised attic behind it
    p.append(part(box(c0, c1, o1, o1 + .8), 1.3, 12.6))
    for x in (c0 + .3, c0 + 3.2, c0 + 6.0, c1 - 6.0, c1 - 3.2, c1 - .3):
        p.append(part(box(x - .3, x + .3, o1 + .8, o1 + 1.2), 1.3, 11.4))
    p.append(part(box(c0, c1, o1 - 4, o1 + 1.0), 12.6, 13.3))
    p.append(part(box(c0 - .6, c1 + .6, o1 - 4, o1 + 1.7), 13.3, 13.8))
    # eight pilasters down each long side
    for i in range(8):
        o = o0 + 3.7 + i * (o1 - o0 - 7.4) / 7
        p.append(part(box(a0 - .3, a0, o - .3, o + .3), 1.3, 11.4))
        p.append(part(box(a1, a1 + .3, o - .3, o + .3), 1.3, 11.4))
    # the stair, in four wide steps
    for i in range(4):
        w = 6.6 + i * .5
        p.append(part(box(m - w, m + w, o1 + 1.2, o1 + 2.4 + i * .8), 0, 1.2 - i * .3))
    # the red roof and its skylight
    p.append(part(box(a0 + .2, a1 - .2, o0 + .2, o1 - 4), 12.6, 15.0, 2.4, 'hipped'))
    p.append(part(box(m - .9, m + .9, -14.0, -6.0), 14.2, 15.4, .5, 'gabled'))
    o = [s.ring([(a0 - .4, o0 - .4), (a1 + .4, o0 - .4), (a1 + .4, o1 + .4), (m + 8, o1 + .4), (m + 8, o1 + 4.8),
                 (m - 8, o1 + 4.8), (m - 8, o1 + .4), (a0 - .4, o1 + .4)])]
    mark = ['.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '..#######..']
    return {'o': o, 'p': p, 'v': 315, 'g': mark}
