"""Luxembourg Science Center, 1 rue John Ernest Dolibois, Differdange: opened in October 2017 in the former training workshops of the
ArcelorMittal steelworks.

Two flat-roofed two-storey blocks in one line, with lower rooms between them that hold the glazed way in, and a long workshop along
the west side under a roof that falls gently to the east.

Sources: OpenStreetMap's outline, named and numbered (way 111268652); Luxembourg's lidar survey of 2024 (0.5 m); the Esri aerial;
photographs of the north block and the entrance, and one from a drone on the opening day. Measured: the plan and every roof height,
above the car park in front of the entrance (298.7 m). The ground rises about 1.5 m to the west and south. Left out: the machines and
ducts on the roofs, the sign, the wheel by the entrance. The west side was seen from the air only.
An earlier drawing showed the flat hall about 95 m to the east, which is another building.

Frame: h.site(118, 49.52206, 5.89429): `along` runs east-south-east, toward the car park, `out` south-south-west.
"""


def draw(h):
    s = h.site(118, 49.52206, 5.89429)
    P, box = h.part, s.box
    shed = P(box(-14.9, -7.4, 2.6, 39.3), 0, 8.4, .5, 'skillion')
    shed[5] = 118
    p = [
        P(box(-1, 22, -62.4, -25.4), 0, 8.1),                 # north block
        P(box(-7.2, 14.8, -32.7, -18.6), 0, 4.2),             # the way in and the rooms behind it
        P(box(7, 14.8, -18.6, -4.6), 0, 4.4),
        P(box(-14.9, 7, -18.6, 2.6), 0, 5.9),                 # the taller rooms to the west
        P(box(-7.4, -1, 2.6, 46.7), 0, 5.9),
        P(box(-1, 21.9, -4.6, 46.7), 0, 9.5),                 # south block
        shed,                                                 # the long workshop
    ]
    o = [s.ring([(-1, -62.4), (22, -62.4), (22, -25.4), (14.8, -25.4), (14.8, -4.6), (21.9, -4.6), (21.9, 46.7), (-7.4, 46.7),
                 (-7.4, 39.3), (-14.9, 39.3), (-14.9, -18.6), (-7.2, -18.6), (-7.2, -32.7), (-1, -32.7)])]
    mark = ['####.......',
            '#..#...####',
            '####...#..#',
            '###########',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '####.#.####']
    return {'o': o, 'p': p, 'v': 262, 'g': mark}
