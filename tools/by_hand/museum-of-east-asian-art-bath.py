"""Museum of East Asian Art, 12 Bennett Street, Bath: a Georgian town house of three storeys and an attic, at the end of
a row that begins on The Circus.

A plain stone front to the street under a parapet, a slate roof in two slopes with three dormers, and an open end wall
of rubble stone that follows the roof; its chimney stack is left out. A second, lower roof lies behind the first.

Measured: plan from OpenStreetMap (way 371698245); roofs from the Environment Agency's 1 m lidar surface, above the
pavement (48.7 m above sea): front ridge 13.3 m, valley 11.9 m, rear ridge about 13 m. The lidar puts the street front
about 4 m further back than the map does; the drawing keeps the map's outline, so that it meets the house next door.
Estimated from photographs: the parapet (10.8 m), the change of slope (12 m), the dormers, the porch.
Seen: the street front from both ends, with the open end wall; the back only from the air.

`along` runs south-east (bearing 137), out of the front door; `out` runs south-west, towards The Circus. The street
front is at along = -3.9, the open end wall at out = 0.
"""


def draw(h):
    s = h.site(137, 51.3864, -2.3633)
    part, box = h.part, s.box
    p = []

    def slope(a0, a1, base, top, fall):
        p.append([[box(a0, a1, 0, 11.2)], base, top, top - base, 'skillion', fall, 0])

    # The house, with the parapet along the street.
    p.append(part(box(-13.3, -3.9, 0, 11.2), 0, 10.4))
    p.append(part(box(-4.3, -3.9, 0, 11.2), 10.4, 10.8))
    # The front roof: steep, then flatter to the ridge, then down to the valley.
    p.append(part(box(-8.6, -5.4, 0, 11.2), 10.4, 11.9))
    slope(-5.4, -4.3, 10.4, 12, 137)
    slope(-6.5, -5.4, 11.9, 13.3, 137)
    slope(-8.6, -6.5, 11.9, 13.3, 317)
    # The roof behind the valley.
    p.append([[box(-13.3, -8.6, 0, 11.2)], 10.4, 13, 1.1, 'gabled', None, 0])
    # Three dormers.
    for o in (2.4, 4.4, 8.8):
        p.append(part(box(-5.8, -4.5, o - .6, o + .6), 10.6, 12.1))
    # The porch: two columns and a small pediment.
    for o in (3.9, 5.5):
        p.append(part(box(-3.9, -3.3, o - .15, o + .15), 0, 2.9))
    p.append([[box(-3.9, -3.1, 3.6, 5.8)], 2.9, 3.9, .6, 'gabled', None, 1])

    outline = box(-13.3, -3.9, 0, 11.2)
    # The street front: the dormers, three rows of windows and the door.
    mark = ['.##########',
            '##.###.#.##',
            '###########',
            '#.#.##.#.##',
            '###########',
            '#.#.##.#.##',
            '###########',
            '#.#.##.#.##',
            '######.####']
    return {'o': [outline], 'p': p, 'v': 335, 'g': mark}
