"""Taxila Museum, Taxila (foundation stone 1918, opened 1928; the northern gallery added in 1998).

A low stone building of galleries lit by a band of high windows under hipped red-tiled roofs: a long range with the central
hall and its arched portal in the middle, and the northern gallery at right angles to it, round a garden. On the garden
side the hall has a flat-roofed front with a second arch and two stone chimneys.

Measured: the plan, from OpenStreetMap (way 1316985407), with the hall's extent, the garden front (21.5 m, not mapped) and
the roofs from Esri's aerial view, moved to fit it.
Estimated: heights, scaled from the straight-on photograph of the garden front: its parapet 5.3 m, eaves 7 m, ridge 9.6 m.
Seen: the west front (four views), the garden front, a long gallery wall and an aerial view. Dates: Wikipedia and other
published accounts of the museum.

`along` runs east (bearing 94) with the northern gallery, `out` runs south; the entrance front faces west, along = -4.
"""


def draw(h):
    s = h.site(93.97, 33.74622, 72.81894)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, to=None, across=0):
        p.append([[ring], base, top, rise, shape, to, across])

    # The northern gallery and the range that leads to the hall.
    p.append(part(box(-4, 49.2, -37.9, -29.1), 0, 6.9))
    roof(box(-5, 50.2, -38.9, -28.1), 6.9, 9.2, 2.2, 'hipped')
    p.append(part(box(-4, 3.8, -29.1, -23), 0, 6.9))
    roof(box(-5, 4.8, -34, -22), 6.9, 9.2, 2.2, 'gabled')
    # The central hall, a little higher.
    p.append(part(box(-4.4, 4.4, -23, 3.5), 0, 7.2))
    roof(box(-5.4, 5.4, -24, 4.5), 7.2, 9.7, 2.4, 'hipped')
    # The south gallery.
    p.append(part(box(-4, 8.1, 9.9, 19), 0, 6.9))
    p.append(part(box(-4, 3.8, 3.5, 9.9), 0, 6.9))
    roof(box(-5, 9.1, 8.9, 20), 6.9, 9.3, 2.3, 'hipped')
    roof(box(-5, 4.8, 2.5, 13), 6.9, 9.2, 2.2, 'gabled')
    # The gutter line below the high windows.
    p.append(part(box(-4.4, -4, -37.9, 19), 4.7, 5))
    p.append(part(box(-4, 49.2, -38.3, -37.9), 4.7, 5))

    def arch(a0, a1, o, w, z, back):
        """A portal in the wall running along `out`: two piers, a stepped arch, a low curved gable; a0..a1 is its depth."""
        d = w * .27
        p.append(part(box(a0, a1, o - w / 2, o - d), 0, z))
        p.append(part(box(a0, a1, o + d, o + w / 2), 0, z))
        p.append(part(box(a0, a1, o - d, o + d), z - 1.1, z))
        for q in (-1, 1):
            p.append(part(box(a0, a1, *sorted((o + q * d, o + q * d * .6))), z - 2, z - 1.1))
        p.append(part(box(*back, o - d, o + d), 0, z))
        p.append(part(box(a0, a1, o - w * .33, o + w * .33), z, z + .4))
        p.append(part(box(a0, a1, o - w * .17, o + w * .17), z + .4, z + .7))
    # The entrance portal on the west front, between buttresses.
    m = -9.7
    arch(-6.8, -5.4, m, 5, 5.4, (-5.4, -4))
    p.append(part(box(-5.4, -4, m - 2.5, m + 2.5), 0, 5))
    for o in (m - 3.4, m + 3.4):
        p.append(part(box(-6.2, -4, o - .9, o + .9), 0, 5))
    # The garden front: flat roof with a parapet, the second arch, the chimneys.
    for o0, o1 in ((-20.5, m - 2.5), (m + 2.5, 1.1)):
        p.append(part(box(4.4, 11, o0, o1), 0, 4.8))
        p.append(part(box(10.6, 11, o0, o1), 4.8, 5.3))
    p.append(part(box(4.4, 9.8, m - 2.5, m + 2.5), 0, 4.8))
    arch(9.8, 11.3, m, 5, 5.3, (8.8, 9.8))
    for o in (-19, -.4):
        p.append(part(box(5.4, 6.4, o - .5, o + .5), 4.8, 8.6))

    outline = s.ring([(-4, -37.9), (49.2, -37.9), (49.2, -29.1), (4, -29.1), (4.4, -20.5), (11, -20.5), (11, 1.1), (4.4, 1.1), (3.8, 9.9),
                      (8.1, 9.9), (8.1, 19), (-4, 19), (-4, m + 4.3), (-6.2, m + 4.3), (-6.8, m + 2.5), (-6.8, m - 2.5), (-6.2, m - 4.3),
                      (-4, m - 4.3)])
    # The entrance front: tiled roof, the band of windows, the arched portal in the wall.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '####...####',
            '###.###.###',
            '###.#.#.###',
            '###.#.#.###']
    return {'o': [outline], 'p': p, 'v': 65, 'g': mark}
