"""Cayman Islands National Museum, the Old Courts Building, George Town.

Measured: the plan, from OpenStreetMap's outline, which joins the old courthouse (13.2 x 8.7 m with its verandah), the
smaller house to its south and the buildings behind; Esri World Imagery shows how that outline divides into roofs.
From photographs (Flickr, front and both ends): two storeys, a gabled roof with its ridge along the front running on
over a two-storey verandah on posts, a small pediment in the middle, the double stair to the upper floor, and the lower
gabled house beside it. Estimated: heights, from the doors and people; the rear buildings' heights, seen only from above.
`along` runs south along the front from the north corner, `out` runs west toward the harbour; the front is at out = 0.
"""


def draw(h):
    k = h.site(0).k
    s = h.site(197.6, h.pin[0] + 13.0 / 111320, h.pin[1] - 10.4 / k)
    part = h.part
    p = []
    # The old courthouse and its verandah.
    p.append(part(s.box(0, 13.2, -8.7, -2.2), 0, 9.0, 3.1, 'gabled'))
    p.append(part(s.box(0, 13.2, -2.2, 0), 2.9, 3.2))
    p.append(part(s.box(0, 13.2, -0.12, 0), 3.2, 4.1))
    p.append(part(s.box(-0.3, 13.5, -2.2, 0.4), 5.5, 5.8))
    p.append(part(s.box(-0.3, 13.5, -2.4, -0.9), 5.8, 6.2))
    p.append(part(s.box(5.2, 8.0, -2.6, 0.4), 5.8, 7.0, 1.0, 'gabled'))
    for a in (0.2, 2.8, 5.2, 8.0, 10.4, 13.0):
        p.append(part(s.box(a - .2, a + .2, -0.4, 0), 0, 2.9))
        p.append(part(s.box(a - .1, a + .1, -0.25, 0), 3.2, 5.5))
    # The stair: a flight down from the verandah to a landing, and a flight to each side.
    for i in range(4):
        p.append(part(s.box(5.8, 7.4, i * .7, (i + 1) * .7), 0, 2.8 - i * .4))
    p.append(part(s.box(5.6, 7.6, 2.8, 4.2), 0, 1.3))
    for i in range(3):
        p.append(part(s.box(7.6 + i * .7, 8.3 + i * .7, 2.8, 4.0), 0, 1.0 - i * .3))
        p.append(part(s.box(4.9 - i * .7, 5.6 - i * .7, 2.8, 4.0), 0, 1.0 - i * .3))
    # The house to the south, set back, with its own upper gallery.
    p.append(part(s.box(13.9, 21.6, -12.7, -5.2), 0, 7.4, 2.1, 'gabled'))
    p.append(part(s.box(13.9, 21.6, -5.2, -4.0), 2.8, 3.1))
    p.append(part(s.box(13.7, 21.8, -5.3, -3.8), 5.1, 5.4))
    for a in (14.1, 17.7, 21.4):
        p.append(part(s.box(a - .12, a + .12, -4.25, -4.0), 0, 5.1))
    # Behind: a flat link, and two low gabled ranges.
    p.append(part(s.box(2.4, 13.2, -12.8, -8.7), 0, 3.6))
    p.append(part(s.box(7.4, 14.2, -18.5, -12.8), 0, 5.2, 1.5, 'gabled'))
    p.append(part(s.box(15.2, 24.4, -18.5, -12.8), 0, 5.2, 1.6, 'gabled'))
    o = s.ring([(0, 0), (0, -8.7), (2.4, -8.7), (2.4, -11.5), (7.4, -11.5), (7.4, -18.5), (24.4, -18.5), (24.4, -12.8),
                (21.6, -12.7), (21.6, -4.0), (13.2, -4.0), (13.2, 0)])
    mark = ['..#######..',
            '.#########.',
            '#####.#####',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#..#..#.#',
            '#.#.###.#.#',
            '#.######..#']
    return {'o': [o], 'p': p, 'v': 125, 'g': mark}
