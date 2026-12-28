"""Snowshill Manor, Snowshill, Gloucestershire: a Cotswold stone manor on a Z plan. The hipped south range carries the
classical front of 1712; a long gabled range runs north behind it, with stone gables rising from its walls, and
ends in a cross block. A small hip-roofed garden room of the early 18th century stands against the west side.
(Dates: Historic England list entry 1340081 and the Parks & Gardens page.)

Measured: the plan and all roof heights, from the Environment Agency's 1 m lidar surface, above the south lawn (227.7 m
above sea). The ground falls about 1.4 m into the west court and the lane on the east lies about 2.6 m higher, so the
west walls really stand taller than drawn and the east ones lower. OpenStreetMap's outline agrees with the lidar to
about 1 m once that is moved 0.7 m north, as done here; its north block is 2 m deeper than the lidar's.
Estimated: the eaves, from the roof slopes, and the width of the wall gables, from photographs.
Seen: the south front straight on, the west side close up and from the garden, all from the air. The east gables are
known only from the lidar. The Priest's House, dovecote and byre are separate buildings and are left out; so are chimneys.

`along` runs east, `out` runs south, metres, near the pin.
"""


def draw(h):
    s = h.site(90, 52.0029063, -1.86047)
    part, box = h.part, s.box
    p = [
        part(box(-12.4, 3.4, 1.5, 8.8), 0, 12.0, 4.0, 'hipped'),        # south range
        part(box(-4.6, 3.4, -18, 5), 0, 11.8, 4.2, 'gabled'),           # north-south range
        part(box(.5, 10.3, -24.6, -17.9), 0, 9.9, 3.1, 'gabled'),       # north block
        part(box(-9.4, -2, -6.5, -1.8), 0, 6.4, 2.2, 'hipped'),         # garden room on the west
        part(box(3.4, 5, -13, -8.8), 0, 7.6),                           # stair or hearth projection on the east
    ]
    for o in (-6.6, 0):                                                 # west wall gables
        p.append(part(box(-4.65, -.6, o - 1.3, o + 1.3), 7, 10.2, 1.9, 'gabled'))
    for o in (-6, -1.6, 3.2):                                           # east wall gables
        p.append(part(box(-.6, 3.45, o - 1.2, o + 1.2), 7, 10.4, 1.9, 'gabled'))
    outline = s.ring([(-12.4, 1.5), (-12.4, 8.8), (3.4, 8.8), (3.4, -8.8), (5, -8.8), (5, -13), (3.4, -13), (3.4, -17.9),
                      (10.3, -17.9), (10.3, -24.6), (.5, -24.6), (.5, -18), (-4.6, -18), (-4.6, -6.5), (-9.4, -6.5),
                      (-9.4, -1.8), (-4.6, -1.8), (-4.6, 1.5)])
    # The south front: the hipped roof over two rows of windows and the door right of the middle.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '###########',
            '#.##.##.#.#',
            '#.##.##.#.#',
            '###########',
            '#.##.##.#.#',
            '#.##.##.#.#',
            '######.####',
            '######.####']
    return {'o': [outline], 'p': p, 'v': 32, 'g': mark}
