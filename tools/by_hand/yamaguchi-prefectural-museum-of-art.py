"""Yamaguchi Prefectural Museum of Art, Kameyama-cho, Yamaguchi (Kito Azusa, 1979).

Plain brick blocks in a row along a wooded park. The long entrance block stands on eight flat arches along its east front,
with a set-back glazed lobby behind them, and is glass on the garden side; two gallery blocks follow to the south, with a brick
tower at their corner, and a further block closes each end, joined on by a glass-roofed strip.
Architect and date: artscape's review of 2021. The plan is OpenStreetMap's and agrees with the aerials of GSI and Esri. The
two end blocks are mapped there as separate buildings without a name; they are drawn because the glass roofs tie them to the
rest. No height is published: 10 m for the entrance block is worked out from its arches in three photographs of the east front,
15 m for the tower from its size beside its neighbours in the photograph over the pond and from its shadow. The other
heights are judged from shadows. The steps below the arches lead down to a lower forecourt and are left out, as
are the roof lights, seen only from straight above.
`along` runs east, `out` runs south.
"""


def draw(h):
    s = h.site(90, 34.1795, 131.474)
    p = []

    def add(ring, base, top, roof=0, shape=''):
        p.append(h.part(ring, base, top, roof, shape))

    # The entrance block: the set-back lobby, the piers with a flat arch between each two, and the brick wall above them.
    n0, n1 = -64.5, -18.0
    add(s.box(40.2, 60.6, n0, n1), 0, 3.5)
    add(s.box(40.2, 63.7, n0, n1), 3.5, 10)
    step = (n1 - n0 - 1.6) / 8
    for i in range(9):
        o = n0 + i * step
        add(s.box(62.1, 63.7, o, o + 1.6), 0, 3.5)
        if i < 8:
            add(s.box(62.1, 63.7, o + 1.6, o + 2.5), 3.0, 3.5)
            add(s.box(62.1, 63.7, o + step - 0.9, o + step), 3.0, 3.5)
    # The low link and the first gallery block.
    add(s.box(41.5, 59.7, -18, -11.4), 0, 6)
    add(s.ring([(30, -11.4), (59.7, -11.4), (59.7, 22.1), (31.8, 22.1), (31.8, -5.8), (30, -5.8)]), 0, 10)
    # The tower, and the second gallery block.
    add(s.box(44.5, 57.6, 22.1, 32.8), 0, 15)
    add(s.ring([(17.4, 12.9), (31.8, 12.9), (31.8, 22.1), (44.5, 22.1), (44.5, 32.8), (52.5, 32.8), (52.5, 44.9), (17.4, 44.9)]), 0, 9)
    # The south end block and its glazed strip.
    add(s.box(22, 50, 44.9, 49), 0, 10)
    add(s.box(20.4, 50.6, 49, 62.4), 0, 9.5)
    # The north end block and its glazed strip.
    add(s.box(40.5, 58, -68.4, -64.5), 0, 7)
    add(s.ring([(32.9, -87.5), (39.1, -87.5), (39.1, -98.5), (51.9, -98.5), (51.9, -87.5), (58.6, -87.5), (58.6, -68.4), (32.9, -68.4)]), 0, 9)
    o = [s.ring([(32.9, -87.5), (39.1, -87.5), (39.1, -98.5), (51.9, -98.5), (51.9, -87.5), (58.6, -87.5), (58.6, -64.5), (63.7, -64.5),
                 (63.7, -18), (59.7, -18), (59.7, 22.1), (57.6, 22.1), (57.6, 32.8), (52.5, 32.8), (52.5, 49), (50.6, 49), (50.6, 62.4),
                 (20.4, 62.4), (20.4, 44.9), (17.4, 44.9), (17.4, 12.9), (31.8, 12.9), (31.8, -5.8), (30, -5.8), (30, -11.4), (41.5, -11.4),
                 (41.5, -18), (40.2, -18), (40.2, -68.4), (32.9, -68.4)])]
    mark = ['##.........',
            '##.........',
            '###########',
            '###########',
            '###########',
            '#.##.##.##.',
            '#..#..#..#.',
            '#..#..#..#.']
    # From the forecourt to the north-east.
    return {'o': o, 'p': p, 'v': 245, 'g': mark}
