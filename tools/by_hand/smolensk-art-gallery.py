"""Smolensk Art Gallery, Kommunisticheskaya ulitsa 4, Smolensk: the former Alexander Real School.

A three-storey red and white brick front in five parts: a gabled centre between tall square piers, a crenellated bay on
either side, and an end piece with a balustrade. Two wings run back from it, and a gate of the same brick stands at its
east end. Architects M. F. Meisher and O. F. Harten (putevka.com, OpenStreetMap); 1877 to 1879 (OpenStreetMap); the
gallery moved in at the end of 2010 (Ruwiki).

Measured: the plan, from OpenStreetMap (way 239326052), checked on satellite imagery. Estimated: every height, scaled from
the straight-on photograph against the 43.8 m front: cornice 12.2 m, bays 13.6 m, centre gable 15.6 m; the wings, seen
only from above and at an angle; the gate, from the oblique photograph.
Seen: the north front, the north-east corner with the east gable, and from above; not the yard.

`along` runs east with the street (bearing 90), `out` runs south to the yard. The front is at out = -0.7.
"""


def draw(h):
    s = h.site(90, 54.780476, 32.046052)
    part, box = h.part, s.box
    c = 1.95
    p = [
        # The front range with its long roof; the two wings and the short cross roof between them.
        part(box(-20, 23.9, -.7, 18.8), 0, 12.2),
        part(box(-20, 23.9, -.1, 18.8), 12.2, 15, 2.8, 'gabled'),
        part(box(-19.9, -8.1, 18.8, 33.3), 0, 11.6),
        part(box(12.1, 23.9, 18.8, 33.3), 0, 11.6),
        part(box(-19.9, -8.1, 9, 33.3), 11.6, 14.4, 2.8, 'gabled'),
        part(box(12.1, 23.9, 9, 33.3), 11.6, 14.4, 2.8, 'gabled'),
        part(box(-4.5, 8.4, 9, 18.8), 12.2, 14.6, 2.4, 'gabled'),
        # The centre and its gable, with the broad low roof that runs back from it to the ridge.
        part(box(c - 4.6, c + 4.6, -1.2, 1), 0, 13.9),
        part(box(c - 4.6, c + 4.6, -1.2, 1), 13.9, 15.6, 1.7, 'gabled'),
        part(box(c - 11, c + 11, .6, 9), 12.2, 15, 2.8, 'gabled'),
        # The door canopy.
        part(box(c - 1.5, c + 1.5, -2.5, -1), 3.6, 4.1, .5, 'round'),
    ]
    p[6][6] = p[8][6] = p[9][6] = p[10][6] = 1     # ridge runs back, across the longer side
    for d in (-1, 1):
        def at(x0, x1, o0, o1):
            return box(*sorted((c + d * x0, c + d * x1)), o0, o1)
        # The bay beside the centre with its crenellated parapet, and the end piece with its balustrade.
        p.append(part(at(4.6, 11.7, -1, .6), 0, 13.1))
        for i in range(5):
            p.append(part(at(5.7 + i * 1.15, 6.3 + i * 1.15, -1, -.5), 13.1, 13.6))
        p.append(part(at(12, 21.9, -.8, -.4), 12.2, 12.8))
        for x in (14, 16.5, 19):
            p.append(part(at(x - .45, x + .45, -.9, -.2), 12.2, 13.1))
        # The square piers: beside the centre, at the edge of the bay, at the corner.
        for x, top in ((4.8, 15.4), (11.8, 14.4), (21.3, 13.9)):
            p.append(part(at(x - .6, x + .6, -1.5, .1), 0, top))
    # The gate at the east end: side pieces, the arch's posts and its gable.
    p += [
        part(box(24, 25.6, -.6, .6), 0, 4),
        part(box(25.6, 26.9, -.8, .8), 0, 4.6),
        part(box(30, 31.3, -.8, .8), 0, 4.6),
        part(box(26.9, 30, -.7, .7), 3.6, 4.4),
        part(box(26.1, 30.8, -.7, .7), 4.4, 6, 1.4, 'gabled'),
        part(box(31.3, 34, -.6, .6), 0, 4),
    ]
    p[-2][6] = 1
    outline = s.ring([(-20, -.7), (23.9, -.7), (23.9, 33.3), (12.1, 33.3), (12.1, 18.8), (-8.1, 18.8), (-8.1, 33.3), (-19.9, 33.3)])
    # The front: the gable between its piers, the stepped parapets, the door.
    mark = ['.....#.....',
            '...#####...',
            '.#.#...#.#.',
            '.###.#.###.',
            '####...####',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': [outline], 'p': p, 'v': 180, 'g': mark}
