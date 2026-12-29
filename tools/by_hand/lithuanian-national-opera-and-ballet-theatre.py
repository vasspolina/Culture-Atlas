"""Lithuanian National Opera and Ballet Theatre, A. Vienuolio g. 1, Vilnius (Elena Nijole Buciute, opened 1974; pages
on the theatre quoted by a web search): a glass and red brick block under a deep dark metal cornice,
white windowless boxes hung on its two long sides, and the stage tower rising through the roof between two ribbed walls.

Sources: OpenStreetMap way 24569635 for the plan; Flickr photographs from the south-east corner, from the street on the
east and from across the river to the north (the tower with the display screen on its north face); Esri World Imagery
from above, in which the roofs lean about 10 m east of the mapped walls, the map's position being kept. No height is
published. The roof at 20 m comes from the storeys and people in the corner photograph and the shadow; the tower top at
36 m and its place on the roof from the photograph across the river, scaled by the mapped north front of 50 m. Both are
good to about 2 m. The white boxes (3.4 to 14.5 m) are scaled from the corner photograph; the west one was seen only from
above and at the edge of one photograph, so its height is a guess. The ground falls to the east; it is drawn level.

`along` runs east-south-east (bearing 103.7), `out` runs south-south-west with the long sides; the record's pin is on the
building.
"""


def draw(h):
    s = h.site(103.7)
    part, box = h.part, s.box
    p = []
    # The block, and its cornice leaning out in two steps.
    p.append(part(box(-14.0, 33.2, -40.0, 47.2), 0, 15.8))
    p.append(part(box(-15.6, 34.8, -41.6, 48.8), 15.8, 18.6))
    p.append(part(box(-14.9, 34.1, -40.9, 48.1), 18.6, 20.0))
    # The brick piers of the south front.
    for i in range(14):
        a = -12.2 + i * 3.1
        p.append(part(box(a, a + .9, 47.2, 48.3), 0, 15.8))
    # The white box on the east side, on columns, with its dark rim.
    p.append(part(box(33.2, 41.5, -2.3, 41.0), 3.4, 13.6))
    p.append(part(box(33.2, 41.9, -2.7, 41.4), 13.6, 14.5))
    for i in range(8):
        p.append(part(box(38.0, 39.0, 0 + i * 5.4, 1.0 + i * 5.4), 0, 3.4))
    # The glazed foyer's balcony north of it.
    p.append(part(box(33.2, 36.5, -38.0, -2.7), 2.6, 3.8))
    # The west wing and the passage to it.
    p.append(part(box(-34.9, -20.5, -2.6, 40.5), 0, 14.0))
    p.append(part(box(-20.5, -14.0, -2.6, 40.5), 0, 9.0))
    # The stage tower: the white middle with the screen on its north face, and five battered ribs on either side.
    p.append(part(box(8.5, 25.0, 3.5, 23.0), 20.0, 34.0))
    p.append(part(box(11.0, 23.0, 3.0, 3.5), 24.0, 32.0))
    for i in range(5):
        o0 = 2.5 + i * 4.2
        for a0, a1, d in ((3.0, 9.0, 1), (24.6, 30.6, -1)):
            lo = (a0, a1)
            for z0, z1, k in ((20.0, 25.4, 0), (25.4, 30.8, .5), (30.8, 36.0, 1.0)):
                x0, x1 = (lo[0] + k, lo[1]) if d == 1 else (lo[0], lo[1] - k)
                tip = (x0, x1) if d == 1 else (x1, x0)
                p.append(part(s.ring([(tip[1], o0), (tip[0] + d * 1.6, o0), (tip[0], o0 + 1.3), (tip[0], o0 + 2.7), (tip[0] + d * 1.6, o0 + 4.0), (tip[1], o0 + 4.0)]), z0, z1))
    o = s.ring([(-15.5, -41.6), (34.8, -41.6), (34.8, -2.3), (41.5, -2.3), (41.5, 41.0), (34.8, 41.0), (34.8, 48.8), (-15.5, 48.8),
                (-15.5, 40.5), (-34.9, 40.5), (-34.9, -2.6), (-15.5, -2.6)])
    # The ribbed tower over the dark cornice, the piers and the white box.
    mark = ['....#.#.#..',
            '.#..#.#.#..',
            '.#..#####..',
            '.#######...',
            '###########',
            '###########',
            '#.#.#.#####',
            '#.#.#.#####',
            '#.#.#.#####',
            '#.#.#.#.#.#']
    return {'o': [o], 'p': p, 'v': 325, 'g': mark}
