"""Museum Amersfoort (until lately Museum Flehite), Amersfoort: three late medieval houses built on the line of the first
town wall, with the stepped gables of the wing dated 1892 on its front and the lower wings toward the canal, the Westsingel.

Sources: OpenStreetMap and 3DBAG (the Dutch cadastre's outline with roof planes measured from the air, building
0307100000344887); Wikimedia Commons photographs of the canal side and of the Breestraat; Esri's aerial view. The museum's
history page says the three houses on the Breestraat were bought in 1889, 1958 and 1974.
Measured (3DBAG): the plan and the roofs: ridges at 17.3, 15.3 and 14.9 m over the three houses, 13.3 m over the wing with
the great gable, 7.2 and 8.8 m over the two low wings, and all the eaves. Read off square-on photographs, scaled by the
measured widths: the steps of the two gables and their finials (16.5 and 8.7 m). Estimated: the chimneys and the dormer.
`along` runs up the canal to the north-east (bearing 40); `out` runs from the canal toward the Breestraat.
"""


def draw(h):
    s = h.site(40)
    part = h.part
    p = []

    def roofed(pts, eave, top):
        p.append(part(s.ring(pts), 0, top, round(top - eave, 2), 'gabled'))
    roofed([(-25.4, 13.9), (-26.4, 5.9), (-8.8, 3.1), (-8.2, 10.7), (-17.8, 12.5)], 10.9, 17.3)   # the south-west house
    roofed([(-8.2, 10.7), (-8.8, 3.0), (10.3, 1.4), (9.7, 9.6)], 10.0, 15.3)                      # the middle house
    roofed([(9.7, 9.6), (10.3, 1.4), (24.1, 3.4), (23.0, 11.8)], 9.1, 14.9)                       # the north-east house
    end = [(24.1, 3.4), (29.3, 4.0), (27.4, 12.5), (23.0, 11.8)]                                  # and its hipped end
    p.append(part(s.ring(end), 0, 9.1))
    for i in range(6):
        c = (i + 0.5) / 6
        r = [(a + (24.0 - a) * c, o + (7.7 - o) * c) for a, o in end]
        p.append(part(s.ring(r), round(9.1 + 5.8 * i / 6, 2), round(9.1 + 5.8 * (i + 1) / 6, 2)))
    roofed([(2.7, -7.2), (10.5, -7.0), (10.1, 4.0), (2.4, 3.6)], 7.6, 13.3)                       # the wing of 1892
    roofed([(-9.9, -7.2), (-5.5, -7.6), (-4.6, 2.6), (-8.9, 3.0)], 3.9, 7.2)                      # the low wing beside it
    roofed([(24.0, 0.8), (26.1, -8.9), (29.2, -8.7), (31.3, -5.4), (29.6, 2.4)], 5.2, 8.8)        # the wing by the bridge
    p.append(part(s.ring([(24.4, 3.4), (24.5, 0.8), (29.6, 2.4), (29.3, 4.0)]), 0, 6.4))
    p.append(part(s.ring([(-1.2, 2.8), (-1.3, -0.4), (2.6, -0.8), (2.6, 2.8)]), 0, 5.0))          # the porch between them

    def gable(mid, o, steps):
        for half, lo, hi in steps:
            p.append(part(s.box(mid - half, mid + half, o, o + 0.7), lo, hi))
    gable(6.55, -7.8, [(4.0, 0, 7.6), (3.3, 7.6, 10.0), (2.55, 10.0, 11.3), (1.8, 11.3, 12.5), (1.05, 12.5, 13.6),
                       (0.45, 13.6, 14.9), (0.25, 14.9, 16.5)])
    gable(-7.7, -8.0, [(2.25, 0, 4.4), (1.85, 4.4, 5.1), (1.45, 5.1, 5.8), (1.0, 5.8, 6.6), (0.6, 6.6, 7.7), (0.25, 7.7, 8.7)])
    p.append(part(s.box(-9.0, -7.8, 6.4, 7.8), 14.5, 18.4))                                       # chimneys
    p.append(part(s.box(10.0, 11.0, 5.3, 6.5), 14.0, 16.2))
    p.append(part(s.box(16.6, 18.4, 3.6, 6.4), 9.4, 12.0))                                        # the dormer over the canal
    o = [(-25.4, 13.9), (-26.4, 5.9), (-8.8, 3.1), (-9.9, -8.0), (-5.5, -8.0), (-4.5, 3.0), (-1.2, 2.8), (-1.3, -0.4),
         (2.5, -0.8), (2.6, -7.8), (10.5, -7.8), (10.2, 1.4), (24.1, 3.4), (24.0, 0.8), (26.1, -8.9), (29.2, -8.7),
         (31.3, -5.4), (29.3, 4.0), (27.4, 12.5), (9.7, 9.6), (-8.2, 10.7), (-17.8, 12.5)]
    mark = ['.....#.....',
            '.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '.#.##.##.#.',
            '.#.##.##.#.',
            '.#########.',
            '.#.##.##.#.',
            '.#########.']
    return {'o': [s.ring(o)], 'p': p, 'v': 130, 'g': mark}
