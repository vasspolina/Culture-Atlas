"""Museo de Arte de Ciudad Juarez (MACJ), Zona Pronaf, by Pedro Ramirez Vazquez, built 1963 for the PRONAF programme.

A round hall under a shell of concrete: a cone cut off at the top, leaning in from a wide eave over a recessed dark
stone base, and split from eave to rim on the south (the glass entrance) and on the north. It stands in a round pool.
On the east a low flat-roofed gallery bends round the pool for about a third of the circle and a short covered bridge
joins it to the hall.

Sources: the 1960s plan, model and photograph shown by Milenio (30 July 2026), Milenio's present-day photograph of the
south front, two Flickr photographs, Esri World Imagery and OpenStreetMap way 252706070, whose circle and arc the radii
follow. Measured from those: hall eave radius about 14.5 m, rim about 8 m, gallery between 23 and 30.5 m. No height is
published: the rim (12.5 m), eave (2.6 m) and gallery (4 m) are estimated against the door in the photographs.
The pool is water and is not drawn.

`along` is metres east of the hall's centre, `out` metres south of it.
"""
import math


def draw(h):
    s = h.site(90, 31.741551 - 38.4 / 111200, -106.454542 + 7.0 / 94670)
    part = h.part
    p = []
    turn = math.radians(3.6)      # the slit points this much west of south

    def half(side, r_in, r_out, gap):
        """Half of a ring, east (1) or west (-1) of the slit, which keeps one width."""
        a0, b0 = math.asin(gap / r_out), math.asin(gap / r_in)
        out = [a0 + (math.pi - 2 * a0) * i / 16 for i in range(17)]
        inn = [b0 + (math.pi - 2 * b0) * i / 12 for i in range(13)]
        pts = [(side * r_out * math.sin(t), r_out * math.cos(t)) for t in out]
        pts += [(side * r_in * math.sin(t), r_in * math.cos(t)) for t in reversed(inn)]
        c, n = math.cos(turn), math.sin(turn)
        return s.ring([(x * c - y * n, x * n + y * c) for x, y in pts])

    def turned(x0, x1, y0, y1):
        c, n = math.cos(turn), math.sin(turn)
        return s.ring([(x * c - y * n, x * n + y * c) for x, y in [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]])

    # The recessed stone base and the hall inside the shell, with its low domed ceiling.
    p.append(part(s.circle(0, 0, 11.8), 0, 2.6))
    p.append(part(s.circle(0, 0, 7.8), 2.6, 10.3, 1.0, 'dome'))
    # The shell, in two halves, in ten steps from the eave to the rim.
    z0, z1, n = 2.6, 12.5, 10
    for i in range(n):
        t = i / (n - 1)
        r = 14.5 - 6.2 * t ** 1.3
        for side in (1, -1):
            p.append(part(half(side, 7.4, r, 2.2), round(z0 + (z1 - z0) * i / n, 2), round(z0 + (z1 - z0) * (i + 1) / n, 2)))
    # The glass wall in each slit, under its lintel.
    p.append(part(turned(-2.2, 2.2, 7.0, 10.4), 0, 9.6))
    p.append(part(turned(-2.2, 2.2, -10.4, -7.0), 0, 9.6))
    # The curved gallery and the bridge to it. Bearings 23 to 145.
    p.append(part(s.arc(0, 0, 23.1, 30.5, 23 - 90, 145 - 90, 30), 0, 4.0))
    c, k = math.cos(math.radians(-17)), math.sin(math.radians(-17))
    bridge = s.ring([(a * c - o * k, a * k + o * c) for a, o in [(11.5, -2.7), (23.6, -2.7), (23.6, 2.7), (11.5, 2.7)]])
    p.append(part(bridge, 0, 3.6))
    return {
        'o': [s.circle(0, 0, 14.5), s.arc(0, 0, 23.1, 30.5, 23 - 90, 145 - 90, 30)],
        'p': p,
        'v': 3,
        'g': [
            '...#...#...',
            '..##...##..',
            '..##...##..',
            '.###.#.###.',
            '.###.#.###.',
            '.###.#.###.',
            '####.#.####',
            '####.#.####',
            '.....#.....',
            '.###.#.###.',
        ],
    }
