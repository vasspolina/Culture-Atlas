"""Alliance Francaise de Lagos, Mike Adenuga Centre, 9 Osborne Road, Ikoyi (Baron Architecture; opened in July 2018).

From the drone view of June 2019 and the views of the forecourt (Wikimedia Commons), two more on shore.africa, and Esri's
imagery. A long white flat-roofed block with an L-shaped front: at the west a solid wing, then a deep white frame
round a glass front hung with four dark boxes, its left side the slanted wall with the Alliance's name; behind and to
the left the long back range that ends in the wing with the Centre's name; before that the restored two-storey house of
the site, white under a dark hipped roof, with a porch and a balustraded terrace. In the grounds the open-air
amphitheatre and the gatehouse.
Plans are OpenStreetMap's two outlines, with the steps in them read from the imagery. Heights are estimates from the
storeys (three in the block, two in the house). `along` runs from west to east (bearing 109), `out` runs south, away from
Osborne Road, from the pin.
"""


def draw(h):
    s = h.site(109)
    part = h.part
    p = []
    T = 12.4
    # The west wing, the middle, the back range and its end wing.
    p.append(part(s.box(-35.7, -20.3, -13.2, 17.4), 0, T))
    p.append(part(s.box(-20.3, 12.0, -5.2, 17.4), 0, T - 0.7))
    p.append(part(s.box(12.0, 31.0, 8.0, 17.4), 0, T))
    p.append(part(s.box(31.0, 41.6, 3.4, 17.4), 0, T + 0.5))
    # The frame: the slanted name wall and the roof thrown forward over the glass.
    p.append(part(s.ring([(2.0, -5.2), (8.6, -11.2), (9.4, -11.2), (12.0, 2.0), (12.0, 8.0), (2.0, 8.0)]), 0, T))
    p.append(part(s.box(-20.3, 9.0, -11.2, -5.2), T - 0.9, T))
    # The four dark boxes on the glass, the first one wider, and the raised cafe terrace.
    for a0, a1 in ((-5.6, -1.2), (-9.0, -7.0), (-12.4, -10.4), (-15.8, -13.8)):
        p.append(part(s.box(a0, a1, -7.4, -5.2), 5.4, 10.4))
    p.append(part(s.box(-20.3, 0.5, -10.6, -5.2), 0, 1.2))
    # The stair head and plant on the roof.
    p.append(part(s.box(2.2, 5.2, 9.0, 12.0), T - 0.7, T + 2.0))
    p.append(part(s.box(-33.0, -29.5, 13.0, 16.0), T, T + 1.0))
    # The house: walls, porch with the room over it on posts, the terrace to the west, and the roofs.
    p.append(part(s.box(17.5, 30.4, -8.4, 4.6), 0, 6.8))
    p.append(part(s.box(16.6, 31.2, -9.3, 5.4), 6.8, 10.0, 2.9, 'hipped'))
    p.append(part(s.box(20.4, 26.4, -13.6, -8.4), 3.4, 6.8))
    for a in (20.8, 26.0):
        for o in (-13.2, -10.8):
            p.append(part(s.box(a - 0.4, a + 0.4, o - 0.4, o + 0.4), 0, 3.4))
    p.append(part(s.box(19.6, 27.2, -14.4, -5.0), 6.8, 9.0, 2.0, 'gabled'))
    p.append(part(s.box(11.6, 17.5, -8.4, 5.0), 0, 3.6))
    p.append(part(s.box(11.6, 17.5, -8.4, -8.2), 3.6, 4.5))
    # The amphitheatre: curved steps that face the west wing's end, the high wall at their right.
    ca, co = -28.0, -14.6
    for r0, r1, z in ((5.4, 7.0, 0.6), (7.0, 8.6, 1.2), (8.6, 10.2, 1.8), (10.2, 11.8, 2.4)):
        p.append(part(s.arc(ca, co, r0, r1, 185, 358, 18), 0, z))
    p.append(part(s.arc(ca, co, 11.8, 12.2, 185, 358, 18), 0, 3.6))
    # The gatehouse: the guards' room and the roofed gate.
    p.append(part(s.ring([(-4.4, -29.5), (-0.5, -30.5), (3.0, -27.2), (3.0, -22.8), (-4.4, -22.8)]), 0, 3.4))
    p.append(part(s.box(3.0, 14.0, -26.6, -23.2), 3.4, 4.0))
    for a in (3.4, 8.5, 13.6):
        p.append(part(s.box(a - 0.4, a + 0.4, -26.2, -23.6), 0, 3.4))
    mark = ['###########',
            '#..########',
            '#.....#####',
            '###..##.#.#',
            '####.#####.',
            '####.######',
            '#.##.#.#.#.',
            '#.##.#.#.#.',
            '###########']
    o = [s.ring([(-35.7, -13.2), (-20.3, -13.2), (-20.3, -11.2), (9.0, -11.2), (11.6, -8.4), (20.4, -8.4), (20.4, -13.6), (26.4, -13.6),
                 (26.4, -8.4), (30.4, -8.4), (30.4, 3.4), (41.6, 3.4), (41.6, 17.4), (-35.7, 17.4)])]
    # From Osborne Road, as in the drone view, looking south.
    return {'o': o, 'p': p, 'v': 192, 'g': mark}
