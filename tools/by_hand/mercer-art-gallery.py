"""Mercer Art Gallery, 31 Swan Road, Harrogate: the spa's former Promenade Room of 1806, a long single-storey hall under a hipped
slate roof, with a stone front to the street: a pedimented doorway between two steep slate-roofed pavilions.

Measured: the hall and its back wing follow OpenStreetMap (way 341185828); the map leaves out the south pavilion of the front, which
is drawn from the Environment Agency's open 1 m laser survey (first return, moved 3 m west and 1.3 m north onto the map), the aerial
and the photographs. Every roof level is from that survey, above the pavement of Swan Road (103.7 m above sea level); the ground
behind the hall lies about 2 m lower, so its back walls are taller than drawn.
From photographs, scaled on the measured front: the pediment (6.3 m wide, 8 m to its tip) and the flat tops of the two slate roofs.
Estimated: how far the doorway stands forward (0.6 m). The back was seen only from the air.
Left out: the balustrade, ironwork on the pavilion roofs, chimneys, columns against the wall, windows, and the houses to the south.

`along` runs from the street back through the hall (bearing 76.5), `out` runs south beside Swan Road, metres from h.site's point.
"""


def draw(h):
    s = h.site(76.5, 53.9943, -1.5468)
    part, box, ring = h.part, s.box, s.ring

    def roof(r, eave, top, shape, falls):
        q = part(r, eave, top, round(top - eave, 2), shape)
        q[5] = falls
        return q

    def pavilion(a, o, w, t, z0, z1):
        """A steep roof on four sides with a flat top."""
        lo = [(a - w, o - w), (a + w, o - w), (a + w, o + w), (a - w, o + w)]
        hi = [(a - t, o - t), (a + t, o - t), (a + t, o + t), (a - t, o + t)]
        q = [part(ring(hi), z0, z1)]
        for i, falls in enumerate((346.5, 76.5, 166.5, 256.5)):
            j = (i + 1) % 4
            q.append(roof(ring([lo[i], lo[j], hi[j], hi[i]]), z0, z1, 'skillion', falls))
        return q
    p = [
        part(box(-20.3, 13.1, -2.5, 8.2), 0, 7),                              # the hall
        roof(box(-20.3, 13.1, -2.5, 8.2), 7, 9.9, 'hipped', 166.5),
        part(box(-21.1, -20.3, -7.6, 13), 0, 6.3),                            # the front on Swan Road
        part(box(-20.3, -13.4, -7.6, -2.5), 0, 6.2),
        part(box(-20.3, -13.4, 8.2, 13), 0, 6.2),
        part(box(-21.7, -21.1, -.4, 5.9), 0, 6.3),                            # doorway and pediment
        roof(box(-21.8, -20.3, -.5, 6), 6.3, 8, 'gabled', 166.5),
        part(box(-13.4, -8.5, 9.6, 13), 0, 3.4),                              # low rooms behind
        part(box(7.7, 13.1, 8.2, 16.9), 0, 7),                                # back wing
        roof(box(7.7, 13.1, 8.2, 16.9), 7, 7.9, 'gabled', 76.5),
        roof(box(-2.3, 7.7, 8.2, 10), 0, 6.4, 'skillion', 166.5),             # lean-to beside it
        roof(box(-5, 7.7, 10, 14), 0, 5.6, 'skillion', 166.5),
    ]
    p[-2][3], p[-1][3] = .8, 1.9
    p += pavilion(-18.7, -5.4, 2.1, .95, 6.2, 11.1) + pavilion(-18.7, 11, 2.0, .95, 6.2, 11.1)
    outline = ring([(-21.1, -7.6), (-13.4, -7.6), (-13.4, -2.5), (13.1, -2.5), (13.1, 16.9), (7.7, 16.9), (7.7, 14), (-5, 14), (-5, 10), (-2.3, 10), (-2.3, 8.2),
                    (-13.4, 8.2), (-13.4, 9.6), (-8.5, 9.6), (-8.5, 13), (-21.1, 13), (-21.1, 5.9), (-21.7, 5.9), (-21.7, -.4), (-21.1, -.4)])
    # The front on Swan Road: two steep roofs, the pediment and the round-headed door and windows.
    mark = ['.#.......#.',
            '.#.......#.',
            '###..#..###',
            '###.###.###',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': [outline], 'p': p, 'v': 48, 'g': mark}
