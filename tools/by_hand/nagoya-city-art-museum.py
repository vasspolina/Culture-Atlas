"""Nagoya City Art Museum: a grey tiled body with glass gables on its spine and a tall open frame running to the entrance.

By the city's building department with Kisho Kurokawa's office; finished July 1987, opened 22 April 1988 (the museum's
building sheet, whose floor plans were used too). The outline is OpenStreetMap's. The city's 3D model (Project PLATEAU)
gives the highest point, 17.3 m, taken here as the glass gables on the spine. Estimated from photographs of the entrance
side and of the south end over the pond, and the satellite picture: the tiled walls (12.8 m), the south lift tower and link, the
frame (level with the walls, five bays, one beam halfway up), the open porch where the frame meets the building, the
glass pyramid over the hall and the small north porch. The sunken garden, the slanting beam on the south terrace, the
signs and the sculptures are left out.
`along` runs east (86.5 degrees) across the building; `out` runs south, away from the entrance.
"""


def draw(h):
    s = h.site(86.5, 35.163842, 136.901022)
    top = 12.8
    # The wing that meets the frame stands at a slant; f(t, w): t north along it, w across it, from its outer corner.
    f = lambda t, w: (-31 - 0.423 * t + 0.906 * w, -25.3 - 0.906 * t - 0.423 * w)
    q = lambda t0, t1, w0, w1: s.ring([f(t0, w0), f(t1, w0), f(t1, w1), f(t0, w1)])
    body = [f(-6.5, 0), (-23.0, -8.4), (-25.1, -7), (-17.8, 7.4), (-16.2, 6.4), (-16.3, 19.9), (-6.5, 19.5), (-6.3, 22.9), (1.4, 22.4),
            (5.9, 21.2), (13.7, 22.1), (14.1, 18.2), (17.8, 18.1), (17.8, -1.4), (19.4, -2.2), (17.3, -15.4), (17.1, -21.7), (15.6, -26.5),
            (10.2, -27), (10, -43), (-4.8, -42.5), (-4.7, -29.8), (-5.9, -30.6), (-7.9, -28.1), (-9.6, -23.9), (-12.1, -21.7), (-15, -20.9), f(-6.5, 12.1)]
    p = [
        h.part(s.ring(body), 0, top),
        # The open porch: a deep roof on two corner piers.
        h.part(q(-6.5, 0, 0, 12.1), 9.6, top),
        h.part(q(-1.4, 0, 0, 1.4), 0, 9.6),
        h.part(q(-1.4, 0, 10.7, 12.1), 0, 9.6),
        # The spine: glass gables, the pyramid turned over the hall, the link and lift tower on the south.
        h.part(s.box(0.6, 4.6, -10, 20.5), top, 16.6, 3.8, 'gabled'),
        h.part(s.box(0.4, 4.2, -42.4, -28), top, 16.4, 3.6, 'gabled'),
        h.part(s.ring([(-4.2, -20.5), (2.8, -24.5), (6.6, -17.6), (-0.3, -13.8)]), top, 16, 3.2, 'pyramidal'),
        h.part(s.ring([(1.4, 21.4), (5.9, 21.4), (6.4, 42.2), (1.9, 42.2)]), 0, 17.3, 5, 'gabled'),
        # The north porch.
        h.part(s.box(0.4, 4.4, -48.8, -42.4), 4.6, 7.2, 2, 'gabled'),
    ]
    p += [h.part(s.box(a, a + 0.6, o, o + 0.6), 0, 4.6) for a in (0.5, 3.7) for o in (-48.7, -45.6)]
    # The frame: five bays of piers, long beams at two levels, a cross beam at each pair of piers.
    L, n = 26, 5
    for w in (0, 4.0):
        p += [h.part(q(L * i / n - 1, L * i / n, w, w + 1), 0, top) for i in range(1, n + 1)]
        for z in (6, top - 1):
            p.append(h.part(q(0, L, w, w + 1), z, z + 1))
    p += [h.part(q(L * i / n - 1, L * i / n, 1, 4), z, z + 1) for i in range(1, n + 1) for z in (6, top - 1)]
    o = s.ring(body[1:12] + body[12:27] + [f(-6.5, 12.1), f(0, 12.1), f(0, 5), f(L, 5), f(L, 0)])
    mark = ['.......####',
            '.......#..#',
            '..#....####',
            '.###...#..#',
            '#######...#',
            '###########',
            '####.#.#..#',
            '####.#.#..#',
            '####.#.#..#']
    return {'o': [o], 'p': p, 'v': 150, 'g': mark}
