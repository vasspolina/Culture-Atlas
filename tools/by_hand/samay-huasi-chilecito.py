"""Samay Huasi, the country house of Joaquin V. Gonzalez outside Chilecito, a museum and rest house of the Universidad Nacional
de La Plata. A long white one-storey range with a gallery of square piers stands on a paved court; at its north end is a
two-storey block with an outside stair, at its south end the gallery turns the corner, and a second white house with two
wings closes the court to the north.

Sources: Esri aerial view (positions and plan; nothing is mapped here in OpenStreetMap); Wikimedia Commons, welcomeargentina.com and
three Flickr photographs of the court.

Read from the aerial view, to about a metre: the plan, though the picture itself may lie a few metres off. Estimated from the
photographs, against the doors: the tall block 7 m, the range 4 m to its parapet, the gallery roof 3.3 m, the second house
4.2 m; and the depth of the return of the gallery. Left out: the large roof south-east of the court, the tiled roof behind the range
and the walled yards, which stand on the estate but which no photograph found shows from the ground.

Frame: h.site(24.4) at the west corner of the range: `along` runs north-north-east with the range, `out` runs to the court.
"""

LAT, LON = -29.174331, -67.480068


def draw(h):
    s = h.site(24.4, LAT, LON)
    part = h.part
    p = [
        part(s.box(0, 27.2, 0, 7.6), 0, 3.7),                 # the range
        part(s.box(0, 27.2, 7.1, 7.6), 3.7, 4.1),             # its parapets
        part(s.box(0, 27.2, 0, .5), 3.7, 4.1),
        part(s.box(27.2, 33, .8, 11.2), 0, 7.0),              # the tall block
        part(s.box(27, 33.2, .6, 11.4), 6.0, 6.3),            # its cornice
        part(s.box(0, 5.6, 7.6, 17), 0, 3.7),                 # the return at the south end
        part(s.box(5.1, 5.6, 10.6, 17), 3.7, 4.1),
    ]
    p.append([[s.box(5.6, 27.2, 7.6, 10.6)], 3.0, 3.5, .4, 'skillion', 114.4, 0])      # the gallery roof
    p.append([[s.box(5.6, 8.4, 10.6, 17)], 3.0, 3.5, .4, 'skillion', 24.4, 0])
    for a in (8.2, 10.9, 13.6, 16.3, 19, 21.7, 24.4):         # its piers
        p.append(part(s.box(a - .3, a + .3, 9.8, 10.4), 0, 3.0))
    for o in (13, 16):
        p.append(part(s.box(7.6, 8.2, o - .3, o + .3), 0, 3.0))
    for i in range(6):                                        # the stair up the face of the tall block
        p.append(part(s.box(28.0 + i * .55, 28.55 + i * .55, 11.2, 12.2), max(0, i * .5 - .3), .5 + i * .5))
    p.append(part(s.box(31.3, 32.7, 11.2, 12.2), 3.0, 3.3))
    # the second house: two wings at an open angle
    n = h.site(15, -29.173900, -67.480000)
    a = n.of(s.at(37, 13.6))
    a0, o0 = a[0], a[1]
    p += [
        part(n.box(a0, a0 + 20, o0, o0 + 6.5), 0, 3.9),
        part(n.box(a0 - .15, a0 + 20.15, o0 - .15, o0 + .35), 3.4, 4.3),
        part(n.box(a0 - .15, a0 + .35, o0, o0 + 6.5), 3.4, 4.3),
        part(n.box(a0 - .15, a0 + 14.6, o0 + 6.15, o0 + 6.65), 3.4, 4.3),
        part(n.ring([(a0 + 20, o0 + 6.5), (a0 + 18.6, o0 + 25), (a0 + 13.2, o0 + 25), (a0 + 14.6, o0 + 6.5)]), 0, 3.9),
    ]
    o = [s.ring([(0, 0), (33, 0), (33, 11.4), (27, 11.4), (27, 10.6), (8.4, 10.6), (8.4, 17), (0, 17)]),
         n.ring([(a0, o0), (a0 + 20, o0), (a0 + 18.6, o0 + 25), (a0 + 13.2, o0 + 25), (a0 + 14.6, o0 + 6.5), (a0, o0 + 6.5)])]
    # Its mark: the gallery on its piers, the tall block with the stair at the right.
    mark = ['.......####',
            '.......####',
            '.......#.##',
            '###########',
            '###########',
            '.#.#.#.###.',
            '.#.#.#.##.#',
            '.#.#.#.#.##',
            '.#.#.#.####']
    return {'o': o, 'p': p, 'v': 300, 'g': mark}
