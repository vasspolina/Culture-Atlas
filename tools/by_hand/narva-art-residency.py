"""Narva Art Residency (NART), Joala 18: a red brick villa with stepped gables, built in the 1890s for the technical
director of the Kreenholm mill; the residency's own history names Paul Alisch as its architect.

A long two-storey house over a cellar, its ridge running north to south between stepped gables, a stepped cross gable on
the east side and another on the west, and lower rooms round the west cross wing.

Measured: the outline from OpenStreetMap; the ridges, gables and lower roofs from the Estonian Land Board's orthophoto,
and their heights from its 1 m height-above-ground layer (ridge 16, eaves 13 to 14, west rooms 8 to 10 m). Seen in
photographs: the south gable and the east side (NART, today and in old views). Known from above only: the west side.
Estimated: the steps of the gables and how far they rise over the roof, about 1 m.

`along` runs from west to east, `out` from north to south; the point 0, 0 lies at the middle of the house's west part.
"""


def draw(h):
    s = h.site(93.9, 59.36135, 28.1946)
    part = h.part

    def stepped(at, lo, hi, base, top, n, across):
        """A stepped gable wall 0.7 m thick, from lo to hi, its steps rising from base to top in the middle."""
        out = []
        mid, half = (lo + hi) / 2, (hi - lo) / 2
        for i in range(n):
            w = half * (1 - i / n) + 0.1
            z0, z1 = (0 if i == 0 else base + (top - base) * i / n), base + (top - base) * (i + 1) / n
            ring = s.box(mid - w, mid + w, at, at + 0.7) if across else s.box(at, at + 0.7, mid - w, mid + w)
            out.append(part(ring, z0, round(z1, 2)))
        return out

    p = [
        # The long house, and its slightly narrower north end.
        part(s.box(-0.6, 9.7, -9.4, 18.0), 0, 16.3, 2.9, 'gabled'),
        part(s.box(0.0, 9.1, -16.6, -9.4), 0, 15.4, 2.6, 'gabled'),
        # The west cross wing and the rooms on either side of it.
        part(s.box(-7.4, 4.5, 0.4, 7.0), 0, 15.3, 2.4, 'gabled'),
        [[s.box(-6.8, 0.0, -6.4, 0.6)], 0, 13.7, 3.0, 'skillion', 3.9, 0],
        part(s.box(-13.4, -7.0, -5.8, 0.8), 0, 8.0),
        part(s.box(-14.2, -7.0, 0.8, 6.6), 0, 10.0),
        part(s.box(-13.6, -5.0, 6.6, 13.4), 0, 9.6, 2.4, 'hipped'),
        part(s.box(-5.0, -0.6, 7.0, 14.6), 0, 9.0),
        # The east cross gable's roof, as high as the main ridge.
        part(s.box(4.0, 9.9, 1.0, 7.4), 13.0, 16.0, 2.6, 'pyramidal'),
        # Chimneys.
        part(s.box(-7.0, -5.6, -3.2, -0.8), 0, 14.6),
        part(s.box(-1.0, -0.1, 8.2, 9.8), 13.0, 16.4),
        part(s.box(-10.7, -9.3, 0.8, 1.9), 10.0, 11.4),
    ]
    p += stepped(17.6, -0.7, 9.8, 13.9, 17.4, 6, True)
    p += stepped(-9.9, -0.7, 9.8, 13.9, 17.2, 5, True)
    p += stepped(9.5, 0.9, 7.5, 13.4, 17.0, 5, False)
    p += stepped(-8.0, 0.3, 7.1, 12.9, 16.0, 5, False)
    outline = s.ring([(0.0, -16.6), (9.1, -16.6), (9.1, -9.9), (9.8, -9.9), (9.8, 0.9), (10.2, 0.9), (10.2, 7.5), (9.8, 7.5), (9.8, 18.3),
                      (-0.7, 18.3), (-0.7, 14.6), (-5.0, 14.6), (-5.0, 13.4), (-13.6, 13.4), (-13.6, 6.6), (-14.2, 6.6), (-14.2, 0.8),
                      (-13.4, 0.8), (-13.4, -5.8), (-6.8, -5.8), (-6.8, -6.4), (-0.7, -6.4), (-0.7, -9.9), (0.0, -9.9)])
    # Its mark: the south gable, stepped, with its paired windows and the wide one below.
    mark = ['....###....',
            '...#####...',
            '..##.#.##..',
            '.###.#.###.',
            '###########',
            '###.###.###',
            '###.###.###',
            '###########',
            '###.....###',
            '###.....###',
            '###########']
    # From the street corner south-east of it, looking north-west.
    return {'o': [outline], 'p': p, 'v': 325, 'g': mark}
