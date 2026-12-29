"""Museo de Arte Prehispánico de México Rufino Tamayo, Avenida Morelos 503, Oaxaca: a colonial house of one tall storey
round a large patio, its stone front rising in a curved gable over the door.

From photographs of the street front (Flickr, two) and Esri World Imagery from above. The front (22.6 m), the depth, the patio
(10.6 by 16 m) and the raised room behind the gable are measured on the aerial view, moved 2 m south to lie on
OpenStreetMap's streets, which does not map the house. No height is published: the front (6.7 m) and the gable (7.9 m) are
scaled from the door in the photographs; the roofs behind are estimated.
`along` runs with the front, from its west corner to the east; `out` is towards the street, so depth is negative.
"""


def draw(h):
    s = h.site(100, 17.063426, -96.726991)      # the front's west corner
    part = h.part

    def box(a0, a1, d0, d1):
        return s.box(a0, a1, -d1, -d0)

    W, D, ROOF = 22.6, 31.7, 5.8
    p = [part(box(0, W, 0, 9), 0, ROOF),                    # the front range
         part(box(13.5, 21.9, 9, 34), 0, ROOF),             # the east range
         part(box(1, 13.5, 27, D), 0, ROOF),                # the back range
         part(box(0.4, 1.9, 9, 27), 0, ROOF),               # the wall on the west side
         # the lower eaves round the patio
         part(box(1.9, 13.5, 9, 10), 0, 5.2), part(box(12.5, 13.5, 10, 26), 0, 5.2), part(box(1.9, 13.5, 26, 27), 0, 5.2)]
    # The parapets, and the front wall with its cornice.
    p += [part(box(0, 0.4, 0.8, 9), ROOF, 6.2), part(box(W - 0.4, W, 0.8, 9), ROOF, 6.2), part(box(21.5, 21.9, 9, 34), ROOF, 6.2),
          part(box(1, 13.5, D - 0.4, D), ROOF, 6.4),
          part(box(0, W, 0, 0.8), 0, 6.5), part(box(-0.1, W + 0.1, -0.25, 0.8), 6.5, 6.75)]
    # The raised room, and the curved gable over the door, cut in steps.
    p.append(part(box(4.6, 10.4, 0.8, 6.4), ROOF, 7.3))
    c = 7.5
    for half, lo, hi in ((3.3, 6.75, 7.0), (2.75, 7.0, 7.3), (2.4, 7.3, 7.6), (1.7, 7.6, 7.85), (0.9, 7.85, 8.0)):
        p.append(part(box(c - half, c + half, -0.25, 0.8), lo, hi))
    # The door's columns with the balcony on them, and the steps.
    p += [part(box(c - 1.75, c - 1.2, -0.45, 0), 0, 3.6), part(box(c + 1.2, c + 1.75, -0.45, 0), 0, 3.6),
          part(box(c - 2.1, c + 2.1, -0.8, 0), 3.6, 3.85), part(box(c - 1.2, c + 1.2, -0.5, 0), 0, 0.35)]
    # The caged windows, one west of the door and two east of it, with their sills and hoods.
    for a in (2.8, 12.4, 17.2):
        p += [part(box(a - 1.0, a + 1.0, -0.35, 0), 1.9, 4.6), part(box(a - 1.3, a + 1.3, -0.45, 0), 4.6, 4.8)]
    o = [s.ring([(0, 0), (W, 0), (W, -9), (21.9, -9), (21.9, -34), (13.5, -34), (13.5, -D), (1, -D), (0.4, -9), (0, -9)])]
    # Its mark: the curved gable, the balcony window over the door, a barred window on each side.
    mark = ['....###....',
            '...#####...',
            '...##.##...',
            '#####.#####',
            '###########',
            '#..#####..#',
            '#..##.##..#',
            '#..##.##..#',
            '#####.#####']
    # The street front faces south: the camera looks north, a little east.
    return {'o': o, 'p': p, 'v': 25, 'g': mark}
