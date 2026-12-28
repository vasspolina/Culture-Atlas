"""Huntsville Museum of Art, 300 Church Street South, Huntsville, Alabama: the building of 1998 in Big Spring Park, widened on
the south in 2010 by the Davidson Center for the Arts (dates from the Encyclopedia of Alabama).

A square hall under a low green metal roof that rises on all sides to a wide lantern with a flat roof. Towards Church Street
a deep porch of plain piers stands at the head of two flights of steps; towards the park two taller blocks with flat roofs
flank a lower middle, and the two outer corners open in loggias on the upper floor.

Measured, from the USGS laser scan AL_19Co_1_B24, in metres above the pavement of Church Street before the steps: every wall line, the porch
11.5 and its floor 3.5, the landing between the flights 1.8, the big roof from 10.4 to 15.4, the lantern 18.4, the park
blocks 11.5, the middle 9.4, the loggias 8.5, the low rooms on the south 3.4 and 2.7. The park lies about 1.7 m lower
than Church Street, so seen from there everything is that much taller.
Scaled from photographs: the porch's piers and openings (straight on, with its measured width as the ruler), its depth, the
loggias' floor, roof and columns, the lantern's walls under its eaves.
OpenStreetMap (way 59531354) is about 1 m off along Church Street and does not have the newest small block on the south.
Left out: windows, awnings, the glass canopies on the park and south sides, roof hatches, planted terraces, the sculpture.
Seen: the Church Street and park sides and the lower south-west corner; the south and north only from the air and in the scan.

`along` runs east-north-east to Church Street (bearing 57.4), `out` runs south-south-east.
"""


def draw(h):
    s = h.site(57.4, 34.7269, -86.5869)
    part, box, ring = h.part, s.box, s.ring
    p = []
    # The hall, and the four planes of its roof up to the lantern.
    w, e, n, f = -30, 15.6, -69.2, -22.8          # eaves
    wi, ei, ni, fi = -16.8, 2.4, -55.8, -36.2     # where the roof meets the lantern
    p.append(part(box(w, e - .8, n + .8, f), 0, 10))
    for pts, down in (([(w, n), (e, n), (ei, ni), (wi, ni)], 327.4), ([(e, n), (e, f), (ei, fi), (ei, ni)], 57.4),
                      ([(e, f), (w, f), (wi, fi), (ei, fi)], 147.4), ([(w, f), (w, n), (wi, ni), (wi, fi)], 237.4)):
        r = part(ring(pts), 10, 15.4, 5, 'skillion')
        r[5] = down
        p.append(r)
    p += [
        part(box(-14.9, .5, -54.2, -37.9), 10, 17.8),
        part(box(-15.9, 1.6, -55.2, -36.9), 17.8, 18.4),
        # Towards the park: two blocks, the lower middle, and the blocks on the south.
        part(box(-40, -26, -59.6, -42.8), 0, 11.5),
        part(box(-39.4, -30, -42.8, -22.5), 0, 9.4),
        part(ring([(-40, -22.5), (-12.4, -22.5), (-12.4, 7), (-28.4, 7), (-28.4, -5.6), (-40, -5.6)]), 0, 11.5),
        part(box(-12.4, -6.4, -5.8, 4.7), 0, 9.4),
        part(box(-12.4, -7.3, -22.8, -14.5), 0, 6.9),
        part(box(-7.3, 13.3, -22.8, -14), 0, 3.4),
        part(box(.8, 7.8, -14, -1.2), 0, 2.7),
    ]
    # The corner loggias: a closed ground floor, columns, a roof, and the wall set back behind.
    for o, k in ((-59.6, -1), (-5.6, 1)):
        floor = ring([(-38.4, o), (-38.4, o + 3.6 * k), (-33.6, o + 8.6 * k + 1.4 * (k > 0)), (-28.4, o + 8.6 * k + 1.4 * (k > 0)), (-28.4, o)])
        p.append(part(floor, 0, 3.6))
        p.append(part(floor, 7.8, 8.5))
        p.append(part(ring([(-34.6, o), (-34.6, o + 3 * k), (-32, o + 5.8 * k), (-28.4, o + 5.8 * k), (-28.4, o)]), 3.6, 7.8))
        for a, d in ((-37.8, 3.2), (-35.6, 5.6 + .7 * (k > 0)), (-33.2, 8 + 1.4 * (k > 0)), (-29.6, 8 + 1.4 * (k > 0))):
            p.append(part(s.circle(a, o + d * k, .3, 8), 3.6, 7.8))
    # The porch to Church Street.
    a0, a1, o0, c = 17.6, 21.6, -58.7, 2.9
    p += [
        part(box(14.8, 24.4, -58.7, -32.3), 0, 3.5),
        part(box(14.8, a0, -58.7, -32.3), 3.5, 11),
        part(box(a0, a1, -58.7, -32.3), 8.8, 11),
        part(box(14.8, 22.2, -60.4, -30.6), 11, 11.5),
    ]
    o = o0
    for i in range(5):
        d = 3.1 if i in (0, 4) else 2.9
        p.append(part(box(a0 if i in (0, 4) else a1 - 2.2, a1, o, o + d), 3.5, 8.8))
        o += d + c
    # Its steps: the upper flight, the landing, the lower flight.
    for i in range(4):
        p.append(part(box(24.4 + i * .9, 25.3 + i * .9, -52.3, -38.7), 0, round(3.15 - .34 * i, 2)))
    p.append(part(box(28, 35.6, -52.3, -38.7), 0, 1.8))
    for i in range(4):
        p.append(part(box(35.6 + i * .8, 36.4 + i * .8, -52.3, -38.7), 0, round(1.45 - .38 * i, 2)))
    outline = ring([(-40, -59.6), (-38.4, -59.6), (-38.4, -63.2), (-33.6, -68.2), (-30, -69.2), (15.6, -69.2), (15.6, -60.4), (22.2, -60.4),
                    (22.2, -58.7), (24.4, -58.7), (24.4, -52.3), (38.8, -52.3), (38.8, -38.7), (24.4, -38.7), (24.4, -32.3), (22.2, -32.3), (22.2, -30.6), (15.6, -30.6), (15.6, -22.8),
                    (13.3, -22.8), (13.3, -14), (7.8, -14), (7.8, -1.2), (.8, -1.2), (.8, -14), (-12.4, -14.5), (-12.4, -5.8),
                    (-6.4, -5.8), (-6.4, 4.7), (-12.4, 4.7), (-12.4, 7), (-28.4, 7), (-28.4, 4.4), (-33.6, 4.4), (-38.4, -2), (-38.4, -5.6),
                    (-40, -5.6)])
    # From Church Street: the lantern on its roof, the porch of five piers, the steps.
    mark = ['...#####...',
            '...#.#.#...',
            '..#######..',
            '###########',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '...#####...',
            '..#######..']
    return {'o': [outline], 'p': p, 'v': 215, 'g': mark}
