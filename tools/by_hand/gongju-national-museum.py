"""Gongju National Museum, at its Ungjin-dong site (finished 31 October 2003, opened 14 May 2004).

A two-storey stone building on a forecourt cut into a wooded hill: a long gallery bar runs north-east, its front wall
higher than the roof behind and opened at the far end between tall piers; a second bar crosses its south-west end and comes
forward to the court, the door in the angle between them. Plan: OpenStreetMap's outline, which the Esri aerial agrees with to
1 or 2 m; the roofs are from the aerial. Seen from the forecourt in two photographs (Wikimedia Commons). No height is
published: the front wall 11 m, the crossing bar 10 m and the roofs behind 9.5 m are estimates off the photographs against
the visitor cabin in front and the two storeys. The six piers are
counted, their spacing worked out from the photograph's perspective. The back was seen
only from above. The museum's separate regional store, 90 m to the north-east, is left out.
`along` runs north-east (bearing 45) from the pin, `out` runs south-east, away from the court.
"""


def draw(h):
    s = h.site(45, 36.465481, 127.112161)
    p = []

    def add(ring, base, top, roof=0, shape=''):
        p.append(h.part(ring, base, top, roof, shape))

    # The long bar: the high front strip, open between piers at its far end, and the lower roof behind.
    add(s.box(5.3, 44, -16.2, -4), 0, 11)
    add(s.box(44, 77, -12.2, -4), 0, 11)
    for k in range(6):
        a = 48 + 5.5 * k
        add(s.box(a, a + 1.5, -16.2, -12.2), 0, 8.4)
    add(s.box(44, 77, -16.2, -12.2), 8.4, 11)
    add(s.box(5.3, 77, -4, 16.9), 0, 9.5)
    add(s.box(77, 86.7, -5.2, -2.3), 0, 3.5)
    add(s.box(1.9, 19.1, 15.4, 24.8), 0, 6)
    # The crossing bar: the wing on the court, the middle and the wing behind.
    add(s.box(-43.6, -11.4, -39.7, -2.1), 0, 10)
    add(s.box(-34.8, 5.3, -4, 15.3), 0, 10)
    add(s.box(-23.8, -9, 15.2, 23.4), 0, 9)
    add(s.box(-44.2, -9, 23.4, 42.4), 0, 9)
    add(s.box(-44.2, -38.5, 18.1, 23.4), 0, 9)
    # The door in the angle, under a lower roof, and its steps.
    add(s.box(-11.4, 5.3, -10, -4), 0, 7)
    add(s.box(-11.4, 5.3, -16.5, -10), 4.6, 5.4)
    add(s.box(-11.4, 5.3, -16.5, -10), 0, 0.8)
    add(s.box(-11.4, 5.3, -18.5, -16.5), 0, 0.4)
    o = [(5.3, -16.2), (77, -16.2), (77, -5.2), (86.7, -5.2), (86.7, -2.3), (77, -2.3), (77, 16.9), (19.1, 17), (19.1, 24.8), (1.9, 24.8),
         (1.9, 15.4), (-9, 15.4), (-9, 42.4), (-44.2, 42.4), (-44.2, 18.1), (-38.5, 18.1), (-38.5, 23.4), (-23.8, 23.4), (-23.8, 15.3),
         (-34.8, 15.3), (-34.8, -2.1), (-43.6, -2.1), (-43.6, -39.7), (-11.4, -39.7), (-11.4, -16.5), (5.3, -16.5)]
    # From the court: the piers on the left, the long wall, the wing that comes forward on the right.
    mark = ['.......####',
            '###########',
            '###########',
            '#.#.#######',
            '#.#.###..##',
            '#.#.###..##',
            '#.#.###..##',
            '###########']
    return {'o': [s.ring(o)], 'p': p, 'v': 120, 'g': mark}
