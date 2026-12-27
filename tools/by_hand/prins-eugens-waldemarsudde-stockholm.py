"""Prins Eugens Waldemarsudde, Djurgarden, Stockholm: the mansion (Ferdinand Boberg with Prince Eugen, begun 1903,
finished 1905) and the gallery beside it (Boberg, 1913).

The mansion: a plain yellow block of 26.5 by 20 m with a short northeast wing, under a steep dormered attic and a low
hipped copper roof with two great chimneys; on the entrance side, to the north, a bay with three arches below and the
round-headed window of the prince's studio above; at the southwest corner a one-storey room with a terrace on it. The
gallery: low white ranges with roofs of glass and a gabled portal on the garden, a square glazed lantern over its hall.

Sources: OpenStreetMap ways 104727642 (mansion) and 34838579 (gallery), outlines only; Flickr photographs 52117759680
(north front), 46751003774 (both from the water), 52189574173 and 17105068758 (the garden room and steps); an aerial view
(Esri World Imagery) for the roofs. Dates: waldemarsudde.se.
Added to OpenStreetMap: the full width of the studio bay, the garden room, the low link at the wing.

No height is published. Estimated from the photographs, scaled by the mapped widths: mansion eaves 9.6 m, attic 12.2 m,
ridge 15.4 m, studio gable 14.8 m, chimneys 17 m; gallery front 5 m, lantern 10.6 m (the gallery is the less certain).
The ground falls to the south; it is drawn level. The Old House, the oil mill and the pavilion on the shore, which also
belong to the estate, are not drawn.

`along` runs east, `out` runs south to the water, from the record's pin, 35 m west of the mansion's middle. The gallery
has its own frame: along its garden front (bearing 80.1) from the west end.
"""


def draw(h):
    s = h.site(90)
    part = h.part

    def attic(a0, a1, o0, o1, eave, mid, top):
        """Walls, a steep attic in three steps, and the low hipped roof on it."""
        r = [part(s.box(a0, a1, o0, o1), 0, eave)]
        n = 3
        for i in range(n):
            d = 0.35 + 0.4 * i
            r.append(part(s.box(a0 + d, a1 - d, o0 + d, o1 - d), eave + (mid - eave) * i / n, eave + (mid - eave) * (i + 1) / n))
        r.append(part(s.box(a0 + 1.3, a1 - 1.3, o0 + 1.3, o1 - 1.3), mid, top, top - mid, 'hipped'))
        return r

    p = attic(23.2, 49.5, -10.0, 10.0, 9.6, 12.2, 15.4)
    p += attic(47.0, 60.6, -14.8, -0.4, 9.6, 12.2, 14.2)
    # The studio bay on the entrance front: the wall with the three arches, the arched gable on it.
    p.append(part(s.box(29.5, 39.8, -11.5, -8), 0, 9.6))
    gable = part(s.box(30.3, 39.0, -11.2, -3.0), 9.6, 14.8, 2.6, 'round')
    gable[5] = 90
    p.append(gable)
    # The chimneys: the pair on the ridge, one by the studio, one on the wing.
    p += [part(s.box(32.2, 34.4, -0.8, 1.2), 12.2, 17.2), part(s.box(37.6, 39.8, -0.8, 1.2), 12.2, 17.2),
          part(s.box(28.4, 30.2, -7.4, -5.6), 12.2, 15.6), part(s.box(49.6, 52.4, -5.0, -3.0), 12.2, 15.8)]
    # The garden room at the southwest corner with the terrace on it, the steps beside it, the low link by the wing.
    p.append(part(s.box(21.6, 31.0, 3.5, 11.8), 0, 6.3))
    p.append(part(s.box(31.0, 36.5, 10.0, 12.6), 0, 1.4))
    p.append(part(s.box(49.5, 57.5, -0.4, 2.8), 0, 3.8))

    g = h.site(80.1, 59.3200674, 18.1145249)     # the west end of the gallery's garden front
    q = [
        part(g.box(0, 40.8, -7.0, 0), 0, 6.0, 1.0, 'gabled'),
        part(g.ring([(-5.3, -19.8), (7.5, -19.8), (7.5, -7.0), (0, -7.0), (0, -2.8), (-7.5, -2.8), (-7.5, -7.7), (-5.3, -7.6)]), 0, 5.4),
        part(g.box(0.7, 4.7, -13.9, -9.9), 5.4, 6.9, 1.5, 'pyramidal'),
        # The hall and its glazed lantern.
        part(g.box(7.5, 22.4, -19.7, -7.0), 0, 7.8, 2.0, 'hipped'),
        part(g.box(10.7, 19.2, -17.6, -9.1), 5.8, 10.6, 1.6, 'pyramidal'),
        part(g.box(22.4, 34.8, -15.0, -7.0), 0, 5.2),
        part(g.box(34.8, 40.8, -9.3, -7.0), 0, 5.0),
        # The gabled portal on the garden.
        part(g.box(13.4, 18.4, -3.0, 0.8), 0, 6.8, 1.4, 'gabled'),
    ]
    q[-1][5] = 80.1
    outline = s.ring([(21.6, 11.8), (21.6, 3.5), (23.2, 3.5), (23.2, -10.0), (29.5, -10.0), (29.5, -11.5), (39.8, -11.5),
                      (39.8, -10.0), (47.0, -10.0), (47.0, -14.8), (60.6, -14.8), (60.6, -0.4), (57.5, -0.4), (57.5, 2.8),
                      (49.5, 2.8), (49.5, 10.0), (36.5, 10.0), (36.5, 12.6), (31.0, 12.6), (31.0, 11.8)])
    gallery = g.ring([(0, 0), (40.8, 0), (40.8, -9.3), (34.8, -9.3), (34.8, -15.1), (22.4, -15.0), (22.4, -19.7), (-5.3, -19.8),
                      (-5.3, -7.6), (-7.5, -7.7), (-7.5, -2.8), (0, -2.8)])
    # Its mark: the mansion from the water, chimneys, hipped roof, dormers, two rows of windows.
    mark = ['...#...#...',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # From the water, a little east of south, as in the photograph.
    return {'o': [outline, gallery], 'p': p + q, 'v': 340, 'g': mark}
