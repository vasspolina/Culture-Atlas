"""Toplocentrala, Emil Bersinski 5, Sofia: the heating plant of the National Palace of Culture (built 1981), rebuilt as a
centre for contemporary arts to the design of Mariana Sarbova and Anton Kolev, who won the competition of 2017-18.

A long hall between two end blocks wrapped at the top in a band of white metal mesh; at the north end a one-storey base,
wider than the rest, whose roof is a timber terrace; in the corner between them the glazed entrance under the overhanging
block, over the steps of an open-air amphitheatre.

Measured: the plan from OpenStreetMap (ways 166217571, 166215808, 1546321057), checked on the aerial view. The centre's
site gives the clear height of the big hall, 5.55 m, and the building dates and architects.
Estimated: the heights (terrace 4.6 m, hall roof 8.8 m, mesh 9.7 m), scaled from doors and railings in the centre's own
photographs; the depth of the entrance recess; the steps. Seen: the entrance corner, the north end from the terrace on
both sides, an oblique aerial view of the long side; not the south end from close by.

`along` runs north-north-east with the hall (bearing 32.4); `out` runs east-south-east. The entrance side is at out < 0.
"""


def draw(h):
    s = h.site(32.4, 42.68, 23.3155763)
    part, box = h.part, s.box
    p = [
        # The hall, its parapet edge.
        part(box(-26.8, 10, -9.2, 8.8), 0, 8.5),
        part(box(-26.8, 10, -9.2, -8.7), 8.5, 9),
        part(box(-26.8, 10, 8.3, 8.8), 8.5, 9),
        # The north block: glass set back under the band of mesh, piers at the corners of the entrance.
        part(box(10, 21.8, -4.4, 8.2), 0, 8.2),
        part(box(10, 11.4, -8.8, -4.4), 0, 7.2),
        part(box(20.8, 22.2, -8.8, -7.4), 0, 7.2),
        part(box(9.6, 23.4, -10.2, 9.2), 7.2, 9.1),
        # The south block, a little wider to the west.
        part(box(-39.1, -26.8, -11, 5.9), 0, 8.3),
        part(box(-39.1, -26.8, -12.2, -11), 0, 4),
        # The base under the terrace.
        part(box(22.3, 34.5, -19.6, 17), 0, 4.6),
        # The landing before the entrance and the amphitheatre's steps.
        part(box(9.6, 22.3, -11.2, -8.8), 0, 1.4),
        part(box(10.6, 22.3, -12.6, -11.2), 0, 1),
        part(box(11.6, 22.3, -14, -12.6), 0, .7),
        part(box(12.6, 22.3, -15.4, -14), 0, .35),
    ]
    # The mesh stands above the roofs of the two end blocks.
    for a0, a1, o0, o1, z in ((9.6, 23.4, -10.2, 9.2, 9.1), (-39.4, -26.8, -12.4, 6.2, 5.6)):
        t = .35
        for b in (box(a0, a0 + t, o0, o1), box(a1 - t, a1, o0, o1), box(a0, a1, o0, o0 + t), box(a0, a1, o1 - t, o1)):
            p.append(part(b, z, 9.7))
    # The terrace's railing.
    for b in (box(22.3, 34.5, -19.6, -19.3), box(22.3, 34.5, 16.7, 17), box(34.2, 34.5, -19.6, 17),
              box(22.3, 22.6, -19.6, -10.4), box(22.3, 22.6, 9.4, 17)):
        p.append(part(b, 4.6, 5.7))
    # The machines on the end roofs.
    for a0, a1, o0, o1, z in ((13, 16, -5, -2, 9.1), (15, 18.5, 0, 3.5, 9.1), (18.5, 20.5, -6, -3.5, 9.1),
                              (12, 13.8, 2, 7, 9.1), (-35, -32, -3, 2, 8.3), (-31, -29, -6, -4, 8.3)):
        p.append(part(box(a0, a1, o0, o1), z, z + 1.5))

    outline = s.ring([(-39.1, -12.2), (-26.8, -12.2), (-26.8, -9.2), (10, -9.2), (10, -8.8), (22.3, -8.8), (22.3, -19.6),
                      (34.5, -19.6), (34.5, 17), (22.3, 17), (22.3, 8.5), (10, 8.5), (-26.8, 8.8), (-26.8, 5.9), (-39.1, 5.9)])
    # The entrance corner: the striped base, the mesh over the glass.
    mark = ['....#######',
            '....#######',
            '#####.....#',
            '#.#.#.#.#.#',
            '##.##.#.#.#',
            '#.#.#.#.#.#',
            '##.##.#.#.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 105, 'g': mark}
