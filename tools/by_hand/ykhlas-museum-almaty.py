"""Ykhlas Museum of Folk Musical Instruments, Panfilov Park, Almaty (A. P. Zenkov, 1908; the Officers' House until 1980).

A long one-storey timber house with a higher hall behind, a projecting wing at each end, and in the middle a tower with a
steep roof, an open lantern and a spire, over a gabled porch.

The plan is OpenStreetMap's outline and parts (46.6 x 23 m; the tower 6.3 m wide, the hall 28.7 x 13.4 m), whose heights
(4, 6 and 12 m) are rounded and leave out the roofs. Photographs seen: the west front from the left and from the right;
the satellite picture shows the hipped roof of the hall. Estimated from the photographs: eaves 4.9 m, hall 6.4 m and
ridge 9 m, tower wall 8.6 m, spire 17 m. The back was not seen from the ground.
`along` runs south (174.6 degrees), `out` west, towards the square and the visitor.
"""


def draw(h):
    b = 174.6
    s = h.site(b, 43.259425, 76.956857)
    part, box = h.part, s.box
    p = []

    def lean(a0, a1, o0, o1, base, top, roof, way):
        q = part(box(a0, a1, o0, o1), base, top, roof, 'skillion')
        q[5] = (b + way) % 360
        p.append(q)

    p.append(part(box(-18.7, 10.0, -13.4, 1.3), 0, 9.0, 2.6, 'hipped'))        # the hall
    # The end wings, with a small steep gable on each front.
    for a0, a1, c in ((-27.6, -15.9, -21.7), (7.6, 19.0, 13.3)):
        n0, n1 = (a0, -18.7) if a0 < 0 else (10.0, a1)
        p.append(part(box(n0, n1, -12.1, 1.3), 0, 6.4, 1.5, 'hipped'))
        p.append(part(box(a0, a1, 1.3, 11.1), 0, 6.6, 1.7, 'hipped'))
        p.append(part(box(c - 1.3, c + 1.3, 7.9, 11.3), 4.9, 8.4, 3.0, 'gabled'))
    # The rooms in front of the hall, either side of the tower.
    lean(-15.9, -7.7, 1.3, 8.0, 0, 5.8, 0.9, 90)
    lean(-1.4, 7.6, 1.3, 8.0, 0, 5.8, 0.9, 90)
    # The tower: walls, steep roof with a dormer on three sides, lantern, spire.
    c, o = -4.55, 5.2
    p.append(part(box(-7.7, -1.4, 1.3, 8.1), 0, 8.6))
    p.append(part(box(-8.1, -1.0, 1.6, 8.5), 8.6, 8.85))
    for i, r in enumerate((3.3, 2.75, 2.2, 1.7)):
        p.append(part(box(c - r, c + r, o - r, o + r), 8.85 + 0.8 * i, 9.65 + 0.8 * i))
    p.append(part(box(c - 0.6, c + 0.6, o, o + 3.0), 9.4, 11.4, 0.9, 'gabled'))
    for x in (-1, 1):
        q = sorted((c, c + x * 3.0))
        p.append(part(box(q[0], q[1], o - 0.6, o + 0.6), 9.4, 11.4, 0.9, 'gabled'))
    p.append(part(box(c - 1.3, c + 1.3, o - 1.3, o + 1.3), 12.05, 12.5))
    p.append(part(box(c - 0.7, c + 0.7, o - 0.7, o + 0.7), 12.5, 13.5))
    for x in (-1.05, 1.05):
        for y in (-1.05, 1.05):
            p.append(part(box(c + x - 0.15, c + x + 0.15, o + y - 0.15, o + y + 0.15), 12.5, 13.5))
    p.append(part(box(c - 1.8, c + 1.8, o - 1.8, o + 1.8), 13.5, 17.0, 3.3, 'pyramidal'))
    # The porch on two posts, its gable to the front, and the steps to both sides.
    p.append(part(box(c - 2.6, c + 2.6, 8.0, 11.6), 0, 1.1))
    for x in (-2.3, 2.3):
        p.append(part(box(c + x - 0.2, c + x + 0.2, 11.0, 11.4), 1.1, 4.4))
    p.append(part(box(c - 3.0, c + 3.0, 5.8, 12.0), 4.4, 6.9, 2.3, 'gabled'))
    for x in (-1, 1):
        for i in range(3):
            q = sorted((c + x * (2.6 + 0.8 * i), c + x * (3.4 + 0.8 * i)))
            p.append(part(box(q[0], q[1], 9.2, 11.6), 0, 0.85 - 0.27 * i))
    mark = ['.....#.....',
            '....###....',
            '....#.#....',
            '....###....',
            '...#####...',
            '...#####...',
            '...#...#...',
            '#..#.#.#..#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    outline = [s.ring([(-27.6, -12.1), (-18.7, -12.1), (-18.7, -13.4), (10.0, -13.4), (10.0, -12.1), (19.0, -12.1), (19.0, 11.1), (7.6, 11.1),
                       (7.6, 8.0), (-1.4, 8.0), (-1.4, 11.6), (-7.7, 11.6), (-7.7, 8.0), (-15.9, 8.0), (-15.9, 11.1), (-27.6, 11.1)])]
    return {'o': outline, 'p': p, 'v': 60, 'g': mark}
