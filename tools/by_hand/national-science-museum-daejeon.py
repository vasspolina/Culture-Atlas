"""National Science Museum, Daejeon.

A campus round a paved square. On its west side two metal-clad halls with round stair turrets at their corners, the science
and technology hall (north) and the natural history hall (south), stand either side of a passage roofed by a great open
barrel vault. North of them the white ball of the planetarium and the big plain box of a later hall; south the
administration wing; and across the square the creativity hall, a low block with a round drum on its corner.
Plans: OpenStreetMap's outlines, with the turrets, the glazed roof and the vault read off the Esri aerial (3 to 6 m off the
map here, and moved to fit it). Seen: the halls from the square, and the whole from a tower to the east (Wikimedia
Commons). No height is published; all are estimates off those photographs: halls 13 m, turrets 15.5, vault 15, ball 22,
the plain box 20 (the least certain), creativity hall 14 and its drum 16.5. Left out: the lattice on the drum, the rockets,
signs, canopies, the maglev station, and the camp and plant halls, which were seen only from above.
`along` runs east to the square (bearing 100) from the pin, `out` runs south.
"""
import math


def draw(h):
    s = h.site(100, 36.376155, 127.375071)
    p = []

    def add(ring, base, top, roof=0, shape=''):
        p.append(h.part(ring, base, top, roof, shape))

    def turrets(pts):
        for a, o in pts:
            add(s.circle(a, o, 2.6, 12), 0, 15.5)

    # The science and technology hall: the block, the glazed roof over its middle, the turrets.
    add(s.box(-22, 50.2, -52.6, 20.5), 0, 13)
    add(s.box(-6, 28.5, -52.6, -38), 13, 14.5)
    add(s.box(-6, 28.5, -37, -2.5), 13, 18, 3.5, 'hipped')
    turrets([(a, o) for a in (-19.5, -5.5, 28) for o in (-3, 11.5)] + [(42, 11.5), (-19.5, -43), (-5.5, -36.5), (28, -36.5), (42, -36), (28, -51), (-5.5, -51)])
    # The vault between the halls, open at both ends.
    n, c, r = 12, 35, 14.2
    for i in range(n):
        t0, t1 = math.pi * i / n, math.pi * (i + 1) / n
        z = sorted((r * math.sin(t0), r * math.sin(t1)))
        add(s.box(-26, 45, *sorted((c - r * math.cos(t0), c - r * math.cos(t1)))), round(max(0, z[0] - .2), 2), round(z[1] + .6, 2))
    # The natural history hall, and its rear block on the slope.
    add(s.ring([(-15.4, 49.4), (51, 49.4), (51, 117.7), (28, 117.7), (28, 67), (-15.4, 67)]), 0, 13)
    add(s.box(-0.6, 28, 63, 101.2), 0, 14.5)
    add(s.box(-17.2, 4.5, 95.8, 114.8), 0, 13)
    turrets([(-14, 51.5), (-3, 51.5), (30, 51.5), (44, 51.5), (30, 66), (44, 66), (30, 99.5), (30, 113), (44, 113), (-15, 98.5), (-2, 98.5), (-15, 112), (-2, 112)])
    # The administration wing.
    add(s.box(51, 78.4, 98, 161.5), 0, 12)
    add(s.box(78.4, 99, 96.5, 117), 0, 12)
    add(s.box(78.4, 98.3, 145.2, 161.5), 0, 12)
    # The planetarium's ball, the vaulted corridor before it, the plain box.
    for i in range(11):
        z = 2 * i
        add(s.circle(19.3, -86, math.sqrt(max(15 ** 2 - (z + 1 - 7) ** 2, 4)), 24), z, z + 2)
    add(s.box(-1, 5.5, -95, -76), 0, 5)
    add(s.box(-14, 25, -70.5, -60.5), 0, 7.5, 4, 'round')
    add(s.box(-5, 0, -60.5, -52.6), 0, 5)
    add(s.box(-92, -51.5, -107, -55.4), 0, 20)
    # The creativity hall: the block with its slanted end, and the drum, wider at the top.
    hall = [(144.3, 60.4), (205.6, 62.9), (220.9, 81.6), (218.2, 91.9), (144.8, 88.6)]
    add(s.ring(hall), 0, 14)
    for rr, z0, z1 in ((11, 0, 5), (11.7, 5, 10), (12.5, 10, 16.5)):
        add(s.circle(172, 63, rr, 28), z0, z1)
    out = [s.box(-22, 50.2, -52.6, 20.5), s.box(-26, 45, 20.8, 49.2),
           s.ring([(-15.4, 49.4), (51, 49.4), (51, 98), (99, 96.5), (99, 117), (78.4, 117), (78.4, 145.2), (98.3, 145.2), (98.3, 161.5), (51, 161.5),
                   (51, 117.7), (28, 117.7), (28, 101.2), (4.5, 101.2), (4.5, 114.8), (-17.2, 114.8), (-17.2, 95.8), (-0.6, 95.8), (-0.6, 67), (-15.4, 67)]),
           s.circle(19.3, -86, 15), s.box(-14, 25, -70.5, -60.5), s.box(-92, -51.5, -107, -55.4), s.ring(hall), s.circle(172, 63, 12.5)]
    # From the square: the vault between the two halls with their turrets.
    mark = ['.....#.....',
            '#.#.###.#.#',
            '####...####',
            '###.....###',
            '###.....###',
            '###.....###',
            '###.....###']
    return {'o': out, 'p': p, 'v': 280, 'g': mark}
