"""Vejen Kunstmuseum: the brick museum of 1924 with its two eight-sided halls under glass caps, the exhibition hall and glass
link opened in July 2022, and the former town library of 1940, now part of the museum (the museum's own page on the extension).

Measured: the plan, OpenStreetMap's two outlines, which already show the new hall. Read off photographs against mapped widths,
within about half a metre: the west front (vejenkunstmuseum.dk, seen square on) gives eaves 3.7 m, ridges 8.3 m, octagon eaves
4.1 m, foot of the glass 9.5 m, its top 11.7 m, the arched porch 5.5 m; the architects' view from the north (apmollerfonde.dk) gives
the new hall 5.3 and 9.6 m, the glass gable 7.6 m, the library 5.2 and 9.9 m. Estimated: the small entrance wing at the southern
end and the passage between hall and octagon. The south octagon is taken to be as high as the north one. The fountain, small
dormers, roof lights, chimneys, and the wall pattern of the new hall are left out.
`along` runs east by south (bearing 103.3), `out` south by west, towards Lindegade.
"""
import math


def draw(h):
    B = 103.3
    s = h.site(B, 55.47714, 9.13985)
    p = []

    def plane(pts, base, top, drop, a, o):
        q = h.part(s.ring(pts), base, top, drop, 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)

    def ridge(a0, a1, o0, o1, base, eave, top):
        """A roofed wing with its ridge along `out`."""
        m = (a0 + a1) / 2
        plane([(a0, o0), (m, o0), (m, o1), (a0, o1)], base, top, top - eave, -1, 0)
        plane([(m, o0), (a1, o0), (a1, o1), (m, o1)], base, top, top - eave, 1, 0)

    def octagon(pts):
        ca, co = sum(q[0] for q in pts) / 8, sum(q[1] for q in pts) / 8
        k = .42
        inner = [(ca + (a - ca) * k, co + (o - co) * k) for a, o in pts]
        p.append(h.part(s.ring(pts), 0, 4.1))
        for i in range(8):
            j = (i + 1) % 8
            (a0, o0), (a1, o1) = pts[i], pts[j]
            na, no = o1 - o0, a0 - a1
            if na * (a0 - ca) + no * (o0 - co) < 0:
                na, no = -na, -no
            plane([pts[i], pts[j], inner[j], inner[i]], 4.1, 9.5, 5.4, na, no)
        p.append(h.part(s.ring(inner), 4.1, 11.7, 2.2, 'pyramidal'))
    # 1924: north wing with a half-hipped end, the octagon behind the porch, the link and the south octagon.
    p.append(h.part(s.box(.5, 9.5, -39, -21.5), 0, 8.3, 4.6, 'half-hipped'))
    ridge(.45, 9.55, -21.5, 2.5, 0, 3.7, 8.3)
    octagon([(-3, -18.8), (.4, -14.9), (9.5, -14.6), (12.8, -18.4), (12.8, -24.3), (9.5, -28.1), (.5, -28.3), (-3, -23.8)])
    octagon([(-2, 5.5), (-1.9, .3), (.4, -3.5), (9.6, -3.7), (12.4, -.4), (12.4, 5.1), (8.9, 9), (1.2, 9)])
    ridge(1.2, 8.9, 8.6, 11.9, 0, 3, 5.6)
    # The arched porch.
    c = -21.3
    p.append(h.part(s.box(-4, -1, c - 2.5, c + 2.5), 0, 3.8))
    for z0, z1 in ((3.8, 4.2), (4.2, 4.6), (4.6, 5), (5, 5.3), (5.3, 5.5)):
        w = 2.5 * math.sqrt(1 - ((z0 + z1) / 2 - 3.8) ** 2 / 1.75 ** 2)
        p.append(h.part(s.box(-4, .8, c - w, c + w), z0, z1))
    # 2022: the hall, the passage to the octagon, and the glass gable between hall and library.
    p.append(h.part(s.box(-26.9, -4.2, -2.7, 10.1), 0, 9.6, 4.3, 'hipped'))
    p.append(h.part(s.box(-4.2, -1.5, .3, 5.4), 0, 3.6))
    p.append(h.part(s.box(-32.1, -26.9, -1, 8.8), 0, 4.8))
    ridge(-31.1, -27.5, -1.8, 10.1, 0, 5.1, 7.6)
    # 1940: the library, with the raised roof light on its north slope.
    p.append(h.part(s.box(-55.4, -32.2, -2.6, 10.4), 0, 9.9, 4.7, 'hipped'))
    p.append(h.part(s.box(-48.5, -38, .2, 3.6), 7, 9.9))
    o = [(-2, 5.5), (-4.2, 5.5), (-4.2, 10.1), (-31.1, 10.1), (-32.2, 8.8), (-32.2, 10.4), (-55.4, 10.4), (-55.4, -2.6), (-32.1, -2.6), (-31.1, -1.8), (-26.9, -1.8), (-26.9, -2.7), (-4.2, -2.7),
         (-4.2, .3), (-1.9, .3), (.4, -3.5), (.4, -14.9), (-3, -18.8), (-4, -18.8), (-4, -23.8), (-3, -23.8), (.5, -28.3), (.5, -39), (9.5, -39), (9.5, -28.1), (12.8, -24.3), (12.8, -18.4),
         (9.5, -14.6), (9.6, -3.7), (12.4, -.4), (12.4, 5.1), (8.9, 9), (8.9, 11.9), (1.2, 11.9), (1.2, 9)]
    mark = ['.....#.....',
            '....#.#....',
            '...#####...',
            '..#######..',
            '###########',
            '####...####',
            '###.###.###',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###.#.#.###']
    # From the square, looking east-south-east at the porch, with the new hall on the right.
    return {'o': [s.ring(o)], 'p': p, 'v': 128, 'g': mark}
