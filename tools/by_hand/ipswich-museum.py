"""Ipswich Museum, High Street, Ipswich: the red-brick museum of 1880-81 with its gabled wings and arched porch, the ranges
behind it to St George's Street, the lower wing on the south yard and the old art gallery that closes the yard. The council
reported the 2022-26 building works finished outside in March 2026.

Measured: the heights and the plan, from the Environment Agency's open 1 m laser survey, laid on the mapped streets; the
mapped outline (OpenStreetMap way 105069173) agrees in shape but lies 2 to 3 m further west and stops short of the front.
Heights are taken above the High Street pavement at the porch (21.5 m above sea level); the street climbs about 1.5 m to the
north along the front, and the drawing is level.
Estimated: the porch's depth and arches, the height of its middle gable, the front of the art gallery.
Seen: the High Street front and south side in several photographs, all roofs from the air and in the architects' model.
Left out: the shaped tops of the gables, chimneys, the yard wall, and the Art School next door to the north.

`along` runs from St George's Street to the High Street (bearing 98), `out` runs south, metres from h.site's point.
"""


def draw(h):
    s = h.site(98, 52.0606, 1.1509)
    part, box, ring = h.part, s.box, s.ring

    def cross(r, base, top, roof):                          # a gable whose ridge runs north-south
        return [[r], base, top, roof, 'gabled', 98, 0]
    west = ring([(-36.3, -15), (-27.9, -13.8), (-31.2, 11.9), (-39.7, 10.7)])
    p = [
        part(box(-23.6, 7.7, -14.5, -5), 0, 13.8, 3.7, 'gabled'),           # north range, ends in the right-hand gable
        part(box(-38.3, -.4, -5, 4.8), 0, 13.7, 3.6, 'gabled'),             # middle range, through to St George's Street
        part(box(-24.8, 7.7, 4.8, 13.9), 0, 13.8, 3.7, 'gabled'),           # south range, ends in the left-hand gable
        cross(west, 0, 13.9, 3.7),                                          # range on St George's Street
        cross(box(-21.6, -17.2, -14.6, -9.7), 0, 13.5, 2.6),                # gables of the north side
        cross(box(-17.2, -12.7, -14.6, -9.7), 0, 13.5, 2.6),
        cross(box(-12.7, -8.2, -14.6, -9.7), 0, 13.5, 2.6),
        cross(box(-20.2, -15, 9.3, 14.2), 0, 13.9, 3.2),                    # and of the south side
        cross(box(-1.2, 4, 9.3, 14.2), 0, 13.9, 3.2),
        cross(box(-.4, 6.3, -5, 4.8), 5.4, 11.5, 1.6),                      # middle of the front, set back
        part(box(-.4, 5, -5, 4.8), 0, 5.4),
        [[box(3.4, 6.5, -1.9, 1.7)], 5.4, 11.9, 1.6, 'gabled', 188, 0],
        part(box(5, 7.7, -5, 4.8), 4.3, 5.4),                               # porch
        part(box(-25, -13.2, 13.9, 24.4), 0, 7.5),                          # wing on the yard
        part(box(-25, .6, 24.4, 33.7), 0, 6.5, 1.6, 'gabled'),              # the old art gallery
        part(box(.6, 4.4, 24.4, 33.7), 0, 5.9),
        [[box(.6, 4.8, 26.5, 31.6)], 0, 7.5, 1.4, 'gabled', 188, 0],
    ]
    p += [part(box(6.7, 7.7, o - .5, o + .5), 0, 4.3) for o in (-4.5, -1.7, 1.5, 4.3)]
    outline = ring([(-36.3, -15), (-27.9, -13.8), (-29, -5), (-23.6, -5), (-23.6, -14.6), (7.7, -14.5), (7.7, 13.9), (-13.2, 13.9), (-13.2, 24.4),
                    (4.4, 24.4), (4.8, 33.7), (-25, 33.7), (-25, 4.8), (-30.3, 4.8), (-31.2, 11.9), (-39.7, 10.7)])
    # Two tall gabled wings with the lower middle and its three arches between them.
    mark = ['.#.......#.',
            '###..#..###',
            '###.###.###',
            '###########',
            '#.##.#.##.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###.#.#.###']
    return {'o': [outline], 'p': p, 'v': 308, 'g': mark}
