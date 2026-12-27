"""Kornik Castle, ul. Zamkowa 5, Kornik: a moated castle rebuilt for Tytus Dzialynski in the mid-19th century, after a
project by Karl Friedrich Schinkel that he used freely.

White battlemented blocks with slender octagonal turrets at their corners, square towers on the garden side, and one round
brick tower (1856 to 1857) at the north-east with a thinner turret climbing past it. The entrance front looks north over the
moat; the garden front has a tall middle with a great pointed arch.

Measured: the outline from OpenStreetMap (way 134633044), which marks every turret and tower. Scaled from photographs
against that outline: battlements of the front 18.5 m and its turrets 21.9 m, garden middle 22.5 m and its turrets 26 m,
square towers 21 m, round tower 24 m and its turret 28 m, north-west bastion 14 m; expect a metre or two of error. The
arrangement of roofs inside, with the long glazed hall through the middle, is from above (Esri World Imagery), corrected
for the lean of the picture. Estimated: the heights of the inner roofs, the loggias and the east link. Seen: the north
front from the air, the west, garden and east sides (whitemad.pl, the Kornik Library's site and guidebook, which gives the
tower's dates). The bridges over the moat are not drawn.

`along` runs east-north-east with the entrance front (bearing 74.4), `out` runs towards the garden; the entrance front is at
out = -14.
"""


def draw(h):
    s = h.site(74.4, 52.243935, 17.09086)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, to=None, across=0):
        p.append([[ring], base, top, rise, shape, to, across])

    def turret(a, o, r, top):
        p.append(part(s.circle(a, o, r, 8), 0, top - 2.2))
        p.append(part(s.circle(a, o, r + .25, 8), top - 2.2, top))

    # The entrance front: two blocks with the lower bay of the door between them, a turret at each corner.
    p.append(part(box(-15, -5.6, -14, -3.4), 0, 18.5))
    p.append(part(box(1.3, 11.6, -14.3, -2.8), 0, 18.5))
    p.append(part(box(-5.6, 1.3, -14, -8), 0, 15.4))
    for a, o in ((-14.8, -13.6), (-6.1, -14.3), (1.8, -14.5), (10.6, -14.9)):
        turret(a, o, .8, 21.9)
    # The glazed hall through the middle of the house, its gable rising behind the door.
    p.append(part(box(-6.8, 4.3, -8, 12), 0, 18.6))
    roof(box(-6.3, 3.8, -7.6, 12), 18.6, 20.6, 2, 'gabled')
    p.append(part(box(-4.6, 2.2, -8.2, -7.6), 18.6, 20.4))
    # The round brick tower, its wider battlements, and the turret beside it.
    a, o = 12.7, -5.4
    p.append(part(s.circle(a, o, 4.8, 28), 0, 4))
    p.append(part(s.circle(a, o, 4.5, 28), 4, 19.6))
    p.append(part(s.circle(a, o, 4.85, 28), 19.6, 21))
    p.append(part(s.circle(a, o, 5.2, 28), 21, 24))
    p.append(part(s.circle(13.5, -9.6, 1.6, 16), 0, 25.6))
    p.append(part(s.circle(13.5, -9.6, 1.9, 16), 25.6, 28))
    # The round bastion at the north-west.
    p.append(part(s.circle(-17, -5.6, 3.7, 24), 0, 12))
    p.append(part(s.circle(-17, -5.6, 4, 24), 12, 14))
    # The lower ranges on either side of the hall, with the loggias that fill the gaps between the towers.
    p.append(part(box(-15.6, -6.8, -3.4, 4), 0, 14))
    p.append(part(box(-15.6, -6.8, 4, 9.2), 0, 11))
    p.append(part(box(-19, -15.6, .6, 9.2), 0, 10.4))
    p.append(part(box(4.3, 14.6, -2.8, 3), 0, 14))
    p.append(part(box(4.3, 14.6, 3, 7.4), 0, 11))
    p.append(part(box(14.6, 16.4, -1.5, 7.5), 0, 11.6))
    p.append(part(box(16.4, 18.4, 4.2, 7.5), 0, 11.6))
    roof(box(14.8, 18.4, 4.2, 7.5), 11.6, 14, 2.4, 'gabled', None, 1)
    # The garden side: square towers at both ends, the ranges beside the middle, a two-storey bay window.
    for a0, a1, o0, o1 in ((-20.3, -15.2, 9.2, 16.3), (13.6, 19.4, 7.4, 16.9)):
        p.append(part(box(a0, a1, o0, o1), 0, 19))
        p.append(part(box(a0 - .35, a1 + .35, o0 - .35, o1 + .35), 19, 21))
    p.append(part(box(-15.2, -8.4, 9.2, 14.7), 0, 18.8))
    p.append(part(s.ring([(-13.6, 14.7), (-13.6, 15.7), (-12.3, 17), (-10.5, 17), (-9.2, 15.7), (-9.2, 14.7)]), 0, 14.4))
    p.append(part(box(4.2, 13.6, 7.4, 16.7), 0, 18.8))
    roof(box(4.4, 13.4, 8, 16), 18.8, 20, 1.2, 'gabled')
    # The tall middle, its two turrets, and the terrace in front of the great arch.
    p.append(part(box(-8.4, 4.2, 9.4, 14.5), 0, 22.5))
    p.append(part(box(-8.4, -6.8, 14.5, 20), 0, 22.5))
    p.append(part(box(2.6, 4.2, 14.5, 20), 0, 22.5))
    p.append(part(box(-6.8, 2.6, 14.5, 18.6), 0, 10))
    p.append(part(s.ring([(-6.8, 18.6), (-6.8, 20), (2.6, 20), (2.6, 18.6)]), 19.4, 22.5))
    p.append(part(box(-6.8, 2.6, 14.5, 18.6), 19.4, 22.5))
    roof(box(-7.6, 3.4, 10, 19.2), 22.5, 24, 1.5, 'hipped')
    turret(-8.9, 19.8, 1, 26)
    turret(4.6, 20.4, 1, 26)
    p.append(part(box(-8.5, 4.1, 18.6, 25), 0, 4))

    outline = s.ring([(-15.6, -14.2), (11.6, -14.4), (15, -11), (17.5, -6.5), (17.5, -3), (15.4, -1.3), (18.5, 3.8), (18.5, 7.4), (19.5, 7.4), (19.5, 16.8), (4.3, 16.8), (4.1, 25.2), (-8.6, 24.9),
                      (-8.4, 16), (-10.5, 17), (-12.3, 17), (-13.6, 15.6), (-20.2, 16.3), (-20.3, 9.2), (-19, 9.1), (-19, .6), (-16.7, -1.8), (-19.5, -2.4), (-20.9, -5.5), (-19.4, -8.7), (-15, -9.7)])
    # The entrance front as one comes over the bridge: the tower and its turret on the left, four thin turrets, the door.
    mark = ['.#.........',
            '###........',
            '####.#.#..#',
            '###########',
            '###########',
            '###.###.###',
            '###########',
            '###.#.#.###',
            '#####.#####',
            '#####.#####']
    return {'o': [outline], 'p': p, 'v': 164, 'g': mark}
