"""Casa Museo Violeta Parra, San Carlos: a low adobe street house under one tiled roof, with a deep red board at the eaves.

The national monuments council's sheet gives the rest: a continuous-front house of adobe and clay tiles, over a century
old, a monument since 1992, restored after the 2010 earthquake, a museum since September 2016. The outline is
OpenStreetMap's (front 13.7 m, depth 10 m); Esri's aerial picture agrees and shows the ridge about 4 m behind the front.
The front comes from the national museum register's photograph and two in the council's sheet, one showing the south gable.
Heights are scaled from the front's mapped width: the red board 3.75 to 4.2 m, the doors' surrounds 2.95 m. The ridge
(6.2 m) and the back eaves (3.0 m) are estimates. The tiled roof seen from above running on north behind the white
neighbour is not mapped as the museum's and is left out.

`along` runs down the front to the south from its north corner; `out` runs from it to the street, west-north-west.
"""


def draw(h):
    s = h.site(194.6, -36.4270655, -71.9547082)
    p = []
    box = lambda a0, a1, o0, o1, top, base=0: p.append(h.part(s.box(a0, a1, o0, o1), base, top))
    # The walls, the back gallery, and the roof's two slopes, gabled at both ends.
    box(0.2, 13.5, -9.9, -0.2, 3.0)
    box(0.2, 13.5, -5.6, -0.2, 3.8)
    p.append([[s.box(-0.1, 14.0, -4.0, 0.7)], 3.75, 6.2, 2.05, 'skillion', 284.6, 0])
    p.append([[s.box(-0.1, 14.0, -10.3, -4.0)], 2.9, 6.2, 3.2, 'skillion', 104.6, 0])
    # The red board along the eaves, and the posts and brackets that end the front.
    box(-0.3, 14.4, 0.55, 0.8, 4.2, 3.75)
    for a in (0, 13.4):
        box(a, a + 0.35, -0.2, 0.25, 3.75)
        box(a, a + 0.35, 0.2, 0.6, 3.75, 3.4)
    # The skirting, broken by the two doors; the surrounds of the window and the doors.
    for a0, a1 in ((0.35, 6.5), (8.2, 11.2), (12.75, 13.4)):
        box(a0, a1, -0.2, 0, 0.8)
    box(1.95, 3.5, -0.2, 0.05, 2.9, 0.8)
    for a0, a1 in ((6.45, 8.25), (11.25, 12.75)):
        box(a0, a0 + 0.2, -0.2, 0.05, 2.95)
        box(a1 - 0.2, a1, -0.2, 0.05, 2.95)
        box(a0, a1, -0.2, 0.05, 2.95, 2.75)
    mark = ['..#######..',
            '.#########.',
            '###########',
            '#.........#',
            '#.##.##.#.#',
            '#.##.##.#.#',
            '#....##.#.#',
            '###########']
    # Seen from the west-north-west, across the street.
    return {'o': [s.box(0, 13.7, -10, 0)], 'p': p, 'v': 105, 'g': mark}
