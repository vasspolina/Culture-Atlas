"""Museo La Merced, Enrique Mac Iver 341, Santiago: the brick wing of the Mercedarian convent on the street, south of the
basilica, two storeys of round arches with a gabled front over the museum's door.

The footprint, 32.6 by 11 m, is OpenStreetMap's own outline for the museum. The gabled front, its three arches, the
string course and the arched windows along the wing are from two photographs of the street side (Flickr); the ridge and
the hipped end of the roof from an aerial photograph (Esri World Imagery). No height is published: gable 12.5 m,
its shoulders 10.4 m and the wing's cornice 9.2 m are scaled from a person and the door in the photographs. The number
of windows left of the front is partly hidden by a tree and is estimated; the garden side was not seen. The basilica,
which the wing touches, is a separate building and is not drawn.
`along` runs north up Mac Iver (352.6 degrees), `out` runs east from the street front.
"""


def draw(h):
    s = h.site(352.6, -33.438689, -70.646858)
    part, box = h.part, s.box
    L, W, P0, P1 = 32.6, 11.0, 1.1, 10.3
    outline = box(0, L, 0, W)
    mid = (P0 + P1) / 2
    p = [
        # The wing under its tiled roof, behind a brick cornice.
        part(box(0, L, 0, W), 0, 8.4),
        part(box(-0.1, L, -0.25, 1.2), 8.4, 9.2),
        part(box(0.2, L, 1.2, W + 0.3), 8.4, 11.4, 2.8, 'hipped'),
        part(box(0, L, -0.2, 0), 0, 1.3),
        # The gabled front.
        part(box(P0, P1, -0.45, 3), 0, 10.4),
        [[box(mid, P1 + 0.15, -0.55, 0.7)], 10.4, 12.5, 2.0, 'skillion', 352.6, 0],
        [[box(P0 - 0.15, mid, -0.55, 0.7)], 10.4, 12.5, 2.0, 'skillion', 172.6, 0],
        part(box(P0 + 0.6, P1 - 0.6, 0.7, 6), 10.4, 11.4, 0.9, 'pyramidal'),
        part(box(P0 - 0.05, P1 + 0.05, -0.65, -0.45), 4.7, 5.1),
        part(box(P0, P1, -0.6, -0.45), 0, 1.3),
        # The door with its steps, and the arches beside and above it.
        part(box(mid - 1.6, mid + 1.6, -1.1, -0.45), 0, 0.5),
        part(box(mid - 1.25, mid + 1.25, -0.65, -0.45), 0.5, 4.3, 1.2, 'round'),
    ]
    for a in (mid - 3, mid, mid + 3):
        p.append(part(box(a - 0.7, a + 0.7, -0.6, -0.45), 5.6, 8.9, 0.7, 'round'))
        if a != mid:
            p.append(part(box(a - 0.7, a + 0.7, -0.6, -0.45), 1.3, 4.1, 0.7, 'round'))
    # The bays of the wing: a flat pilaster between two, the framed window below, the arched one above.
    n, w = 6, (L - P1) / 6
    for i in range(n):
        a = P1 + (i + 0.5) * w
        p.append(part(box(a + w / 2 - 0.35, min(L, a + w / 2 + 0.35), -0.2, 0), 1.3, 8.4))
        p.append(part(box(a - 1.2, a + 1.2, -0.25, 0), 1.3, 4.3))
        p.append(part(box(a - 0.65, a + 0.65, -0.2, 0), 4.9, 7.6, 0.65, 'round'))
    # The gabled front with its three arches over three, and the lower wing to its left.
    mark = ['.......#...',
            '......###..',
            '.....#####.',
            '....#######',
            '#####.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#######',
            '#####.....#',
            '#.#.#.###.#',
            '#.#.#.###.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 65, 'g': mark}
