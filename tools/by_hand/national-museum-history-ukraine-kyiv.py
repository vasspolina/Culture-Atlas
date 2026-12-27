"""National Museum of the History of Ukraine, Kyiv (built in 1939 as an art school to a design by Y. Karakis, says the
Encyclopedia of Modern Ukraine): a six-columned portico between two wings that splay forward, on the edge of the hill.

The plan is OpenStreetMap's outline; the roofs, the depth of the portico and the round back are read off the aerial
picture (Esri). No height is published: they are scaled from a square view of the front (Flickr) against the portico's
26 m: columns to 18.2 m, gable's point 24.2, wings about 20. The ground falls away behind; that is not drawn.
`along` runs east-north-east with the front (bearing 58), `out` runs south-south-east, to the lawn the portico faces.
"""


def draw(h):
    s = h.site(58, 50.458333, 30.516111)
    part, ring, box = h.part, s.ring, s.box

    def roof(r, base, top, rise, shape, down):
        q = part(r, base, top, rise, shape)
        q[5] = down
        return q

    west = [(-15.8, 10.3), (-24.7, 18.0), (-34.9, 5.0), (-29.2, 0.4), (-24.8, -0.3), (-14.0, -0.3)]
    east = [(14.4, 11.5), (21.5, 20.3), (32.9, 10.4), (28.9, -0.7), (24.5, -1.2), (13.4, -0.3)]
    p = [
        # The middle block and the back wings, the round hall behind.
        part(ring([(-14.0, 7.4), (13.4, 7.4), (13.4, -13.1), (-14.0, -12.8)]), 0, 18.6),
        roof(box(-14.0, 13.4, -12.9, 7.4), 18.6, 23.0, 4.4, 'hipped', 148),
        part(ring([(-14.0, -0.3), (-24.8, -0.3), (-24.9, -5.5), (-28.0, -5.3), (-28.5, -13.4), (-17.7, -14.3), (-14.0, -12.8)]), 0, 18.6),
        part(ring([(13.4, -0.3), (24.5, -1.2), (24.4, -6.5), (27.6, -6.4), (27.7, -14.4), (16.8, -15.0), (13.4, -13.1)]), 0, 18.6),
        roof(ring([(-14.0, -0.3), (-24.0, -0.3), (-24.0, -12.8), (-14.0, -12.8)]), 18.6, 21.0, 2.4, 'hipped', 58),
        roof(ring([(13.4, -0.3), (23.6, -0.3), (23.6, -13.4), (13.4, -13.4)]), 18.6, 21.0, 2.4, 'hipped', 58),
        part(s.arc(-0.4, -13.0, 0.05, 8.6, 180, 360, 18), 0, 20.6, 2.4, 'dome'),
        # The two wings that turn forward, a cornice round each and a small gable over the loggia at its inner corner.
        part(ring(west), 0, 19.4),
        part(ring(east), 0, 19.4),
        part(ring([(-15.4, 10.6), (-24.8, 18.6), (-35.6, 4.9), (-29.4, 0.0), (-20.0, 0.0)]), 19.4, 20.4),
        part(ring([(14.0, 11.8), (21.4, 21.0), (33.6, 10.5), (29.2, -0.7), (20.0, 0.0)]), 19.4, 20.4),
        roof(ring([(-24.8, 18.6), (-18.4, 13.1), (-22.6, 8.2), (-29.0, 13.7)]), 20.4, 22.0, 1.6, 'gabled', 99),
        roof(ring([(21.4, 21.0), (16.0, 14.3), (20.8, 10.4), (26.2, 17.1)]), 20.4, 22.0, 1.6, 'gabled', 199),
        # The portico: steps, six square columns, the beam and the gable.
        part(box(-13.6, 13.0, 7.4, 13.4), 0, 1.7),
        part(box(-8.0, 7.4, 13.4, 14.8), 0, 0.9),
        part(box(-13.6, 13.0, 7.0, 12.2), 18.2, 20.4),
        roof(box(-14.2, 13.6, 4.0, 12.8), 20.4, 24.2, 3.8, 'gabled', 58),
    ]
    for i in range(6):
        a = -12.6 + i * 4.92
        p.append(part(box(a - 0.7, a + 0.7, 10.6, 12.0), 1.7, 18.2))
    outline = ring([(16.8, -15.0), (27.7, -14.4), (27.6, -6.4), (24.4, -6.5), (24.5, -1.2), (28.9, -0.7), (32.9, 10.4), (21.5, 20.3), (14.4, 11.5),
                    (13.0, 13.4), (-13.6, 13.4), (-15.8, 10.3), (-24.7, 18.0), (-34.9, 5.0), (-29.2, 0.4), (-24.8, -0.3), (-24.9, -5.6), (-28.0, -5.3),
                    (-28.5, -13.4), (-17.7, -14.3), (-17.4, -12.6), (-8.9, -12.8), (-8.6, -16.0), (-6.7, -19.4), (-4.1, -21.3), (-1.4, -22.0), (1.2, -21.9),
                    (4.4, -20.5), (6.1, -18.8), (7.6, -15.9), (7.9, -13.1), (16.7, -13.3)])
    # The portico and its gable between the two wings.
    mark = ['.....#.....',
            '...#####...',
            '##.#####.##',
            '###########',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '###########']
    return {'o': [outline], 'p': p, 'v': 322, 'g': mark}
