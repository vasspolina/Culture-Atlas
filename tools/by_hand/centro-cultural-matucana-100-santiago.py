"""Centro Cultural Matucana 100, Santiago: brick state storehouses beside the railway, turned into an arts centre from
2001, with Martin Hurtado's timber theatre of 2004 (13.cl, City Tour) built inside the walls of the southern one.

The outlines of the theatre, the long storehouse and the bent one at the north end are OpenStreetMap's; all three stand
within the centre's mapped grounds. The bowed west side of the hall, the step in its roof and the ridge of the
storehouse are placed on an aerial photograph (Esri World Imagery). The glazed front with its deep eave, the brick end
wall with the arched door, the timber hall rising behind and the stone loading platform are from photographs on Flickr
and in the 13.cl programme. No height is published: the brick end wall, about 9 m, was worked out from a photograph
against its known length, and the others are estimates scaled from it. The tent and the small buildings on the street
are left out. The far side of the storehouses was seen only from above.
`along` runs north (354 degrees), `out` runs east to Matucana; the origin is inside the theatre.
"""


def draw(h):
    s = h.site(354, -33.44527778, -70.68)
    part, box, ring = h.part, s.box, s.ring

    def way(pts):
        r = [s.at(*s.of([-70.68 + e / s.k, -33.44527778 + n / 111320])) for e, n in pts]
        return r + [r[0]]

    def slope(r, base, top, roof, down):
        return [[r], base, top, roof, 'skillion', down, 0]

    theatre = box(-26.2, 15.8, -6.2, 24.3)
    store = way([(-7.5, 17), (8, 18.3), (2.1, 93.8), (-14.7, 95.3)])
    bent = way([(0.8, 103.6), (11.3, 114.1), (2.7, 122.7), (-17.4, 121.1), (-16.6, 110.9), (-7.2, 111.6)])
    p = [
        # The theatre: old brick walls on the west and north, a low roof along the west.
        part(box(-26.2, 15.1, -6.2, -5.5), 0, 7.2),
        part(box(-26.2, 15.1, -5.5, 4), 0, 6.4),
        part(box(15.1, 15.8, -6.2, 8), 0, 7.2),
        part(box(15.1, 15.8, 8, 24.3), 0, 9.2),
        part(box(10.6, 15.1, 23.6, 24.3), 0, 9.2),
        # The arched door in the end wall.
        part(box(15.8, 16.1, 15.4, 18.6), 1, 6.4),
        # The timber hall with its bowed west side.
        part(ring([(-26, -1), (-19, -0.6), (-12, -0.4), (-6, 0), (0, 0.8), (6, 1.9), (12, 3.3), (12, 8.9), (-26, 7.8)]), 0, 12.2),
        # The foyer behind the glass, under one roof that falls to the street and overhangs it.
        part(box(-26, 14.6, 8, 22.6), 0, 7.6),
        slope(box(-26.2, 10.4, 7.9, 24.6), 7.6, 10.6, 2.6, 84),
        slope(box(10.4, 15.1, 8.9, 23.6), 7.6, 10.4, 2.4, 84),
        # The loading platform in front of it.
        part(box(-26, 18, 24.3, 27), 0, 1.0),
        # The two storehouses.
        part(store, 0, 10.2, 3.8, 'gabled'),
        part(way([(8, 18.3), (10.6, 18.5), (4.7, 94), (2.1, 93.8)]), 0, 1.0),
        part(way([(-17.4, 121.1), (-16.6, 110.9), (-4.6, 111.9), (-5.4, 122.1)]), 0, 8.6, 3, 'gabled'),
        part(way([(0.8, 103.6), (11.3, 114.1), (2.7, 122.7), (-5.4, 122.1), (-7.2, 111.6)]), 0, 8.6, 3, 'hipped'),
    ]
    # The posts of the glazed front.
    for i in range(12):
        a = -25.6 + i * 3.2
        p.append(part(box(a, a + 0.35, 22.6, 23), 1, 7.8))
    # The brick doors' piers along the storehouse, seen on its yard side.
    for i in range(8):
        f = (i + 0.5) / 8
        e, n = 8 - 5.9 * f, 18.3 + 75.5 * f
        p.append(part(way([(e, n - 0.5), (e + 0.5, n - 0.5), (e + 0.5, n + 0.5), (e, n + 0.5)]), 0, 6.2))
    # The brick end wall with its arched door, the hall behind it and the long glazed front.
    mark = ['....#####..',
            '...######..',
            '###########',
            '#.........#',
            '####...##.#',
            '##.......##',
            '#.#.#######',
            '#.#.###.###',
            '#.#.##...##',
            '#.#.##...##',
            '###########']
    return {'o': [theatre, store, bent], 'p': p, 'v': 228, 'g': mark}
