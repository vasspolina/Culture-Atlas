"""Baksi Museum, Bayraktar village, Bayburt (designed 2004 by Sinan Genim, completed 2010, by Floornature): the main hall
on its hilltop, four metal-clad vaults side by side. Each is a lopsided arch, a long slope to the south and a steep round
back to the north, with half-round windows in the slope; the second from the west is the longest and tallest.

The plan is measured on Esri's satellite picture. That picture lies about 10 m east of OpenStreetMap's mapping of the
whole hilltop, so the plan is moved back by that much to stand with the mapped lanes and houses. OpenStreetMap's own
outline of the hall is crude and is not used. The arch comes from Cornucopia's photograph of the east gable; the heights
are estimates from three photographs, scaled by the widths. The low stone buildings round the lawn (store museum,
workshops, guest rooms) are separate and are left out.
`along` runs across the vaults, 75 degrees (west to east); `out` runs down the slope, 165 degrees (south-south-east).
"""


def draw(h):
    s = h.site(75, 40.385714, 40.566268)
    p = []
    # The arch: share of the length from the south end, share of the height.
    arch = [(0, .22), (.05, .29), (.45, .77), (.62, .94), (.76, 1), (.86, .9), (.94, .64), (1, .25)]
    # West to east: along from, to; north end, south end; ridge; windows.
    bays = [(-15.6, -5.7, -18.4, 11.0, 10.5, 3),
            (-5.7, 2.0, -23.2, 21.8, 15.5, 4),
            (2.0, 9.6, -20.6, 19.8, 13.2, 4),
            (9.6, 17.3, -17.6, 17.5, 10.8, 3)]
    for a0, a1, n, so, top, eyes in bays:
        L = so - n
        for (f0, h0), (f1, h1) in zip(arch, arch[1:]):
            lo, hi = sorted((h0 * top, h1 * top))
            q = h.part(s.box(a0, a1, so - f1 * L, so - f0 * L), 0, round(hi, 2), round(hi - lo, 2), 'skillion')
            q[5] = 165 if h1 > h0 else 345
            p.append(q)
        # The half-round windows, standing out of the slope one above another.
        m = (a0 + a1) / 2
        for i in range(eyes):
            f = .14 + .5 * i / (eyes - 1)
            for (f0, h0), (f1, h1) in zip(arch, arch[1:]):
                if f0 <= f < f1:
                    z = (h0 + (h1 - h0) * (f - f0) / (f1 - f0)) * top
            o = so - f * L
            p.append(h.part(s.box(m - .9, m + .9, o - 2.2, o), round(z - .3, 2), round(z + 1.1, 2), 0.7, 'round'))
    outline = [(-15.6, -18.4), (-5.7, -18.4), (-5.7, -23.2), (2.0, -23.2), (2.0, -20.6), (9.6, -20.6), (9.6, -17.6), (17.3, -17.6),
               (17.3, 17.5), (9.6, 17.5), (9.6, 19.8), (2.0, 19.8), (2.0, 21.8), (-5.7, 21.8), (-5.7, 11.0), (-15.6, 11.0)]
    # The lopsided arches stepping down one in front of another.
    mark = ['.....##....',
            '...##..#...',
            '..#..##.#..',
            '.#.##..##..',
            '#.#..##..#.',
            '##.##..#.#.',
            '#.#.....#.#',
            '##......#.#',
            '###########']
    return {'o': [s.ring(outline)], 'p': p, 'v': 305, 'g': mark}
