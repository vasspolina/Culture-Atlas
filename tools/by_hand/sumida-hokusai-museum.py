"""The Sumida Hokusai Museum, at the south end of Midoricho Park.

One block of flat aluminium walls cut from top and bottom by wedges: on the park side a narrow one that rises from the ground and
a wide one that falls from the roof, on the west and south more of the same, so that the block reads as four or five leaning
volumes. Architect (published): Kazuyo Sejima. The wedges are drawn in steps of about 3 m.
Plan: the published second-floor plan and the section through the park side (arqa.com, Pinterest copies), set on the aerial of the
Geospatial Information Authority, whose roof is 34 by 26 m. Measured: main roof 20.5 m, highest point about 21.4 m (Sumida's
PLATEAU city model, 2025). Off the section and photographs: the high middle part 21.6 m, the north-west part 19 m, where each
wedge begins and ends. Estimated: the south-west tower 19.5 m, how deep the wedges go at each height. Left out: the plant inside
the parapets, the aerial mast, the flagpoles. All four sides were seen.
`along` runs almost east (bearing 86) from a point in the building, `out` runs south.
"""


def draw(h):
    s = h.site(86, 35.6963, 139.80048)
    p = []

    def mix(z, *pts):
        """Straight between (height, value) pairs."""
        for (z0, x0), (z1, x1) in zip(pts, pts[1:]):
            if z <= z1:
                return x0 + (x1 - x0) * max(0, (z - z0) / (z1 - z0))
        return pts[-1][1]

    def north(z, a0, a1):
        """The park wall from a0 (east) to a1 (west) with its two wedges."""
        r = [(a0, -15.5)]
        if z < 11.6 and a0 > 2.1 > a1:
            t = 1 - z / 11.6
            r += [(2.1 + 1.8 * t, -15.5), (2.1, -15.5 + 14 * t), (2.1 - 2.5 * t, -15.5)]
        if z > 8 and a0 > -7 > a1:
            t = min(1, (z - 8) / 12)
            r += [(-7 + 2.2 * t, -15.5), (-6.4 + .8 * t, -15.5 + 8.5 * t), (-7 - 2.8 * t, -15.5)]
        return r + [(a1, -15.5)]

    def west(z):
        r = []
        if z < 14:
            t = 1 - z / 14
            r += [(-14.9, -8.2 - 2.8 * t), (-14.9 + 6.5 * t, -8.6), (-14.9, -8.2)]
        r += [(-14.9, -2.9)]
        if z < 13:
            t = 1 - z / 13
            r += [(-9 - 2.4 * t, -2.8), (-8.7, -2.8 - 4.5 * t), (-9 + 2 * t, -2.5)]
        return r + [(-.2, -1)]

    def south(z):
        """The tower, the wedges between it and the main block, the main block's south wall."""
        r = [(-6.5, .1), (-6.5, 10.1), (mix(z, (0, 2), (10, 2), (20, -.9)), 9.7), (2.2, 5.2)]
        return r + [(mix(z, (0, 4.8), (10, 2.5), (20, 2.5)), 8.7)]

    def east(z):
        n = mix(z, (0, 17.4), (9.6, 18.4), (20.5, 17.4))
        r = [(n + mix(z, (0, 0), (9.6, 0), (20.5, 1.3)), 8.7)]
        if z < 11:
            t = 1 - z / 11
            return r + [(n, -6.5 + 3 * t), (n - 14 * t, -6.8), (n, -6.8 - 2 * t)]
        return r + [(r[0][0], -5), (n, -5.2)]

    cuts = [0, 3, 6, 9, 12, 15, 18]
    for z0, z1 in zip(cuts, cuts[1:]):
        z = (z0 + z1) / 2
        e = east(z)
        p.append(h.part(s.ring(north(z, e[-1][0], -14.9) + west(z) + south(z) + e), z0, z1))
    # The top of each volume, on its own level.
    z = 19
    e = east(z)
    p.append(h.part(s.ring([(e[-1][0], -15.5), (2.3, -15.5), (2.3, 5.2), (2.5, 8.7)] + e), 18, 20.5))
    p.append(h.part(s.ring([(2.3, -15.5), (-5, -15.5), (-5.7, -7.8), (-9.4, -8.4), (-14.9, -8.4), (-14.9, -2.9), (-.2, -1), (2.3, -.6)]), 18, 21.6))
    p.append(h.part(s.ring([(-9.6, -15.5), (-14.9, -15.5), (-14.9, -8.4), (-6.2, -8.4)]), 18, 19))
    p.append(h.part(s.ring([(2.3, -.6), (-.2, -1), (-6.5, .1), (-6.5, 10.1), (-.6, 9.7), (2.3, 5.2)]), 18, 19.5))
    o = [(17.8, -15.5), (-14.9, -15.5), (-14.9, -2.9), (-.2, -1), (-6.5, .1), (-6.5, 10.1), (2, 9.7), (2.2, 8.7), (18.4, 8.7), (18.4, -5)]
    # The park side: the wedge from the ground, the wedge from the roof.
    mark = ['.....###...',
            '########..#',
            '########.##',
            '########.##',
            '########.##',
            '#####.##.##',
            '#####.#####',
            '####..#####',
            '####...####',
            '###....####']
    return {'o': [s.ring(o)], 'p': p, 'v': 168, 'g': mark}
