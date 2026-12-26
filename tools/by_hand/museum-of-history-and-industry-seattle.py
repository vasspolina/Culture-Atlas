"""Museum of History & Industry (MOHAI), Seattle, in the former Naval Reserve Armory of 1942 on Lake Union, 860 Terry
Avenue North.

Plan: OpenStreetMap's outline and parts (ways 25985380 and 411792915 to 411792917; the date is there too), which an
aerial photograph (Esri World Imagery) agrees with once the lean of the high roof is taken off. OpenStreetMap's heights
(7 m and 14.5 m) are too low against the photographs. These are estimated from the west front seen level (flickr
6007318181) and the south front ("Naval Reserve Armory 2517.jpg", Wikimedia Commons), scaled by the mapped 61 m and
45 m: the parapet 9.8 m, the hall's eaves 13 m, its ridge 17.3 m, the blue towers 20 m; the lookout on the lake side,
14.4 m, from flickr 8078441323.

The frame is true north: `along` is metres east of the site's point, `out` metres south of it.
"""


def draw(h):
    s = h.site(90, 47.6275, -122.3367)
    part = h.part

    def box(e0, e1, n0, n1):
        return s.box(e0, e1, -n1, -n0)

    def ring(*pts):
        return s.ring([(e, -n) for e, n in pts])

    # The two-storey block, with a base course and a parapet band standing a little proud.
    p = [part(box(-16.4, 28.8, -21.0, 40.2), 0, 8.7),
         part(box(-16.8, 29.2, -21.4, 40.6), 8.7, 9.8),
         part(box(-16.7, 29.1, -21.3, 40.5), 0, 1.1)]
    # The entrance on the west: two piers and the lintel over a deep porch.
    p += [part(box(-17.8, -16.4, 3.6, 7.6), 0, 10.3),
          part(box(-17.8, -16.4, 12.6, 16.6), 0, 10.3),
          part(box(-17.8, -16.4, 7.6, 12.6), 7.8, 10.3),
          part(box(-17.5, -16.9, 9.6, 10.6), 0, 7.8),
          part(box(-20.0, -16.4, 4.6, 15.6), 0, 0.8)]
    # The piers between the windows, on the west and south fronts.
    for i in range(7):
        for n in (-19.5 + i * 3.4, 19.4 + i * 3.4):
            p.append(part(box(-16.9, -16.4, n - 0.35, n + 0.35), 1.1, 8.7))
    for i in range(12):
        e = -14.6 + i * 3.78
        p.append(part(box(e - 0.35, e + 0.35, -21.5, -21.0), 1.1, 8.7))
    # The drill hall: a band of windows above the low roofs, then the long gable between two end walls.
    p += [part(box(-10.9, 20.9, -11.7, 30.1), 9.8, 13.0),
          part(box(-11.3, 21.3, -11.0, 29.4), 13.0, 17.3, 4.3, 'gabled'),
          part(box(-11.3, 21.3, -11.8, -11.0), 12.6, 17.8, 4.4, 'gabled'),
          part(box(-11.3, 21.3, 29.4, 30.2), 12.6, 17.8, 4.4, 'gabled')]
    # The blue tower at each end of the ridge.
    p += [part(box(2.6, 7.2, -13.4, -10.0), 9.8, 20.0),
          part(box(2.6, 7.2, 28.0, 31.6), 9.8, 20.0)]
    # The lookout over the lake: an eight-sided front above the parapet, with a bay below it.
    p += [part(ring((12.0, 30.1), (12.0, 35.7), (8.7, 39.1), (1.0, 39.1), (-2.0, 36.1), (-2.0, 30.1)), 9.8, 14.4),
          part(box(3.7, 9.1, 40.2, 41.8), 0, 10.6)]
    outline = ring((-16.4, 40.2), (3.7, 40.2), (3.7, 41.8), (9.1, 41.8), (9.1, 40.2), (28.8, 40.2), (28.8, -21.0), (-16.4, -21.0),
                   (-16.4, 3.6), (-17.8, 3.6), (-17.8, 16.6), (-16.4, 16.6))
    # Its mark: the south front, the hall's gable split by the tower that carries the name, over the long low block.
    mark = ['.....#.....',
            '.....#.....',
            '....###....',
            '..###.###..',
            '.####.####.',
            '.####.####.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # From the park to the south-west, where the front and the tower are both seen.
    return {'o': [outline], 'p': p, 'v': 55, 'g': mark}
