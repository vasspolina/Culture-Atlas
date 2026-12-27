"""Stone Chronicle Museum (Das Salname Muzeyi), National Flag Square, Baku: a power station of 1921 that fed the oil
fields, opened as a museum on 8 June 2015 (dates from the President's and the Heydar Aliyev Foundation's websites).

Two tall halls of pale stone side by side under one pair of low gabled roofs. Each ridge carries a glazed lantern running
its whole length, which ends in the gable wall as a raised pediment with a round window; the western hall stands about
11 m further forward on the north side, where the door is. The new pool and the pylons beside it are not drawn.

Measured: the outline from OpenStreetMap (way 1082401221), which is right for the foot of the walls: on the satellite
image (Esri) the roofs lean south-west of it. The lanterns' places and widths are from that image. Estimated, scaled from
the President's photograph by the known widths of the gables: eaves 17 m, lanterns 21.6 m, pediments 23 m; the lean of the
roofs on the image fits this height. Seen: the north corner, from above; not the south-east front.

`along` runs east-north-east across the gables (bearing 58.5), `out` runs along the ridges to the south-south-east;
0, 0 is the west corner.
"""


def draw(h):
    s = h.site(58.5, 40.3401625, 49.8409179)
    part, box = h.part, s.box
    p = []

    def slope(ring, base, top, rise, down):
        p.append([[ring], base, top, rise, 'skillion', down, 0])

    E = 17
    for a0, a1, o0, o1 in ((0, 24.1, 0, 32.6), (24.1, 46.2, 11, 32.6)):
        m = (a0 + a1) / 2
        w = 2.5
        p.append(part(box(a0, a1, o0, o1), 0, E))
        # The two slopes of the roof, up to the lantern.
        slope(box(a0, m - w, o0, o1), E, E + 2.9, 2.9, 238.5)
        slope(box(m + w, a1, o0, o1), E, E + 2.9, 2.9, 58.5)
        # The lantern: glass set in under a flat roof.
        p.append(part(box(m - w, m + w, o0, o1), E, 19.6))
        p.append(part(box(m - w + .2, m + w - .2, o0 + 1, o1 - 1), 19.6, 21.2))
        p.append(part(box(m - w - .5, m + w + .5, o0 + 1, o1 - 1), 21.2, 21.6))
        # The gable walls, standing over the roof, with the raised pediment in the middle.
        for e0, e1 in ((o0 - .15, o0 + .9), (o1 - .9, o1 + .15)):
            slope(box(a0 - .15, m - w - .6, e0, e1), E, 20.3, 2.7, 238.5)
            slope(box(m + w + .6, a1 + .15, e0, e1), E, 20.3, 2.7, 58.5)
            p.append(part(box(m - w - .6, m + w + .6, e0, e1), E, 21.6))
            slope(box(m - w - .9, m, e0 - .15, e1 + .15), 21.6, 23, 1.2, 238.5)
            slope(box(m, m + w + .9, e0 - .15, e1 + .15), 21.6, 23, 1.2, 58.5)
    # The pale shafts in the corner between the halls, and the door's stone frame.
    p.append(part(box(24.1, 26.6, 8.6, 11), 0, 18.6))
    p.append(part(box(8.4, 11.6, -.5, 0), 0, 8))
    p.append(part(box(-.3, 46.5, 32.6, 33), 0, 1.2))

    outline = [(0, 0), (24.1, 0), (24.1, 11), (46.2, 11), (46.2, 32.6), (0, 32.6)]
    # The two gables side by side, each with its pediment and round window.
    mark = ['..#.....#..',
            '.###...###.',
            '.#.#...#.#.',
            '###########',
            '###########',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '###########',
            '#####.#####',
            '#####.#####']
    return {'o': [s.ring(outline)], 'p': p, 'v': 175, 'g': mark}
