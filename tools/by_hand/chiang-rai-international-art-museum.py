"""Chiang Rai International Art Museum (CIAM), Rim Kok, Chiang Rai: a black tower and a white one on a long low podium.

The two square towers, one for each of Chiang Rai's best-known artists (Thawan Duchanee and Chalermchai Kositpipat, by a
visitor listing), have pyramid roofs, glazed at the foot, and are joined by an open footbridge. Behind them a second
storey looks out through a row of tall white fins. Seen in photographs from the garden to the north-east, from the entrance
side (north-west), from the south-west and from across the pond.
Not in OpenStreetMap. The place, the bearing (149) and the outline come from the only aerial picture that shows it (Esri
World Imagery, zoom 17, coarse), with the towers moved back about 10 m along the front for its lean: good to about 3 m.
Heights are scaled from a photograph with people sitting along the garden front: podium 8.2 m, tower eaves 24.2, tops
29.6, bridge 16.4. Estimated: the depth of the second storey, the glazed room on its roof, the lift block, the fins' number.

`along` runs south-east with the garden front, `out` runs south-west, away from the garden.
"""


def draw(h):
    s = h.site(149, 19.94214, 99.85907)
    part, p = h.part, []

    def box(a0, a1, o0, o1, z0, z1, *r):
        p.append(part(s.box(a0, a1, o0, o1), z0, z1, *r))

    # The podium: set-back walls under a thin deck, the entrance wing at the north-west with its steps.
    box(-23, 27, -11, 19.5, 0, 7.6)
    box(-25, 27.8, -12.5, 20.2, 7.6, 8.2)
    box(-22, -9, 19.5, 24, 0, 7.6)
    box(-25, -9, 20.2, 25.5, 7.6, 8.2)
    for k in range(3):
        box(-29 + 1.2 * k, -23, -10, 23, 0 if not k else .3 * k, .3 * (k + 1))

    # The towers.
    for a in (-13.3, 19.7):
        o, w = -3.5, 5.75
        box(a - w, a + w, o - w, o + w, 8.2, 24.2)
        box(a - w - .2, a + w + .2, o - w - .2, o + w + .2, 23.7, 24.2)
        for z in (13.3, 18.7):
            box(a - w - .15, a + w + .15, o - w - .15, o + w + .15, z, z + .5)
        box(a - w, a + w, o - w, o + w, 24.2, 29.6, 5.4, 'pyramidal')
    # The bridge between them, with its rails.
    box(-7.5, 13.9, -4.8, -2.2, 15.1, 16.4)
    for o in (-4.8, -2.3):
        box(-7.5, 13.9, o, o + .1, 16.4, 17.5)

    # The second storey between and behind them, its roof, the glazed room on top and the white lift block.
    box(-9, 14, 3, 18.5, 8.2, 12)
    box(-9.6, 14.6, 2.2, 19.4, 12, 12.6)
    box(-7, 6, 3.5, 9, 12.6, 15)
    box(-15.5, -9.6, 7.5, 12.8, 8.2, 17.5)
    # The fins along the south-west front.
    for k in range(10):
        a = -8.6 + 2.5 * k
        box(a, a + .6, 20.2, 21.6, 0, 13.8)

    outline = [s.ring([(-25, -12.5), (27.8, -12.5), (27.8, 20.2), (-9, 20.2), (-9, 25.5), (-25, 25.5)])]
    # The two pointed towers and the bridge between them, on the podium.
    mark = ['..#.....#..',
            '.###...###.',
            '#####.#####',
            '#...#.#####',
            '#...#######',
            '#...#.#####',
            '#...#.#####',
            '#...#######',
            '###########',
            '###########']
    return {'o': outline, 'p': p, 'v': 239, 'g': mark}
