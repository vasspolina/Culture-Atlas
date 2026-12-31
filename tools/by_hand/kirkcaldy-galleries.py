"""Kirkcaldy Galleries, War Memorial Gardens, Kirkcaldy: museum, art gallery and library of one trust (OnFife).

By J. S. Mackay, 1925, the library wing by Heiton and Mackay, 1928; roof overhauled 2012-13. A long, plain stone front of two
storeys with two small columned porches and a low hipped roof behind its parapet; behind it a second, shorter range on the
west, a block of top-lit galleries with cut corners, and a flat-roofed wing on the north-east.
Measured: all levels and the plan of the walls (Scottish Government 50 cm lidar, phase 5, above the drive in front, 29.9 m
above sea), which agrees with the Esri aerial: parapet 10.4 m, ridge 12.0, west range 9.5 and 10.9, galleries 8.0 at
their parapet and 8.2 at the roof lights, north-east wing 7.7. OpenStreetMap's outline lies 1 to 2 m outside the walls at
both ends of the front and draws the galleries' block too long; its position is right.
Seen: the front and both its ends, in photographs. The back is known from the aerial and the survey only.
Read off the photographs: the porches (4 m wide, about 5 m to the top); the eastern one is in the survey, the western one is set
as far from the middle. A guess: the roof light on the low link.
Left out: flagpoles, lettering, cornices, windows, the ramps and forecourt walls, the pavilion in the garden.

`along` runs north-east with the front and `out` south-east to the gardens, in metres.
"""


def draw(h):
    b = 39.5
    s = h.site(b, 56.1123, -3.166)
    part = h.part

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', falls=None):    # falls: bearing the roof falls towards
        q = part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = falls
        return q

    p = [
        # The front range and its roof.
        box(-27.6, 27.6, 1.8, 12.4, 0, 10.4),
        box(-27.2, 27.2, 2.4, 11.8, 10.4, 12.0, 1.6, 'hipped'),
        # The west range behind it, and the lower end beside it.
        box(-29.4, -1.6, -4.6, 1.8, 0, 9.5),
        box(-29.0, -2.0, -4.2, 2.4, 9.5, 10.9, 1.4, 'hipped'),
        box(-32.6, -29.4, -3.6, 4.8, 0, 8.0),
        # The low link.
        box(-1.6, 4.0, -7.0, 1.8, 0, 5.9), box(-2.2, 4.0, -8.4, -7.0, 0, 5.0),
        box(-.6, 2.8, -6.0, .6, 5.9, 6.7, .8, 'hipped'),
    ]
    # The galleries: walls with cut corners, a parapet, three roof lights.
    wall = [(4.0, 1.8), (4.0, -8.8), (6.4, -11.4), (24.0, -11.4), (26.0, -9.2), (26.0, 1.8)]
    inner = [(4.6, 1.8), (4.6, -8.5), (6.7, -10.8), (23.7, -10.8), (25.4, -8.9), (25.4, 1.8)]
    p.append(part(s.ring(wall), 0, 6.3))
    p += [part(s.ring([wall[i], wall[i + 1], inner[i + 1], inner[i]]), 6.3, 8.0) for i in range(5)]
    p += [box(a - 2.7, a + 2.7, -9.6, -2.8, 6.3, 8.2, 1.5, 'hipped') for a in (8.2, 15.3, 22.1)]
    # The north-east wing and its bow.
    p += [box(26.0, 37.0, -8.5, 4.5, 0, 7.8), part(s.circle(36.9, .8, 1.9, 24), 0, 7.8)]
    # The two porches: columns and the slab they carry.
    for a in (-16.0, 16.0):
        p += [box(a - 2.0, a + 2.0, 12.4, 13.7, 4.3, 5.1), box(a - 2.0, a + 2.0, 12.4, 13.7, 0, .9)]
        p += [part(s.circle(a + d, 13.3, .25, 10), .9, 4.3) for d in (-1.6, 1.6)]
    outline = [(-27.6, 12.4), (-27.6, 4.8), (-32.6, 4.8), (-32.6, -3.6), (-29.4, -3.6), (-29.4, -4.6), (-2.2, -4.6),
               (-2.2, -8.4), (4.0, -8.4), (6.4, -11.4), (24.0, -11.4), (26.0, -9.2), (26.0, -8.5), (37.0, -8.5),
               (37.0, -1.0), (38.8, .8), (37.0, 2.6), (37.0, 4.5), (27.6, 4.5), (27.6, 12.4), (18.0, 12.4), (18.0, 13.7),
               (14.0, 13.7), (14.0, 12.4), (-14.0, 12.4), (-14.0, 13.7), (-18.0, 13.7), (-18.0, 12.4)]
    mark = ['...........',
            '...........',
            '.#########.',
            '###########',
            '###########',
            '##.#####.##',
            '#.#.#.#.#.#',
            '##.#####.##',
            '#...#.#...#',
            '#.#.#.#.#.#',
            '...........']
    # From the War Memorial Gardens.
    return {'o': [s.ring(outline)], 'p': p, 'v': 320, 'g': mark}
