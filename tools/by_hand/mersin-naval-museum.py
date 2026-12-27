"""Mersin Naval Museum, Adnan Menderes Boulevard, Yenisehir, opened in 2011: low white wings round a courtyard, a raised
entrance building with two sail-shaped fins at its west end, and a long canopy on posts across the front.

The record's pin stood in another part of the town, about 3.3 km to the north-east; the museum is mapped by name in
OpenStreetMap (way 830804708, one plain rectangle) beside the archaeological museum. The plan is measured on Esri's
satellite picture (about 0.5 m a pixel). The front was seen in three photographs (essizmersin.com, imdgkod.org,
turkishmuseums.com). No height is published: the entrance building is taken as two storeys, 7 m, and the rest is set
against it by the photographs and by the shadows: fins about 11 m, canopy 5.4 m, wings about 4.5 m. The north side was
seen only from above.
`along` runs east down the front (80.6 degrees); `out` runs south, towards the boulevard and the sea.
"""


def draw(h):
    s = h.site(80.6, 36.78134, 34.60011)
    part, box = h.part, s.box
    w = 4.5
    p = [
        part(box(-35.3, -18, -27, -4.7), 0, w),                 # north-west block
        part(box(-18, 17, -21, -3), 0, w),                      # the middle hall, with a shallow bay to the court
        part(box(-14.6, 14.6, -3, 0.4), 0, w),
        part(box(17, 34.6, -27, 12.6), 0, w),                   # east wing
        part(box(28.4, 36, 12.6, 22), 0, w),
        part(box(-15, 16, -14.6, -13.8), w, w + 0.8),           # skylight strips on the middle hall
        part(box(-15, 16, -11.2, -10.4), w, w + 0.8),
        part(box(-30.6, -21.2, -4.7, 17), 0, 6),                # west wing, two storeys
        part(box(-31, -20.8, -5, 19), 6, 6.5),
        # The entrance building: open on posts below, a bowed balcony and a glazed room above, a deep roof slab.
        part(box(-30.4, -29, 17, 24), 0, 6),
        part(box(-13.4, -12, 21.5, 24), 0, 6),
        part(box(-29, -13.4, 17, 22.6), 4.6, 6),
        part(s.ring([(-29, 17), (-29, 22.4), (-26, 23.8), (-21.2, 24.5), (-16.4, 23.8), (-13.4, 22.4), (-13.4, 17)]), 2.9, 4.6),
        part(box(-32, -11, 17, 25), 6, 7.2),
        part(box(-11, -4, 19.4, 24.4), 6.1, 7),                 # the slab runs on east over the lower canopy
    ]
    for x in (-27.5, -23.4, -19, -14.9):
        for y in (18, 22):
            p.append(part(box(x - 0.3, x + 0.3, y - 0.5, y + 0.5), 0, 2.9))
    # The canopy with its posts and the guard room under its west end.
    p.append(part(box(-7, 27.4, 19, 24.6), 4.7, 5.4))
    p.append(part(box(18.8, 27.4, 9.4, 19), 4.7, 5.4))
    p.append(part(box(-5.5, 1.5, 19.6, 24), 0, 3.3))
    for x in (-5, 1, 5.5, 10, 14.5, 19, 26):
        p.append(part(box(x - 0.3, x + 0.3, 23.3, 24.1), 3.3 if x < 2 else 0, 4.7))
        if x > 2:
            p.append(part(box(x - 0.3, x + 0.3, 19.6, 20.4), 0, 4.7))
    # The two sails: upright on their east edge, curving away to the west.
    for x1, y, wide, top in ((-30.6, 18.6, 5.2, 11.2), (-29.6, 24.3, 3.0, 8.4)):
        n = 6
        for i in range(n):
            z0, z1 = round(top * i / n, 2), round(top * (i + 1) / n, 2)
            t = (i + 0.5) / n
            p.append(part(box(x1 - wide * (1 - t ** 2.2), x1, y - 0.35, y + 0.35), z0, z1))
    outline = [(-35.3, -27), (-18, -27), (-18, -21), (17, -21), (17, -27), (34.6, -27), (34.6, 12.6), (36, 12.6), (36, 22),
               (27.4, 22), (27.4, 24.6), (-35.8, 24.6), (-35.8, 18), (-30.6, 18), (-30.6, -4.7), (-35.3, -4.7)]
    # The sail at the west end of the entrance building, the long low canopy on posts.
    mark = ['..#........',
            '..#........',
            '.##........',
            '.##........',
            '.#######...',
            '###...#####',
            '#######.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [s.ring(outline)], 'p': p, 'v': 12, 'g': mark}
