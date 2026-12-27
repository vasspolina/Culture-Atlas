"""Agung Rai Museum of Art (ARMA), Pengosekan, Ubud: its two gallery buildings in the garden.

From photographs on Flickr (the stone porch, the two-storey orange building from the garden and close to) and Esri World
Imagery from above; the museum has two main buildings (travel guides). OpenStreetMap does not map either.
North, at the pin: a two-storey building shaped like a cross, a gabled arm on each side and a hipped roof over the
middle. Southwest: a tall single-storey hall under a wide hipped roof, a second roof raised over a band of windows, a
gabled wing on the west and the pillared porch, with its steps, on the east.
Plans are measured on the aerial view, which gives the eaves. No height is published: eaves 9.0 m and gables 12.2 m in
the north building, eaves 6.0 m, upper ridge 12.4 m and porch 7.9 m in the other, are scaled from the photographs, and the
top of the cross's middle (14.0 m) is a guess, since trees hide it. That the porch faces east is worked out from its
width against the roofs. Left out: the lower roofs beside the north building, the resort, stage and restaurants.
`along` runs east and `out` south, in metres from the pin.
"""


def draw(h):
    s = h.site(90)
    part = h.part
    p = []

    def X(u):       # the aerial view's grid to metres, east
        return round((u * 0.6375 - 300) * 0.24, 2)

    def Y(v):       # south
        return round(((v - 1313) * 0.6375 - 220) * 0.24, 2)

    def roofed(a0, a1, o0, o1, eave, top, shape, inset, across=0):
        """Walls set back under the eaves, and the roof."""
        i = inset
        p.append(part(s.box(a0 + i, a1 - i, o0 + i, o1 - i), 0, eave))
        q = part(s.box(a0, a1, o0, o1), eave - 0.3, top, round(top - eave, 2), shape)
        q[6] = across
        p.append(q)

    # The cross: the arms run in under the middle.
    cx0, cx1, cy0, cy1 = X(405), X(503), Y(1643), Y(1735)
    my, mx = (cy0 + cy1) / 2, (cx0 + cx1) / 2
    roofed(X(414), X(505), Y(1546), my, 9.0, 12.2, 'gabled', 1.3)
    roofed(X(415), X(514), my, Y(1820), 9.0, 12.2, 'gabled', 1.3, 1 if (Y(1820) - my) < X(514) - X(415) else 0)
    roofed(X(325), mx, Y(1636), Y(1732), 9.0, 12.2, 'gabled', 1.3, 1 if mx - X(325) < Y(1732) - Y(1636) else 0)
    roofed(mx, X(590), Y(1634), Y(1734), 9.0, 12.2, 'gabled', 1.3, 1 if X(590) - mx < Y(1734) - Y(1634) else 0)
    p.append(part(s.box(cx0, cx1, cy0, cy1), 9.0, 14.0, 3.2, 'pyramidal'))
    # The hall with the raised roof.
    m0, m1, n0, n1 = X(118), X(258), Y(1752), Y(1985)
    roofed(m0, m1, n0, n1, 6.0, 11.6, 'hipped', 1.4)
    r0, r1, q0, q1 = X(135), X(232), Y(1790), Y(1930)
    p.append(part(s.box(r0 + 1.2, r1 - 1.2, q0 + 1.2, q1 - 1.2), 6.0, 10.0))
    p.append(part(s.box(r0, r1, q0, q1), 9.9, 12.4, 2.3, 'hipped'))
    # Its west wing, and the porch on the east with its columns and steps.
    w0, w1 = X(50), X(140)
    roofed(w0, w1, Y(1828), Y(1950), 6.0, 8.8, 'gabled', 1.3, 1)
    c = Y(1874)
    x = m1 - 1.4
    p += [part(s.box(x, x + 5.0, c - 3.6, c + 3.6), 0, 1.3),
          part(s.box(x + 5.0, x + 6.2, c - 4.4, c + 4.4), 0, 0.9),
          part(s.box(x + 6.2, x + 7.4, c - 5.2, c + 5.2), 0, 0.45)]
    p += [part(s.box(x + 3.9, x + 4.6, c + d - 0.35, c + d + 0.35), 1.3, 5.6) for d in (-2.2, 2.2)]
    q = part(s.box(x - 1.0, x + 5.6, c - 4.4, c + 4.4), 5.1, 7.9, 2.6, 'gabled')
    q[6] = 1
    p.append(q)
    o = [s.ring([(X(414), Y(1546)), (X(505), Y(1546)), (X(505), Y(1634)), (X(590), Y(1634)), (X(590), Y(1734)),
                 (X(514), Y(1734)), (X(514), Y(1820)), (X(415), Y(1820)), (X(415), Y(1732)), (X(325), Y(1732)),
                 (X(325), Y(1636)), (X(414), Y(1636))]),
         s.ring([(m0, n0), (m1, n0), (m1, n1), (m0, n1), (m0, Y(1950)), (w0, Y(1950)), (w0, Y(1828)), (m0, Y(1828))])]
    # Its mark: the porch's gable on two columns, before the raised roof, over the steps.
    mark = ['..#######..',
            '.#########.',
            '.....#.....',
            '...#####...',
            '.#########.',
            '##.#...#.##',
            '...#...#...',
            '...#...#...',
            '..#######..',
            '.#########.',
            '###########']
    # The porch side of the hall, the cross to its right behind: the camera looks west, a little to the north.
    return {'o': o, 'p': p, 'v': 300, 'g': mark}
