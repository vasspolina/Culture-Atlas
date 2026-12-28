"""Questacon, the National Science and Technology Centre, King Edward Terrace, Canberra (opened 23 November 1988).

White tiled blocks stand at the four corners of a square plan, joined by two glazed vaults. In the middle rises a white drum
with an open ring of piers at its top; the spiral ramp to the galleries runs round it. A waving wall of glass closes the entrance side,
between the corner blocks, with a round shaft beside it and a vaulted porch on four piers in front.
Architects: Lawrence Nield and Partners (Questacon's own history; Canberra Medallion 1989). A gift shared with Japan for the Bicentenary.
Plan: OpenStreetMap (way 27630963), which lies at the foot of the walls; the drum, vaults and porch from the Esri picture,
moved for the lean of the roofs. No height is published: all are estimated by fitting a camera to the photograph of the
entrance front (Wikimedia Commons), to within about 2 m: blocks 15.5 m, glass hall 14 m, drum 25 m, shaft 21.5 m, porch 8.3 m.
The hips on the block roofs are too shallow to draw. The roof strip behind the shaft (12 m) is a guess.
`along` runs south-east (bearing 126) to the entrance front, `out` runs south-west.
"""
import math

FRONT = [(28.2, 13.3), (22.8, 13.3), (22.7, 8.9), (22.1, 6.6), (20.9, 4.6), (19.7, 2.3), (18.8, -0.1), (18.2, -2.7), (18, -5), (18.4, -7.4),
         (19.3, -10.2), (19.9, -12.2), (20, -14.3), (19.7, -16.5), (19.4, -17.4)]
BACK = [(6.2, -31.1), (4.4, -32.5), (2.6, -33.5), (0.5, -34.5), (-2, -34.7), (-4.6, -34.1), (-6.9, -32.8), (-8.7, -30.5), (-11.2, -25.4), (-12.3, -23.8),
        (-14.3, -22.3), (-16.1, -20.5), (-17.1, -18.1), (-17.3, -16.3)]
NORTH = [(28.3, -21.9), (28.3, -45.6), (4.5, -45.7), (4.8, -42.2), (5.6, -38.7), (6.8, -35.2), (8, -33)]


def draw(h):
    s = h.site(126, -35.29845, 149.13135)
    part, box = h.part, s.box
    p = []
    # The four corner blocks.
    p.append(part(box(7, 28.2, 13.3, 36.9), 0, 15.5))
    p.append(part(box(-24.7, -3.3, 13.9, 36.9), 0, 15.5))
    p.append(part(box(-24.8, -1, -16.3, 5.4), 0, 15.5))
    p.append(part(s.ring(NORTH + [(12, -28), (17, -21.9)]), 0, 15.5))
    # The hall behind the waving glass, and the lower strip between it and the northern block.
    p.append(part(s.ring(FRONT[1:] + [(18.6, -19.2), (15.5, -23.5), (11, -27.6)] + BACK + [(-1, -16.3), (-1, 13.3)]), 0, 14))
    p.append(part(s.ring([(19.4, -17.4), (22.6, -18.5), (23, -21.9), (17, -21.9), (12, -28), (8, -33), (6.2, -31.1), (11, -27.6), (15.5, -23.5), (18.6, -19.2)]), 0, 12))
    # The two glazed vaults, west and south, crossing towards the drum.
    p.append(part(box(-29.2, -4, 5.4, 13.9), 0, 15, 3.4, 'round'))
    p.append(part(box(-3.3, 7, 15, 41.8), 0, 15, 3.4, 'round'))
    # The drum: its wall, the walkway round it, and the open ring of piers on top.
    p.append(part(s.circle(1.8, 10, 8.4, 40), 0, 22))
    p.append(part(s.arc(1.8, 10, 8.4, 9.8, 0, 180, 20), 21.4, 21.8))
    p.append(part(s.arc(1.8, 10, 8.4, 9.8, 180, 360, 20), 21.4, 21.8))
    for i in range(16):
        d = i * 22.5
        p.append(part(s.arc(1.8, 10, 7.6, 8.4, d - 3.5, d + 3.5, 2), 22, 24.2))
    p.append(part(s.arc(1.8, 10, 7.6, 8.4, 0, 180, 20), 24.2, 25))
    p.append(part(s.arc(1.8, 10, 7.6, 8.4, 180, 360, 20), 24.2, 25))
    # The round shaft, the terrace before the glass and the porch.
    p.append(part(s.circle(24, -19, 1.7, 24), 0, 21.5))
    p.append(part(s.ring([(26, 13.3)] + FRONT[1:] + [(22, -20.8), (26, -20.8)]), 0, 1.2))
    p.append(part(s.circle(20.6, -8.5, 2.4, 20), 1.2, 4.4))
    for a in (29.2, 34.2):
        for o in (-6.6, -1.4):
            p.append(part(box(a - 0.55, a + 0.55, o - 0.55, o + 0.55), 0, 6.7))
    n, w, r = 8, 4.6, 1.7
    for i in range(n):
        a0, a1 = -w + 2 * w * i / n, -w + 2 * w * (i + 1) / n
        z = 6.5 + r * (1 - (((a0 + a1) / 2) / w) ** 2)
        p.append(part(box(31.7 + a0, 31.7 + a1, -8.2, 0.2), round(z - 0.35, 2), round(z + 0.05, 2)))
    o = [s.ring(FRONT + [(22, -18.3), (23.5, -17.2), (25.2, -18), (25.4, -19.6), (24.6, -20.6), (23, -20.8), (23, -21.9)] + NORTH + BACK
                + [(-24.8, -16.3), (-24.8, 5.1), (-29.2, 5.1), (-29.2, 15.5), (-24.7, 15.5), (-24.7, 36.9), (-3.3, 36.9), (-3.3, 41.8), (7, 41.8), (7, 36.9), (28.2, 36.9)])]
    mark = ['...#####...',
            '...#.#.#...',
            '...#####.#.',
            '...#####.#.',
            '####.....##',
            '###########',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###########']
    # The entrance front from the east, where the drum stands clear above the glass.
    return {'o': o, 'p': p, 'v': 264, 'g': mark}
