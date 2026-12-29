"""Sala Keoku, Nong Khai: the pavilion of Bunleua Sulilat's sculpture park, built to his plans after his death in 1996.

A white concrete building of three floors in the shape of a T, with balconies all round and six stepped domes on its flat
roof. A tall lobed gable with the name stands over the east end, and rows of carved free-standing columns run beside the
long arm. In front of the east end is a small round shrine under a bell-shaped dome.

OpenStreetMap does not map it. The plan, the domes and the columns are read from an Esri satellite picture, moved 2.5 m
to undo the lean of the roof. Photographs seen: the east end with the shrine, the long side with its columns, and the
roof from the entrance yard. No height is published: the roof (12 m), the parapet and the gable (18.4 m) are scaled from
the first of these against the width of the end; the domes and columns are estimates. The park's sculptures, the best
known things here, the free-standing columns and the shrine are left out.
`along` runs from the head of the T to its east end (53 degrees), `out` south-east.
"""


def draw(h):
    s = h.site(53, 17.88665, 102.78172)
    part, box = h.part, s.box
    d = 2.5
    head, stem = (-25.6 + d, -13.3 + d, -22.3, 25.1), (-13.3 + d, 31.5 + d, -7.1, 9.5)
    p = []
    for n, (a0, a1, o0, o1) in enumerate((head, stem)):
        w = 0 if n else 1.4                                         # the arm runs into the head
        p.append(part(box(a0 + w, a1 - 1.4, o0 + 1.4, o1 - 1.4), 0, 11.6))
        for z in (0, 3.8, 7.6):
            p.append(part(box(a0, a1, o0, o1), z, z + 0.9))         # balconies
        p.append(part(box(a0, a1, o0, o1), 11.5, 12.1))
    for a0, a1, o0, o1 in ((-23.1, -10.8, -22.3, -22.0), (-23.1, -10.8, 24.8, 25.1), (-23.1, -22.8, -22.3, 25.1),
                           (-11.1, -10.8, -22.3, -7.1), (-11.1, -10.8, 9.5, 25.1), (-10.8, 34, -7.1, -6.8),
                           (-10.8, 34, 9.2, 9.5)):
        p.append(part(box(a0, a1, o0, o1), 12.1, 12.9))             # the parapet
    for a, o in ((-19.6, -11.2), (-19.6, 1.4), (-19.6, 14.2), (-9.2, 1.4), (5.4, 1.4), (20.2, 1.4)):
        a += d
        p += [part(s.circle(a, o, 3.6, 20), 12.1, 13.0),
              part(s.circle(a, o, 3.0, 20), 13.0, 15.9, 2.6, 'dome'),
              part(s.circle(a, o, 0.9, 10), 15.6, 17.4, 1.5, 'cone')]
    for half, z0, z1 in ((7.8, 12.1, 14.8), (6.0, 14.8, 15.8), (3.6, 15.8, 16.8), (1.7, 16.8, 17.6), (0.5, 17.6, 18.4)):
        p.append(part(box(33.4, 34.0, 1.2 - half, 1.2 + half), z0, z1))
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '###.###.###',
            '#.#######.#',
            '###.#.#.###']
    outline = [s.ring([(-23.1, -22.3), (-10.8, -22.3), (-10.8, -7.1), (34, -7.1), (34, 9.5), (-10.8, 9.5), (-10.8, 25.1),
                       (-23.1, 25.1)])]
    return {'o': outline, 'p': p, 'v': 233, 'g': mark}
