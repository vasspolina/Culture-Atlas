"""Jeju National Museum, Iljudong-ro 17, Jeju (building work 1992 to 2000, opened 2001).

Low stone-faced halls under shallow curved metal roofs. A drum at the south-west corner joins two long vaulted wings; the
southern one is carried over the way in. Behind them a cross of four vaulted arms meets under a wide disc. A small round
glazed room stands to the north, and a later wing with its own drum to the east.
Plan: OpenStreetMap (relation 20364165) for the outline, the Esri picture for the roofs, moved 2.5 m west and 1 m north to fit
it. The eastern wing is newer than the Esri picture: its outline is mapped, its drum, blocks and roofs are placed from two
oblique aerial photographs on the museum's own site, so they are good to a few metres only. No height is published; all are
estimated from the tourist board's photograph of the entrance, one of the west side and the oblique pictures: the wings
about 9 m, the drum 13 m and its roof 16.5 m. The ground falls to the north and is taken as level.
Two storeys above ground and one below: Encyclopedia of Korean Culture. Dates: that and Wikipedia.
`along` runs east, `out` runs south.
"""


def draw(h):
    s = h.site(90, 33.51325, 126.54859)
    part = h.part
    p = []

    def add(ring, base, top, roof=0, shape='', across=0):
        p.append([[ring], base, top, roof, shape, None, across])

    def box(a0, a1, o0, o1):
        return s.box(a0 - 2.5, a1 - 2.5, o0 - 1, o1 - 1)

    def disc(a, o, r, base, top, rise, n=36):
        add(s.circle(a - 2.5, o - 1, r, n), base, top, rise, 'dome')

    # The corner drum with its square bays.
    p.append(part(s.circle(-23, 21, 12.8, 40), 0, 13))
    disc(-20.5, 22, 14.2, 13, 16.5, 3, 44)
    for a0, a1, o0, o1 in ((-35.6, -30, 16, 22), (-35.6, -29.5, 27.5, 33.5), (-29, -23, 31.5, 37), (-16, -9.8, 31, 37)):
        p.append(part(box(a0, a1, o0, o1), 0, 11.5))
    p.append(part(box(-35, -8, 16, 32), 0, 7))
    # The west wing: the hall, the end blocks, the vault with a rounded end and its small dome.
    p.append(part(box(-26.5, -13.8, -44, 12), 0, 9))
    p.append(part(box(-28, -25.4, -46.5, -9), 0, 7.6))
    for a0, a1 in ((-28, -25), (-15.4, -12.6)):
        p.append(part(box(a0, a1, -46.6, -42), 0, 9.8))
    add(box(-25.2, -14.6, -40.5, 12), 9, 11.4, 2.2, 'round')
    disc(-19.9, -40.5, 5.3, 9, 11.2, 2, 28)
    disc(-20, -25, 4.2, 10.4, 13, 1.8, 24)
    # The south wing, carried over the way in between piers.
    p.append(part(box(9.5, 43.5, 16.5, 31), 0, 9))
    p.append(part(box(-10, 9.5, 16.5, 31), 4.6, 9))
    for a in (-4.5, 1, 6):
        for o in (18, 29.5):
            p.append(part(box(a - 0.5, a + 0.5, o - 0.5, o + 0.5), 0, 4.6))
    add(box(-9, 35, 16, 29.5), 9, 11.6, 2.4, 'round')
    disc(35, 22.8, 6.8, 9, 11.4, 2.2, 28)
    # The cross: the low corner blocks, the arms with their vaults, the disc.
    p.append(part(box(5, 46.5, -44.5, -4.5), 0, 8))
    p.append(part(box(10.8, 42, -40.5, -10.5), 8, 9.4))
    for a0, a1, o0, o1 in ((17.8, 34.6, -57.5, -40), (17.8, 34.6, -12, 2), (-4, 12, -33.5, -17.5), (41, 58, -34, -17)):
        p.append(part(box(a0, a1, o0, o1), 0, 9.6))
    p.append(part(box(17.8, 34.6, 2, 17), 0, 7.6))
    add(box(20, 32.4, -50, -36), 9.6, 11.8, 2, 'round', 0)
    add(box(20, 32.4, -16, 0), 9.6, 11.8, 2, 'round', 0)
    add(box(2, 16, -31.5, -19.3), 9.6, 11.8, 2, 'round', 0)
    add(box(37, 51, -31.5, -19.3), 9.6, 11.8, 2, 'round', 0)
    for a, o in ((26.2, -50), (26.2, 0), (2, -25.4), (51, -25.4)):
        disc(a, o, 6.2, 9.6, 11.6, 1.8, 28)
    p.append(part(s.circle(24, -27, 11.2, 36), 9.4, 13.4))
    disc(26.5, -26, 13.4, 13.4, 16.8, 3, 44)
    # The round glazed room and its link.
    p.append(part(s.circle(-2.3, -58.8, 7.6, 32), 0, 4.4))
    disc(0.2, -57.8, 8.4, 4.4, 6.8, 2, 32)
    p.append(part(box(-5, 4.6, -51, -33), 0, 4))
    # The newer eastern wing: the drum at the south, the long block, the glazed block at the north, the link.
    p.append(part(s.box(47.5, 60, -13.6, 31.3), 0, 8))
    p.append(part(s.box(41, 47.5, 15.5, 30), 0, 8))
    p.append(part(s.box(60, 84, -13.6, 35), 0, 11))
    p.append(part(s.box(65.2, 84, -22, -13.6), 0, 11))
    p.append(part(s.box(65.2, 84, -35.8, -22), 0, 7))
    p.append(part(s.circle(71.5, 20, 12.6, 36), 11, 13))
    add(s.circle(71.5, 20, 13.6, 40), 13, 16, 2.6, 'dome')
    o = [[(-7.3, -51.8), (-10.3, -56.2), (-10.7, -58.9), (-8.8, -63.9), (-4.3, -66.7), (1.0, -66.3), (5.2, -62.5), (6.0, -57.0), (3.2, -52.2),
          (2.1, -44.5), (15.2, -44.5), (15.2, -57.6), (32.2, -57.7), (32.3, -45.2), (43.8, -45.2), (43.9, -35.1), (54.9, -35.2), (55.0, -17.1),
          (44.5, -17.1), (44.5, -3.1), (31.2, -3.1), (31.2, 14.3), (47.5, 14.2), (47.4, -13.6), (65.2, -13.7), (65.1, -35.8), (83.9, -35.9),
          (84.1, 35), (57.5, 35.1), (57.5, 31.3), (-12.1, 31.5), (-12.1, 36.4), (-33.7, 35.8), (-38.1, 32.3), (-37.7, 14.6), (-29.8, 9.8),
          (-30.5, -47.1), (-15.0, -47.3), (-14.8, -33.4), (-7.1, -33.5)]]
    mark = ['...........',
            '..#####....',
            '.#######...',
            '#########..',
            '.#######...',
            '.##########',
            '.##########',
            '.####...#.#',
            '.####...###']
    # From the forecourt in the south-west: the drum, the wing over the way in, the disc behind.
    return {'o': [s.ring(o[0])], 'p': p, 'v': 25, 'g': mark}
