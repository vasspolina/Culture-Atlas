"""Canberra Glassworks: the Kingston Powerhouse, 11 Wentworth Avenue, Kingston, Canberra (John Smith Murdoch, 1913-15; closed 1957).

The concrete boiler house carries two steep tiled roofs side by side, each with a raised ventilator along its ridge.
Annexes stand along its north-west side, one of them behind a parapet; the coal hoist hangs from the north-east end; and the lower
engine room, now the way in, runs out from the south-east side. Converted to glass studios in 2006-07.
Plan: OpenStreetMap (way 253410377), at the foot of the walls; roofs from the Esri picture, moved for their lean.
No height is published. Those of the boiler house and its annexes come from fitting a camera to a photograph from the west
(Wikimedia Commons), good to about 1 m: eaves 11.8 m, ridges 17.6 m, parapet 11 m, end annexes 6.3 and 6.7 m. The engine room
(eaves 6.3 m, ridge 10.6 m) and the hoist are judged by eye against them; the flat-roofed wing (4 m) is a guess.
Left out: the round foot of the old chimney with the glass light sculpture on it, whose height no photograph settles.
`along` runs north-east with the ridges (bearing 46.3), `out` runs south-east.
"""


def draw(h):
    s = h.site(46.3, -35.3115975, 149.1436952)
    part, box = h.part, s.box
    p = []

    def gable(a0, a1, o0, o1, base, top, rise):
        p.append([[box(a0, a1, o0, o1)], base, top, rise, 'gabled', None, 0])

    # The boiler house: walls with a cornice, two roofs, two ventilators.
    p.append(part(box(-14.5, 25.4, -19, 11.5), 0, 11.8))
    p.append(part(box(-15, 25.9, -19.5, 12), 9.4, 10))
    for o in (-11.4, 3.9):
        gable(-15.5, 26.4, o - 8.2 if o < 0 else -3.75, -3.75 if o < 0 else o + 8.2, 11.8, 17.6, 5.8)
        gable(-10, 20, o - 3.6, o + 3.6, 13.6, 18.1, 1.5)
    # The annexes on the north-west: two low ones at the ends, and the tall one behind its parapet.
    p.append(part(box(-13.4, -7.6, -21.7, -19), 0, 6.3))
    p.append(part(box(16.5, 24.4, -23.5, -19), 0, 6.7))
    p.append(part(box(-5, 15.6, -23.3, -19), 0, 9.4))
    p.append(part(box(-5, 15.6, -23.3, -22.7), 9.4, 10.6))
    p.append(part(box(-5, -4.4, -22.7, -19), 9.4, 10.6))
    p.append(part(box(15, 15.6, -22.7, -19), 9.4, 10.6))
    for a0, a1 in ((-5, -0.8), (11.4, 15.6)):
        p.append(part(box(a0, a1, -23.3, -22.7), 10.6, 11.3))
    # The coal hoist: a bunker under its own roof, hung on two steel legs.
    p.append(part(box(25.4, 29.5, 4.3, 8.7), 7.5, 13))
    gable(22, 30.2, 3.7, 9.3, 13, 15.2, 2.2)
    for o in (4.7, 8.3):
        p.append(part(box(28.7, 29.5, o - 0.4, o + 0.4), 0, 7.5))
    # The engine room with its ventilator, the entrance box, the flat-roofed wing and its open canopy.
    p.append(part(box(-2.1, 13.2, 11.5, 21.2), 0, 6.3))
    p.append(part(box(-4.2, 15.5, 21.2, 35), 0, 6.3))
    gable(-4.6, 15.9, 11.5, 35.6, 6.3, 10.6, 4.3)
    gable(3.6, 7.7, 13.5, 33, 8.8, 11.2, 0.8)
    p.append(part(box(13.2, 15.6, 13.8, 17.6), 0, 3))
    p.append(part(box(15.5, 22.7, 21.1, 34.8), 0, 4))
    p.append(part(box(22.7, 28.8, 22.6, 32.8), 3.2, 3.5))
    for a in (25.7, 28.5):
        for o in (22.9, 32.5):
            p.append(part(box(a - 0.15, a + 0.15, o - 0.15, o + 0.15), 0, 3.2))
    o = [s.ring([(-14.5, -19), (-13.4, -19), (-13.4, -21.7), (-7.6, -21.7), (-7.6, -19), (-5, -19), (-5, -23.3), (15.6, -23.3), (15.6, -19), (16.5, -19), (16.5, -23.5),
                 (24.4, -23.5), (24.4, -19), (25.4, -19), (25.4, 4.3), (29.5, 4.3), (29.5, 8.7), (25.4, 8.7), (25.4, 11.5), (13.2, 11.5), (13.2, 13.8), (15.6, 13.8), (15.6, 17.6),
                 (13.2, 17.6), (13.2, 21.1), (22.7, 21.1), (22.7, 34.8), (-4.2, 35), (-4.2, 21.2), (-2.1, 21.2), (-2.1, 11.5), (-14.5, 11.5)])]
    mark = ['..#.....#..',
            '.###...###.',
            '#####.#####',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # From the west: the two gable ends and the parapet side.
    return {'o': o, 'p': p, 'v': 100, 'g': mark}
