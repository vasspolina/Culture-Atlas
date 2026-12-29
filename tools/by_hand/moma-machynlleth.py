"""MOMA Machynlleth (the Tabernacle), Heol Penrallt, Machynlleth: the former Wesleyan chapel, a concert hall since 1986; the
three-storey house on the street, Harvey House, now the Ellis Building (bought 1988); the linking building of 1994 by David
Thomas and the green-room block beside it; and the stone Tannery behind, a gallery since 2014, joined by a bridge. (Dates
and names: the museum's own site.)

Measured: all roof heights and the plan, from the Welsh Government's open 1 m laser survey laid on the mapped streets, taken
above the pavement at the house (14.7 m above sea level). OpenStreetMap maps the chapel and the Tannery (ways 1498142762 and
1498142763); the chapel is about 2 m longer in the survey than on the map. The ground rises about a metre to the Tannery.
Estimated: the width of the house along the street (from a photograph, against its height), the low roofs of the linking
building and green-room block, the chapel's side bays and steps, the thickness of the bridge.
Seen: the street, the chapel front and the Tannery in the museum's photographs; the rest only from the air.
Left out: the brick house on the left and the house right of the entrance, which are not shown to be the museum's; the canopy.

`along` runs from the street eastward (bearing 110.9), `out` runs south along it; the chapel's own frame, `c`, is turned to
bearing 103.7 about the same point.
"""


def draw(h):
    s, c = h.site(110.9, 52.5916, -3.8524), h.site(103.7, 52.5916, -3.8524)
    part = h.part
    p = [
        [[s.box(-20, -9.8, -7.2, .7)], 0, 11.3, 3.2, 'gabled', 110.9, 0],           # house on the street
        part(c.box(-2.6, 15, -.3, 13.3), 0, 13.1, 3.8, 'gabled'),                   # chapel
        part(c.box(-3.5, -2.6, -.3, 13.3), 0, 10.4),                                # its front: side bays and pediment
        [[c.box(-3.7, -2.6, 2.3, 10.7)], 0, 13.5, 2.6, 'gabled', 193.7, 0],
        part(c.arc(-3.5, 6.5, 0, 3.9, 90, 270, 14), 0, .4),                         # steps
        part(c.arc(-3.5, 6.5, 0, 3.2, 90, 270, 14), .4, .8),
        part(c.arc(-3.5, 6.5, 0, 2.5, 90, 270, 14), .8, 1.2),
        part(c.box(-9, 14, -8.3, -2.2), 0, 7.7, 1.8, 'gabled'),                     # linking building
        part(c.box(-5, 14, -2.2, -.3), 0, 7.1),
        [[c.box(-9.4, -5, -6, 1.4)], 0, 7.3, 1.7, 'gabled', 103.7, 0],
        [[c.box(7.3, 14.4, -15.2, -5.2)], 0, 7.4, 2, 'gabled', 103.7, 0],           # green-room block
        part(c.box(3.9, 7.3, -14.6, -8.3), 0, 5.4),
        [[s.box(16.8, 26.4, -3, 12.4)], 0, 10.6, 2.3, 'gabled', 110.9, 0],          # Tannery
        part(s.box(14, 16.8, -1.6, 1.4), 2.8, 3.5),                                 # bridge
    ]
    outline = c.ring([(-3.7, 13.3), (-3.7, 1.4), (-9.4, 1.4), (-9.4, -8.3), (3.9, -8.3), (3.9, -14.6), (7.3, -15.2), (14.4, -15.2), (15, -.3), (15, 13.3)])
    # The chapel front: pediment, lower side bays, three lights over the twin doors.
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '###########',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '####.#.####']
    return {'o': [outline, s.box(-20, -9.8, -7.2, .7), s.box(16.8, 26.4, -3, 12.4)], 'p': p, 'v': 78, 'g': mark}
