"""Ross Memorial Museum (Chestnut Hall, the Harris Hatch house), 188 Montague Street, Saint Andrews, New Brunswick: a square
two-storey brick house of 1824 (date: OpenStreetMap) on a stone basement, with a very low hipped roof, a chimney near each of
its four corners, a broad flight of steps to the door, and a shingled wing on its left.

Sources: Natural Resources Canada's open lidar (HRDEM 1 m), from which the walls, eaves, roof and wing are read;
OpenStreetMap way 446599011 (15.6 by 14.7 m for the house, the wing); two photographs of the front on Flickr; the Esri aerial,
which shows the four chimneys.

Measured (lidar): eaves 8.3 m, roof 11.2 m, wing 7.9 m. Estimated: the height of the chimneys, the steps. The brick building
beside it is the Ross Memorial Library, a different institution, and is not drawn.

Frame: h.site(123) at the point below: `along` runs south-east with the front, `out` runs toward Montague Street, in metres.
"""

LAT, LON = 45.07595, -67.0516
B = 123


def draw(h):
    s = h.site(B, LAT, LON)
    p = []

    def box(a0, a1, o0, o1, top, base=0, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The house: stone basement, brick walls, the eaves and the low roof.
    box(-3.9, 12.1, -6.7, 8.4, 1.4)
    box(-3.7, 11.9, -6.5, 8.2, 8.0, 1.4)
    box(-4.2, 12.4, -7, 8.7, 8.3, 8.0)
    box(-4.2, 12.4, -7, 8.7, 11.2, 8.3, 2.9, 'hipped')
    # Four chimneys.
    for a in (-2.9, 10.1):
        for o in (-2.4, 4.6):
            box(a, a + 1, o, o + 1.5, 11.9, 8.3)
    # The steps to the door.
    for i in range(3):
        box(2.4 - i * .3, 5.8 + i * .3, 8.4, 9.4 + i * .6, 1.3 - i * .4)

    # The shingled wing: ridge running away from the house.
    p.append([[s.box(-11.2, -3.7, -6.2, -0.7)], 0, 7.9, 1.7, 'skillion', (B - 90) % 360, 0])
    p.append([[s.box(-11.2, -3.7, -0.7, 4.6)], 0, 7.9, 1.7, 'skillion', (B + 90) % 360, 0])

    o = [s.ring([(-11.2, -6.2), (-3.9, -6.2), (-3.9, -6.7), (12.1, -6.7), (12.1, 8.4), (-3.9, 8.4), (-3.9, 4.6), (-11.2, 4.6)])]
    # Its mark: the five-bay front, the fanlit door, two chimneys.
    mark = ['.#.......#.',
            '.#.......#.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.....#.#',
            '#.#.#.#.#.#',
            '#####.#####',
            '####...####']
    # From Montague Street, a little from the left.
    return {'o': o, 'p': p, 'v': 48, 'g': mark}
