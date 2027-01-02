"""Lewisham Arthouse, 140 Lewisham Way, London: the former Deptford Central Library.

Outline: OpenStreetMap way 214741239. Heights: Environment Agency 1 m lidar (last return), laid on the outline with a
shift of 1 m, and measured from the pavement of Lewisham Way: flat roofs 9 m, long glazed roof 9.1 to 11 m, attic wall
of the front 10.5 m. Measured on a front photograph against the 20.5 m front: main cornice 8.4 m, top of the
pediment 11.8 m. Estimated: how far the attic stands back (0.7 m), the steps. The ground falls about 3 m to the back,
which the drawing leaves out. The engaged columns, urn blocks and relief are left out as ornament.
`along` runs north-west with the front on Lewisham Way, `out` runs north-east, towards the street.
"""


def draw(h):
    s, p = h.site(321, 51.47147, -0.03075), h.part
    plan = [(-9, 12.7), (11.5, 12.7), (11.3, 1.2), (9.4, 1.2), (9.4, -4.2), (3.5, -4.3), (3.6, -27.5), (-8.8, -27.6)]
    attic = [(-8.3, 12), (11.3, 12), (11.1, 1.2), (9.2, 1.2), (9.2, -4), (3.3, -4.1), (3.4, -26.9), (-8.1, -26.9)]
    parts = [
        p(s.ring(plan), 0, 8.4),
        p(s.ring(attic), 8.4, 9.1),
        p(s.box(-8.3, 11.3, 11, 12), 8.4, 10.5),                     # attic wall of the front
        p(s.box(-8.3, -7.5, -26.9, 11), 8.4, 9.9),                   # and of the side street
        p(s.box(-7.5, 2.3, -26.5, 11), 9.1, 11.0, 1.9, 'gabled'),    # long roof over the reading rooms
        p(s.box(5.2, 8.3, 4.3, 8.5), 9.1, 10.0, 0.6, 'hipped'),      # roof light of the front block
        p(s.box(-3.1, 6.3, 12.7, 14.6), 0, 0.25),                    # steps at the door
        p(s.box(-2.5, 5.7, 12.7, 14.0), 0.25, 0.5),
    ]
    for i in range(6):                                               # pediment over the door
        w = 2.7 * (1 - i / 6)
        parts.append(p(s.box(1.6 - w, 1.6 + w, 11, 12), round(10.5 + i * 0.21, 2), round(10.5 + (i + 1) * 0.21, 2)))
    return {'o': [s.ring(plan)], 'p': parts, 'v': 250,
            'g': ['.....#.....',
                  '...#####...',
                  '.#########.',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '#.#.###.#.#',
                  '###########']}
