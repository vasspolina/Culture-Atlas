"""Nova synagoga, Zilina (J. M. Hurbana 11): Peter Behrens's Neolog synagogue, 1928 to 1931, now an art centre.

A plain white block whose parapet climbs in three steps to each corner, a low dome behind it, a skirt of rough stone
round its foot with a flat eave, a taller buttressed stone bay on the street side (east), broad steps to the entrance
(north) and a low wing for the winter prayer room (south).

Read off Behrens's own dimensioned elevation of 27 September 1928: the block 23.5 m wide, its wall 12 m and its corners
13 m above the entrance floor, the skirt's eave about 3 m and the raised stone front 4 m, the wing 6 m, the dome 16 m
across (published too, with 17.6 m to its inside top) and rising 6 m.
From OpenStreetMap (way 155963115): the west, north and south edges and the wing. It leaves out the skirt on the street
side, which was laid from Esri's aerial photograph with the block, the steps and the terrace wall.
Estimated from photographs: the entrance floor 1.5 m above the street (added to every height), the stone bay's top, the
terrace wall. Seen: north, east, north-east and south sides, 1930s and after the repair.

`along` runs north (bearing 5), `out` runs east to the street.
"""


def draw(h):
    s = h.site(5, 49.2246665, 18.7371412)
    part, box = h.part, s.box
    g = 1.5                                    # the entrance floor above the street
    a0, a1, o0, o1 = -14.8, 13.4, -12.4, 11.7  # the white block
    p = [part(box(a0, a1, o0, o1), 0, g + 11.9)]
    # The parapet, stepping up to the corners.
    w = .5
    for d0, d1, z in ((0, 2, 13), (2, 3.8, 12.65), (3.8, 5.3, 12.3)):
        for o in (o0, o1 - w):
            p.append(part(box(a0 + d0, a0 + d1, o, o + w), g + 11.9, g + z))
            p.append(part(box(a1 - d1, a1 - d0, o, o + w), g + 11.9, g + z))
        for a in (a0, a1 - w):
            p.append(part(box(a, a + w, o0 + d0, o0 + d1), g + 11.9, g + z))
            p.append(part(box(a, a + w, o1 - d1, o1 - d0), g + 11.9, g + z))
    p.append(part(s.circle(-.7, -.35, 8.3, 40), g + 11.9, g + 18, 6.1, 'dome'))

    # The stone skirt on three sides, its flat eave standing out a little, and its raised parts.
    skirt = [(a1, -12.4), (17.2, -12.4), (17.2, 14.2), (-19.4, 14.2), (-19.4, -5.1), (a0, -5.1), (a0, o1), (a1, o1)]
    eave = [(a1, -12.4), (17.9, -12.4), (17.9, 15), (-20, 15), (-20, -5.1), (a0, -5.1), (a0, o1), (a1, o1)]
    p.append(part(s.ring(skirt), 0, g + 2.7))
    p.append(part(s.ring(eave), g + 2.7, g + 3.05))
    p.append(part(box(a1, 17.3, -7.5, 7), 0, g + 4))
    p.append(part(box(-9.5, 8, o1, 14.6), 0, g + 7.2))
    for k in range(6):
        a = -9.2 + k * 3.35
        p.append(part(box(a, a + .5, 14.6, 15), 0, g + 7.2))

    # The wing for the winter prayers, under a low gable.
    p.append(part(box(-39.8, a0, -12.4, -5.1), 0, g + 6.3, .8, 'gabled'))

    # The steps to the entrance and the walled terrace beside them.
    for k in range(5):
        p.append(part(box(17.9 if k == 0 else 18.6 + k * 1.1, 19.7 + k * 1.1, -4, 9.5), 0, round(g - k * .3, 2)))
    p.append(part(box(17.9, 25.5, 9.5, 10.1), 0, 2.4))
    p.append(part(box(17.9, 30.5, -12, -4), 0, 2.9))

    outline = s.ring([(-39.8, -12.4), (17.9, -12.4), (30.5, -12), (30.5, -4), (25.2, -4), (25.2, 10.1), (17.9, 10.1), (17.9, 15),
                      (-20, 15), (-20, -5.1), (-39.8, -5.1)])
    # From the street corner: the dome, the stepped corners, the three groups of windows, the stone foot and the steps.
    mark = ['...#####...',
            '#.#######.#',
            '##.......##',
            '#.........#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.........#',
            '###########',
            '###########',
            '#..#####..#']
    return {'o': [outline], 'p': p, 'v': 215, 'g': mark}
