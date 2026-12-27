"""Izmir Painting and Sculpture Museum: its building in the Izmir Culture and Arts Factory, the former Alsancak tobacco
factory (restored and opened April 2023).

Two plain, thick-walled factory ranges set in an L, white with small arched windows, under red tiled gables whose end
walls stand up above the roof; a small ventilator sits on each ridge. A lower link joins them to the archaeology museum
on the west. The museum has the second largest building of the factory; its entrance is behind a tall red
perforated screen at the end of the lane beside the library.

Measured: the plan from OpenStreetMap (ways 182778344, which carries the museum's name, 182778357 and the link
1208432043); roofs and ventilators from Esri World Imagery. Estimated: the heights, scaled from the red entrance wall
and its door in a photograph of the lane: eaves 9.8 m, ridges about 13 m. That the northern range belongs to the museum
is inferred from its published 3,600 square metres, which the named range alone cannot hold. The library range that
adjoins on the south and the archaeology museum are left out.
Seen: the lane with the entrance, an oblique aerial view from the south-west, and from above; not the east side.

Points are metres east and north of 38.436056, 27.148087.
"""


def draw(h):
    s = h.site(0, 38.436056, 27.148087)       # along = north, out = east
    part = h.part
    p = []

    def ring(pts):
        return s.ring([(y, x) for x, y in pts])

    def between(q, t0, t1):                    # a slice of a four-cornered range, from its first side to its opposite
        (a, b, c, d) = q
        mix = lambda u, v, t: (u[0] + (v[0] - u[0]) * t, u[1] + (v[1] - u[1]) * t)
        return [mix(a, d, t0), mix(b, c, t0), mix(b, c, t1), mix(a, d, t1)]

    def gable(q):
        """An end wall that stands up above the roof, following the gable in steps."""
        (a, b, c, d) = q
        for k in range(5):
            u = k / 10
            r = [(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u), (b[0] + (a[0] - b[0]) * u, b[1] + (a[1] - b[1]) * u),
                 (c[0] + (d[0] - c[0]) * u, c[1] + (d[1] - c[1]) * u), (d[0] + (c[0] - d[0]) * u, d[1] + (c[1] - d[1]) * u)]
            p.append(part(ring(r), 0 if k == 0 else 9.8 + .64 * k, 10.4 + .64 * (k + 1)))

    # Corners run so that the first and third sides are the gable ends.
    north = [(32.7, -31.8), (31.7, -14.6), (61.1, -12.9), (62.1, -30.1)]
    south = [(31.7, -32.3), (50.9, -30.7), (52.5, -61), (33.8, -61.7)]
    for q in (north, south):
        p.append([[ring(q)], 0, 13, 3.2, 'gabled', None, 0])
    gable(between(north, 0, .025))
    gable(between(north, .975, 1))
    gable(between(south, 0, .025))
    gable(between(south, .975, 1))
    # The ventilators on the ridges.
    for x, y in ((40.3, -22.7), (42, -37.5)):
        p.append(part(ring([(x - 1.6, y - 1.6), (x + 1.6, y - 1.6), (x + 1.6, y + 1.6), (x - 1.6, y + 1.6)]), 11.8, 13.6))
        q = [(x - 2, y - 2), (x + 2, y - 2), (x + 2, y + 2), (x - 2, y + 2)]
        p.append([[ring(q)], 13.6, 14.3, .7, 'gabled', None, 0])
    # The link to the west, a little lower, and the red screen before the entrance.
    link = [(26.1, -31.5), (25.2, -15.9), (31.8, -15.5), (32.7, -31.1)]
    p.append([[ring(link)], 0, 11.6, 2.4, 'gabled', None, 1])
    p.append(part(ring([(31.3, -38.3), (31.8, -38.3), (31.7, -33.2), (31.2, -33.2)]), 0, 9.6))

    outline = ring([(25.2, -15.9), (61.1, -12.9), (62.1, -30.1), (50.9, -30.7), (52.5, -61), (33.8, -61.7), (31.7, -32.3),
                    (26.1, -31.5)])
    # The gabled end wall with its small windows and the tall entrance screen.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.##...##.#',
            '####...####',
            '#.##...##.#',
            '####...####',
            '####...####']
    return {'o': [outline], 'p': p, 'v': 40, 'g': mark}
