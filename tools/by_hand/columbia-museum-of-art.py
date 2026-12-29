"""Columbia Museum of Art, 1515 Main Street, Columbia, South Carolina: a department store of 1971 rebuilt as the museum in
1998 and altered in 2018 (dates from Historic Columbia and Verner Johnson, the architects of the last work).

A tall brick block along Main Street and a lower, wide one behind it. Between them a glazed hall runs out to the plaza on the
south, where it ends in an open white frame two storeys high under a broad roof that spreads like an upturned pyramid.

Measured, from the USGS laser scan of 2019 (SC_SavannahPeeDee_5_2019), in metres above the plaza and the pavement of Main
Street, which are level: every wall line; the tops of the walls 16.8 on Main Street and 12.2 behind; the hall and the
spreading roof 14.6; the stair block 19.6 with a lower step 14; the roof room 15.2.
Scaled from a straight-on photograph, with the spreading roof's measured edge as the ruler: the white frame (10 m high, its
middle beam at 5), its posts, and the narrow foot of the spreading roof (its depth is an estimate).
OpenStreetMap (way 110410022) fits the scan within half a metre.
Not drawn: the shops joined on the north-west, the plaza's two shelters and sculpture, the office block on the south-west.
Left out: windows, bands of pale stone, the curved metal awning over the Main Street door.
Seen: the plaza side and Main Street; the back only from the air and in the scan.

`along` runs south-south-east with Main Street (bearing 159.9), towards the plaza; `out` runs away from Main Street.
"""


def draw(h):
    s = h.site(159.9, 34.005833, -81.036111)
    part, box, ring = h.part, s.box, s.ring
    p = [
        part(box(-33.2, 19.4, -32, -19.6), 0, 16.8),
        part(ring([(-33.5, -19.6), (19.4, -19.6), (20, -16), (20, 29), (-3, 29), (-3, 39), (-48.5, 39), (-48.5, 9.3), (-33.5, 9.3)]), 0, 12.2),
        part(box(-10.3, 20, -16.2, -1.8), 12.2, 14.6),
        part(box(-46.8, -36.2, 28.7, 38.8), 12.2, 19.6),
        part(box(-36.2, -32, 28.7, 38.8), 12.2, 14),
        part(box(-29.3, -23, -10, -4.5), 12.2, 15.2),
    ]
    # The spreading roof, in steps from its narrow foot to its edge.
    m, n = -9.2, 6
    for i in range(n):
        t = (i + .5) / n
        a, w = 21.5 + 4.7 * t, 4.9 + 2.4 * t
        p.append(part(box(20, a, m - w, m + w), 10 + 4.1 * i / n, 10 + 4.1 * (i + 1) / n))
    p.append(part(box(20, 26.2, m - 7.3, m + 7.3), 14.1, 14.6))
    # The white frame: posts, and two rings of beams.
    l, r, f = -16.1, -2.3, 25.2
    for o in (l, l + 2.6, r - 3.5, r - .9):
        p.append(part(box(f - .9, f, o, o + .9), 0, 9.2))
    for o in (l, r - .9):
        p.append(part(box(20.6, 21.5, o, o + .9), 0, 9.2))
    for z in (4.5, 9.2):
        p.append(part(ring([(20, l), (f, l), (f, r), (20, r), (20, r - .9), (f - .9, r - .9), (f - .9, l + .9), (20, l + .9)]), z, z + .8))
    outline = ring([(-33.2, -32), (19.4, -32), (19.4, -16.5), (26.2, -16.5), (26.2, -1.9), (20, -1.9), (20, 29), (-3, 29), (-3, 39),
                    (-48.5, 39), (-48.5, 9.3), (-33.5, 9.3), (-33.2, -19.6)])
    # From the plaza: the spreading roof over the white frame, the tall block on the right.
    mark = ['..#######..',
            '...#####.##',
            '....###..##',
            '###########',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###########',
            '###.#.#.###',
            '###.#.#.###']
    return {'o': [outline], 'p': p, 'v': 310, 'g': mark}
