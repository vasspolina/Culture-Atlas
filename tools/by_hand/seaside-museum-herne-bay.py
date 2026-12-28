"""The Seaside Museum Herne Bay, 12 William Street: a narrow three-storey stuccoed house at the open end of a row, with a
shop front, a straight parapet hiding a roof of two slopes that meet in a valley, and a long flat-roofed wing behind.

Measured: all heights from the Environment Agency's 1 m lidar surface, above the pavement (5.9 m above sea); the plan from
OpenStreetMap (way 646609680). The map puts the street front some 2 m further east than the lidar does; the drawing
takes a line between the two, nearer the lidar.
Estimated from photographs of the front: the shop front and the parapet's thickness.
Seen: the front straight on, the front with the blank north side; the back only from the air.

`along` runs from the back to the street, east (bearing 92); `out` runs south; the open north side is at out = 0.
"""


def draw(h):
    s = h.site(92, 51.372388888, 1.128388888)
    part, box = h.part, s.box
    p = [
        part(box(-5.6, 4.6, 0, 6.6), 0, 9.4),
        [[box(-5.6, 4.2, 0, 3.3)], 9.4, 10.7, 1.3, 'skillion', 182, 0],
        [[box(-5.6, 4.2, 3.3, 6.6)], 9.4, 10.7, 1.3, 'skillion', 2, 0],
        part(box(4.2, 4.6, 0, 6.6), 9.4, 11.2),             # street parapet
        part(box(4.6, 5.3, .2, 6.4), 0, 3.5),               # shop front
        part(box(-20.3, -5.6, 0, 6.5), 0, 6.8),             # back wing
    ]
    outline = s.ring([(-20.3, 0), (4.6, 0), (4.6, .2), (5.3, .2), (5.3, 6.4), (4.6, 6.4), (4.6, 6.6), (-5.6, 6.6), (-20.3, 6.5)])
    # The front: parapet, two windows on each upper floor, the shop front below.
    mark = ['#######',
            '#######',
            '#.###.#',
            '#.###.#',
            '#######',
            '#.###.#',
            '#.###.#',
            '#######',
            '#######',
            '#..#..#',
            '#..#..#']
    return {'o': [outline], 'p': p, 'v': 240, 'g': mark}
