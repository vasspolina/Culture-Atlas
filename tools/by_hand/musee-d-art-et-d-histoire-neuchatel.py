"""Musée d'art et d'histoire de Neuchâtel, on the Esplanade Léopold-Robert by the harbour.

A long two-storey front with a domed pavilion over the entrance and a steep-roofed pavilion near each end; pairs of glazed
gallery roofs run between them, and a low flat annexe stands against each end. OpenStreetMap maps one outline.

Measured: plan and all heights from swisstopo's lidar surface and terrain models (2025 and 2021), read against the swisstopo
aerial photograph. The mapped outline runs a few metres too far toward the esplanade, so the lidar's edges are used. Seen
in a photograph (the museum's own aerial view, Wikimedia Commons): the entrance front and the north-east end. The back was
seen only from above. Estimated: the peak of the gable over the entrance.

`along` runs north-east with the entrance front, `out` south-east toward the esplanade and the lake.
"""


def draw(h):
    s = h.site(56.1, 46.99151, 6.9354)
    part, box = h.part, s.box
    outer = s.ring([(-44.8, -16.5), (-34, -16.5), (-34, -17.2), (37, -17.2), (37, -16.5), (47.5, -16.5), (47.5, 9.5), (36, 9.5),
                    (36, 4.8), (24.5, 4.8), (24.5, 3.7), (9, 3.7), (9, 6.3), (-6, 6.3), (-6, 3.7), (-22, 3.7), (-22, 4.8), (-33, 4.8),
                    (-33, 9.5), (-44.8, 9.5)])
    p = []
    # The low annexes at the two ends: a parapet, and three raised rooflights inside it.
    for a0, a1, top, k in ((-44.8, -33, 7.6, ((-15, -9.6), (-6.3, -1.4), (1.6, 6.6))), (36, 47.5, 6.7, ((-13.4, -9.4), (-5.5, -1.4), (2.6, 6.6)))):
        p.append(part(box(a0, a1, -16.5, 9.5), 0, top))
        for o0, o1 in k:
            p.append(part(box(a0 + 2.2, a1 - 2.8, o0, o1), top, top + 0.7))
    # The main block to its cornice, a little forward at the pavilions and at the entrance.
    p.append(part(box(-22, 25, -16.3, 3.7), 0, 15.3))
    for a0, a1 in ((-34, -22), (25, 37)):
        p.append(part(box(a0, a1, -17.2, 4.8), 0, 16.6))
    # The end pavilions: a steep glazed slope, then a low hipped top.
    for a0, a1 in ((-32.9, -22.3), (25.4, 36)):
        p.append(part(box(a0, a1, -15.8, 3.6), 16.6, 19.6))
        p.append(part(box(a0 + .5, a1 - .5, -15.3, 3.1), 19.6, 22.3, 2.7, 'hipped'))
    # The gallery roofs between, in two rows: the back row lower than the front one.
    for a0, a1 in ((-22, -4), (7, 25)):
        p.append(part(box(a0, a1, -16.2, -8), 15.3, 18.1, 2.8, 'gabled'))
        p.append(part(box(a0, a1, -8, 3.6), 15.3, 19.3, 3.7, 'gabled'))
    # The entrance pavilion: its walls, the arched gable on the front, and the four-sided dome with a glazed top.
    p.append(part(box(-6, 9, -17.4, -12.3), 0, 16.9))
    p.append(part(box(-6, 9, -1, 6.3), 0, 16.6))
    p.append(part(box(-3.9, 6.9, -12.3, 5.6), 15.3, 19.8))
    gable = part(box(-3, 6, 2.6, 6.3), 16.6, 22.8, 2.4, 'gabled')
    gable[5] = 56.1
    p.append(gable)
    for i, (d, top) in enumerate(((.3, 21.6), (.9, 23.2), (1.7, 24.5), (2.7, 25.5), (3.3, 26.0))):
        p.append(part(box(-3.9 + d, 6.9 - d, -12.3 + d, 4.6 - d), (19.8, 21.6, 23.2, 24.5, 25.5)[i], top))
    p.append(part(box(-.2, 3.2, -8.6, .9), 26.0, 26.7, .5, 'hipped'))

    # Its mark: the domed entrance pavilion between the two steep-roofed ends, with the low annexes outside.
    mark = ['....###....',
            '...#####...',
            '...#####...',
            '.##.###.##.',
            '.#########.',
            '.#.##.##.#.',
            '.####.####.',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####']
    # From the esplanade, looking north-west.
    return {'o': [outer], 'p': p, 'v': 326, 'g': mark}
