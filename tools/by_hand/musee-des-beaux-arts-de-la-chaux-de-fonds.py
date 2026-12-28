"""Musée des beaux-arts de La Chaux-de-Fonds, Rue des Musées 33: two gabled pavilions with a long gallery between them.

The entrance is in the north-eastern pavilion, up a few steps. Architect René Chapallaz (OpenStreetMap's tag).

Measured: all roof edges, ridges and walls, from swisstopo's lidar surface (2025), above the pavement in front (991.35 m above
sea), read against the swisstopo aerial photograph, OpenStreetMap's outline and photographs of the street front, the north-east
side, the south-west pavilion from behind and the garden side. The ground behind is about 6 m higher than the street, so the
back walls look taller here than they do from the garden. Left out: the galleries sunk in the garden, of which only low glazed
rims show, and the neighbour's house against the south-west pavilion, which OpenStreetMap takes into the same outline.
Estimated: the height of the low ochre wall on the north-east side, and the depth of the landing at the door.

`along` runs south-west with the street front, `out` north-west to the street.
"""


def draw(h):
    b = 229
    s = h.site(b, 47.10045, 6.82942)
    part, box = h.part, s.box

    def lean(a0, a1, o0, o1, lo, hi, down):
        q = part(box(a0, a1, o0, o1), lo, hi, round(hi - lo, 2), 'skillion')
        q[5] = down % 360
        return q
    p = []
    # The gallery: a slope of roof to the street and one to the garden, with a flat roof between.
    p.append(part(box(-20.2, 20.3, 4.2, 8.5), 0, 10.7))
    p.append(part(box(-20.2, 20.3, -7.4, -4.3), 0, 11.6))
    p.append(lean(-20.2, 20.3, 4.2, 8.9, 10.7, 14.5, b + 90))
    p.append(lean(-20.2, 20.3, -7.7, -4.3, 11.6, 14.5, b - 90))
    p.append(part(box(-23.6, 24.2, -4.3, 4.2), 0, 14.5))
    # The two pavilions, gable to the street.
    for a0, a1, o1 in ((-31.8, -20.1, 11.2), (20.2, 31.9, 12.2)):
        p.append(part(box(a0, a1, -7.3, o1), 0, 12.2))
        g = part(box(a0 - .7, a1 + .7, -7.6, o1 + .4), 12.2, 15.7, 3.5, 'gabled')
        g[5] = b + 90
        p.append(g)
    # The landing at the door, the low wall on the north-east side, the flat annexe behind the entrance pavilion.
    p.append(part(box(-29.4, -23.8, 11.2, 12.8), 0, .9))
    p.append(part(box(-33.1, -31.8, -7.3, 8.6), 0, 7.5))
    p.append(part(box(-30, -21.7, -10.8, -7.3), 0, 10.9))
    # The glazed stair in the garden and the passage to it.
    p.append(part(box(-2.4, 2.1, -18.3, -13.7), 0, 11.3))
    p.append(part(box(-1, 1.2, -13.7, -7.4), 0, 9.1))
    outer = s.ring([(-33.1, -7.3), (-30, -7.3), (-30, -10.8), (-21.7, -10.8), (-21.7, -7.4), (-1, -7.4), (-1, -13.7), (-2.4, -13.7), (-2.4, -18.3),
                    (2.1, -18.3), (2.1, -13.7), (1.2, -13.7), (1.2, -7.4), (31.9, -7.4), (31.9, 12.2), (20.2, 12.2), (20.2, 8.5), (-20.1, 8.5),
                    (-20.1, 11.2), (-31.8, 11.2), (-31.8, 8.6), (-33.1, 8.6)])
    mark = ['.#.......#.',
            '###.....###',
            '###########',
            '###########',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.#######.#']
    # From the street, looking south-east at the entrance pavilion.
    return {'o': [outer], 'p': p, 'v': 165, 'g': mark}
