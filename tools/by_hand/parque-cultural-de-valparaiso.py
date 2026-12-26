"""Parque Cultural de Valparaiso, Calle Cumming 580, Cerro Carcel: the old prison on its hill, turned into a park by HLPS
Arquitectos (2011).

Four buildings round one lawn: the long gallery of cells on the east, the new concrete building (Edificio de Difusion)
whose roof is a public terrace on the south-west, the prison's entrance building on the north and the older brick powder
house in the middle; the prison wall stands on the east and north. The outlines of the first two are OpenStreetMap's,
the others are taken from an aerial photograph (Esri World Imagery, 0.25 m to the pixel). The heights of the gallery
(eaves 9.6 m, ridge 11.3 m, open ground floor 2.7 m) and of the concrete building (underside 6.9 m, terrace 14.2 m) are
measured on the architects' plans, sections and elevations on ArchDaily, scaled by the mapped lengths; the powder house,
the entrance building and the wall are estimated against them in Cristobal Palma's photographs there and on Domus.
The site slopes: the street behind the concrete building runs near the level of its terrace, but the model stands on
level ground, the lawn's, so that side shows a wall that is really in the hill. The terrace's fall to the street is
stepped, and its depth of fall estimated.
Frames: `g` runs up the gallery's west wall (bearing 13.4), out to the east; `d` runs along the concrete building's park
front (bearing 323.1), out to the park; `a` takes the aerial's pixels, east and south from its middle.
"""


def draw(h):
    m = 220 / 900
    a = h.site(90, -33.0465, -71.6278)

    def q(*pts):
        return a.ring([((x - 450) * m, (y - 450) * m) for x, y in pts])

    part = h.part
    k = a.k
    g = h.site(13.4, -33.0465 - 54.1 / 111320, -71.6278 + 39.5 / k)
    d = h.site(323.1, -33.0465 - 60.4 / 111320, -71.6278 - 16.7 / k)
    p = []

    # The gallery of cells: the floors over the open ground floor, one low roof.
    p.append(part(g.box(0, 104.5, 0, 14.4), 2.7, 9.6))
    p.append(part(g.box(-0.6, 105.1, -0.6, 15), 9.5, 11.3, 1.7, 'gabled'))
    p.append(part(g.box(0, 104.5, 0, 3.3), 0, 2.7))
    p.append(part(g.box(0, 10.9, 3.3, 14.4), 0, 2.7))
    # The rounded rooms that stand in the open floor.
    for x0, x1 in ((13.3, 20.4), (24.1, 39.1), (43.8, 57.4), (63.9, 76.6), (82.1, 94.7)):
        w = x1 - x0
        p.append(part(g.ring([(x0 + w * .3, 6.2), (x0 + w * .8, 6.2), (x1, 9), (x1 - w * .15, 11.5), (x0 + w * .55, 14.2),
                              (x0 + w * .2, 13), (x0, 9.5)]), 0, 2.7))

    # The concrete building: the low floor with the walk over it, the block behind, and the long box over the walk.
    whole = d.ring([(0, 0), (7.5, -24.1), (16.3, -48.3), (82.4, -45.3), (87, -42.4), (95, 0)])
    p.append(part(d.ring([(0, -4), (1.2, -4), (7.5, -24.1), (16.3, -48.3), (82.4, -45.3), (87, -42.4), (94.2, -4)]), 0, 3.9))
    p.append(part(d.ring([(9, -14), (12.5, -25), (90, -25), (92, -14)]), 3.9, 14.2))
    p.append(part(d.ring([(7.8, -25), (12, -36), (88.2, -36), (90.3, -25)]), 3.9, 13.4))
    p.append(part(d.ring([(12, -36), (16.3, -48.3), (82.4, -45.3), (87, -42.4), (88.2, -36)]), 3.9, 12.6))
    # The box, 7 m high; its south end is open like a frame. A slot of light runs between it and the block.
    p.append(part(d.box(5, 94.6, -10, 0), 6.9, 14.2))
    p.append(part(d.box(0, 5, -10, 0), 6.9, 7.6))
    p.append(part(d.box(0, 5, -10, 0), 13.5, 14.2))
    p.append(part(d.box(0, 5, -0.6, 0), 7.6, 13.5))
    p.append(part(d.box(0, 5, -10, -9.4), 7.6, 13.5))
    for x0, x1 in ((5, 13.6), (58.3, 63.7), (76, 93)):
        p.append(part(d.box(x0, x1, -14, -10), 6.9, 14.2))
    # Its legs, wider at the top.
    for x in (23.5, 62, 68, 84):
        p.append(part(d.box(x - 0.9, x + 0.9, -1.6, -0.2), 0, 3.5))
        p.append(part(d.box(x - 1.7, x + 1.7, -1.6, -0.2), 3.5, 5.4))
        p.append(part(d.box(x - 2.5, x + 2.5, -1.6, -0.2), 5.4, 6.9))
    # The stair heads on the terrace.
    p.append(part(d.box(62.5, 67, -17.5, -14), 14.2, 18.0))
    p.append(part(d.box(25.5, 29.8, -18, -14), 14.2, 16.7))
    p.append(part(d.box(45, 48.2, -18, -14), 14.2, 16.7))

    # The powder house, brick under a rounded roof.
    r = h.site(16, -33.0465 + 20 / 111320, -71.6278 + 1.2 / k)
    p.append(part(r.box(-12, 12, -5, 5), 0, 6.6, 2.8, 'round'))
    # The entrance building: two low wings and a gable between them.
    p.append(part(q((540, 190), (600, 204), (593, 230), (534, 215)), 0, 5.4, 1.6, 'gabled'))
    p.append(part(q((636, 210), (696, 224), (690, 250), (630, 236)), 0, 5.4, 1.6, 'gabled'))
    p.append(part(q((594, 190), (640, 201), (627, 251), (583, 241)), 0, 7.4, 2.6, 'gabled'))
    # The prison wall.
    p.append(part(q((392, 160), (536, 192), (535, 195), (391, 163)), 0, 4.8))
    p.append(part(q((694, 226), (856, 262), (856, 265), (693, 229)), 0, 4.8))
    p.append(part(q((856, 262), (859, 263), (696, 690), (693, 689)), 0, 4.8))

    # The gallery with its two rows of small windows behind, the long box on its slanting legs in front.
    mark = ['###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '...........',
            '###########',
            '###########',
            '..##...##..',
            '..##...##..',
            '...#...#...']
    return {'o': [whole, g.box(-0.6, 105.1, -0.6, 15), r.box(-12, 12, -5, 5),
                  q((540, 190), (594, 202), (597, 190), (640, 201), (638, 210), (696, 224), (690, 250), (630, 238), (627, 251), (583, 241), (586, 228), (534, 215))],
            'p': p, 'v': 235, 'g': mark}
