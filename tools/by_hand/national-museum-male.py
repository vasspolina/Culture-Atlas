"""National Museum, Sultan Park, Male (designed, built and paid for by China; opened July 2010).

White stone-faced blocks with a red tiled skirt round their flat roofs. The entrance is a notch on the park side, where a
round glass drum stands behind a tall white frame carried on two red columns; a higher square block to the south-west
carries a stepped red roof.

The outline is OpenStreetMap's (41 x 51 m) with the notch widened to 12 m, as three satellite pictures of different dates
show it; the square block, its red roof, the open beams over the notch and the rooflights are read from the same
pictures. Photographs seen: the entrance from the front (three) and from its left. Estimated: every height (blocks
14.6 m, frame 17 m, square block 18 m, red roof 23 m), from the doors and rows of panes in the drum, and the drum's radius.
The south, west and north sides were seen only from above.
`along` runs east (96.4 degrees), towards the park, `out` south.
"""


def draw(h):
    s = h.site(96.4, 4.177282, 73.510144)
    part, box = h.part, s.box
    p = []
    n0, n1, e = -11.4, 0.5, 14.5                                     # the notch: its two sides and its back
    north = [(-13.3, -14.1), (-8.5, -14.1), (-8.5, -19.1), (-3.5, -19.1), (-3.5, -26.3), (28.2, -26.3), (28.2, n0), (e, n0), (e, n1), (-13.3, n1)]
    inner = [(-11.3, -12.1), (-6.5, -12.1), (-6.5, -17.1), (-1.5, -17.1), (-1.5, -24.3), (26.2, -24.3), (26.2, n0 - 2), (e - 2, n0 - 2), (e - 2, n1), (-11.3, n1)]
    p.append(part(s.ring(north), 0, 13.2))
    p.append(part(s.ring(inner), 13.2, 14.6))
    p.append(part(box(14.2, 27.7, n1, 25.1), 0, 13.2))               # the south-east wing
    p.append(part(box(14.2, 25.7, n1 + 2, 23.1), 13.2, 14.6))
    for i in range(6):                                               # rooflights
        p.append(part(box(-7.6 + 2.5 * i, -6.4 + 2.5 * i, -5.5, -1.0), 14.6, 15.2))
    # The square block and its stepped red roof.
    p.append(part(box(-13.3, 14.2, n1, 25.1), 0, 17.2))
    for a0, a1, o0, o1 in ((-13.3, -12.3, n1, 25.1), (13.2, 14.2, n1, 25.1), (-12.3, 13.2, n1, n1 + 1), (-12.3, 13.2, 24.1, 25.1)):
        p.append(part(box(a0, a1, o0, o1), 17.2, 18.2))
    c, o = 1.4, 13.6
    quarter = [(10, 4.5), (8, 4.5), (8, 7.5), (5, 7.5), (5, 10.8)]
    ring = [(c + x, o + y) for x, y in quarter] + [(c - x, o + y) for x, y in reversed(quarter)] \
        + [(c - x, o - y) for x, y in quarter] + [(c + x, o - y) for x, y in reversed(quarter)]
    p.append(part(s.ring(ring), 17.2, 23.0, 4.0, 'pyramidal'))
    # The entrance: drum, columns, frame, open beams.
    m = (n0 + n1) / 2
    p.append(part(box(e, 29.5, n0, n1), 0, 0.7))
    p.append(part(s.circle(20.0, m, 4.7, 28), 0.7, 15.2))
    for y in (m - 4.1, m + 4.1):
        p.append(part(box(26.6, 28.6, y - 0.9, y + 0.9), 0.7, 2.2))
        p.append(part(s.circle(27.6, y, 0.55, 14), 2.2, 8.4))
        p.append(part(s.circle(27.6, y, 0.85, 14), 8.4, 9.2))
        p.append(part(box(26.5, 28.7, y - 1.4, y + 1.4), 9.2, 14.8))
        q = (n0 - 1.5, y + 1.4) if y < m else (y - 1.4, n1 + 1.5)
        p.append(part(box(26.5, 28.7, *q), 9.2, 11.0))
    p.append(part(box(26.5, 28.7, n0 - 1.5, n1 + 1.5), 14.8, 17.0))
    for y in (n0 - 1.5, n1):
        p.append(part(box(26.5, 28.7, y, y + 1.5), 11.0, 14.8))
    for i in range(4):
        y = n0 + 1.6 + 2.8 * i
        p.append(part(box(e, 26.5, y, y + 0.4), 15.4, 16.0))
    mark = ['###########',
            '#.........#',
            '###.###.###',
            '###.###.###',
            '#..#####..#',
            '.#.#####.#.',
            '.#.#.#.#.#.',
            '.#.#####.#.',
            '.#.#.#.#.#.',
            '###########']
    outline = [s.ring(north[:-1] + [(e, n1), (27.7, n1), (27.7, 25.1), (-13.3, 25.1)])]
    return {'o': outline, 'p': p, 'v': 295, 'g': mark}
