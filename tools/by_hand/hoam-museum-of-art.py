"""Ho-Am Art Museum, Yongin: a tiled Korean roof around a flat middle, over a stone storey, with a taller pavilion on
three arches at the centre of the front.

The outline is OpenStreetMap's and agrees with the aerial picture, which gives the ridges, the flat middle and the
pavilion. The heights are estimates, scaled in a straight-on photograph against the 24 m width of the arcade: stone
storey 6 m, eaves 10 m, ridges 12.6 m, pavilion ridge 14.8 m, above the paved court. The back is not shown in a
photograph from the ground and is drawn like the sides. The plant on the flat roof, the small gables at the roof's
corners and the garden are left out.
`along` runs east (97 degrees) with the front; `out` runs south, to the garden.
"""


def draw(h):
    s = h.site(97, 37.294456802, 127.191563934)
    a0, a1, o0, o1 = -30.5, 36.1, -25.4, 6.1             # the eaves
    r0, r1, q0, q1 = -22.3, 28.5, -17, 1                 # the ridges
    i0, i1, j0, j1 = -18.5, 25, -13.2, -2.5              # the flat middle
    eave, top = 10, 12.6
    p = [h.part(s.box(a0 + .9, a1 - .9, o0 + .9, o1 - .9), 0, 6),
         h.part(s.box(a0 + 2.6, a1 - 2.6, o0 + 2.6, o1 - 2.6), 6, 9.4),
         h.part(s.box(a0, a1, o0, o1), 9.4, eave)]

    def slope(pts, falls):
        p.append([[s.ring(pts)], eave, top, round(top - eave, 2), 'skillion', falls % 360, 0])
    E = [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]
    R = [(r0, q0), (r1, q0), (r1, q1), (r0, q1)]
    I = [(i0, j0), (i1, j0), (i1, j1), (i0, j1)]
    for n, falls in enumerate((7, 97, 187, 277)):        # north, east, south, west
        k = (n + 1) % 4
        slope([E[n], E[k], R[k], R[n]], falls)
        slope([R[n], R[k], I[k], I[n]], falls + 180)
    # The pavilion: three arches, the balcony, the upper room and its roof
    c, b0, b1, f = 4.4, -7.5, 16.3, 14.2
    p.append(h.part(s.box(b0, b1, 5, 10.5), 0, 5.3))
    for z0, z1, w in ((0, 3.6, 2.3), (3.6, 4.6, 1.9), (4.6, 5.3, 1.1)):
        edges = [b0] + [c + 6.2 * n + d * w for n in (-1, 0, 1) for d in (-1, 1)] + [b1]
        for n in range(0, 8, 2):
            p.append(h.part(s.box(edges[n], edges[n + 1], 10.5, f), z0, z1))
    p += [h.part(s.box(b0, b1, 5, f), 5.3, 6),
          h.part(s.box(b0, b1, f - .3, f), 6, 7), h.part(s.box(b0, b0 + .3, 6, f), 6, 7), h.part(s.box(b1 - .3, b1, 6, f), 6, 7),
          h.part(s.box(-4.6, 13.4, 0, 10.8), 6, 10.6),
          h.part(s.box(-8.9, 17.7, -2, 13), 10.6, 11.2),
          h.part(s.box(-8.9, 17.7, -2, 13), 11.2, 14.8, 3.6, 'hipped'),
          h.part(s.box(b0, b1, f, 18), 0, .9)]
    for n in range(6):                                   # the two flights up to the balcony
        z = n + .9
        p.append(h.part(s.box(b0 - 11 + 11 * n / 6, b0 - 11 + 11 * (n + 1) / 6, 5.2, 7.4), 0, z))
        p.append(h.part(s.box(b1 + 11 - 11 * (n + 1) / 6, b1 + 11 - 11 * n / 6, 5.2, 7.4), 0, z))
    mark = ['...#####...',
            '..#######..',
            '.#########.',
            '...#.#.#...',
            '###########',
            '##.#####.##',
            '###########',
            '##.##.##.##',
            '##.##.##.##']
    o = [(a0, o0), (a1, o0), (a1, o1), (b1, o1), (b1, 18), (b0, 18), (b0, o1), (a0, o1)]
    return {'o': [s.ring(o)], 'p': p, 'v': 345, 'g': mark}
