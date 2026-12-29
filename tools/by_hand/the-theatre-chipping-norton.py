"""The Theatre, 2 Spring Street, Chipping Norton: a Salvation Army citadel of 1888, white, with a stepped parapet between
corner piers; the low white cottage on its left holds the bar and gallery, and a range on Goddards Lane, bought in 1990,
holds the green room, dressing rooms and offices. (Dates: the theatre's own site.)

Measured: all roof levels, and the place of the ridges, from the Environment Agency's open 1 m lidar, above the pavement of
Spring Street (192.1 m above sea): front 9.5 m at its middle step, hall ridge 8.7, flat block behind it 8.2, cottage 7.4,
Goddards Lane range 10.9. That range stands on higher ground: from its own pavement it is about 2 m less. The plan is
OpenStreetMap's (way 115125660), which leaves out the cottage and takes in part of the stone house; the lidar and the satellite
picture show the hall's ridge, so the front is drawn 4 m further north than a first drawing had it.
Estimated: the widths of the parapet's steps and their small differences in height (one photograph), and where the cottage
ends on the north (at the chimney seen in photographs). The ground is drawn level though it rises about 6 m to the back.
Seen: the Spring Street front with the cottage beside it, the south front of the Goddards Lane range with the theatre's sign; all
else from the air. The stone house on the right of the front, and the house behind the cottage, are not drawn: no source says that
the theatre uses them.

`along` runs from Spring Street into the block, east (bearing 107.5); `out` runs south along the street.
"""


def draw(h):
    s = h.site(107.5, 51.9429574, -1.5452708)
    part, ring, box = h.part, s.ring, s.box
    n, w = -32.2, 9.0                                       # left corner of the front, its width
    E, S = 107.5, 197.5                                     # the way a roof falls: along, out

    def x(o):                                               # the street line, a little askew
        return 6.2 - (o + 33.6) * 3.0 / 17.9

    def front(f0, f1, base, top, deep=.5):
        o0, o1 = n + f0 * w, n + f1 * w
        return part(ring([(x(o0), o0), (x(o1), o1), (x(o1) + deep, o1), (x(o0) + deep, o0)]), base, top)

    def roof(r, eaves, ridge, falls):
        q = part(r, 0, ridge, round(ridge - eaves, 2), 'gabled')
        q[5] = falls
        return q
    p = [
        front(0, 1, 0, 8.1),
        front(0, .19, 8.1, 8.7, .9),                        # corner piers
        front(.81, 1, 8.1, 8.7, .9),
        front(.27, .74, 8.1, 9.2),                          # stepped middle
        front(.37, .64, 9.2, 9.5),
        roof(ring([(x(n) + .5, n), (15.5, n), (15.5, n + w), (x(n + w) + .5, n + w)]), 6.6, 8.7, S),     # the hall
        roof(box(8, 18.5, n + w, -18.7), 6, 7.5, S),                # aisle on its south side
        part(box(15.5, 26, -33, n + w), 0, 8.2),                    # flat-roofed block behind
        part(box(18.5, 26, n + w, -18.3), 0, 8.2),
        roof(ring([(x(-39), -39), (11, -39), (11, n), (x(n), n)]), 5.5, 7.4, E),     # cottage: bar and gallery
        roof(box(12.4, 19.2, -16, -2.5), 8.3, 10.9, E),             # Goddards Lane: range at the back,
        roof(box(10.5, 20, -4.5, 1.8), 7, 9.7, S),                  # house on the lane
    ]
    outline = ring([(x(-39), -39), (11, -39), (11, -33), (26, -33), (26, -18.3), (19.2, -18.3), (19.2, -4.5), (20, -4.5), (20, 1.8), (10.5, 1.8),
                    (10.5, -4.5), (12.4, -4.5), (12.4, -18.7), (8, -18.7), (8, n + w), (x(n + w), n + w)])
    # The white front: stepped parapet, three arched windows, three doors.
    mark = ['...#####...',
            '##.#####.##',
            '###########',
            '#.##...##.#',
            '#.##...##.#',
            '#.##...##.#',
            '###########',
            '###########',
            '#.##...##.#',
            '#.##...##.#',
            '#.##...##.#']
    return {'o': [outline], 'p': p, 'v': 92, 'g': mark}
