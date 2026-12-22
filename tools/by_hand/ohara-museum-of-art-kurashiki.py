"""Ohara Museum of Art, main building (本館), Kurashiki (Yakushiji Kazue, 1930; east wing added later).

The 1930 gallery with the Greek-temple front: a portico in antis, two Ionic columns between square corner piers, under
a low pediment, facing north-northeast across the Kurashiki River to the Imabashi bridge. Sources: OpenStreetMap's
outline of 大原美術館 本館 (way 276244456), whose 13.2 m front edge is the portico (the footpath from the bridge ends at
its middle) and whose eastern part, set back behind a 2.9 m glazed joint, is the wing seen through the glass beside the
left pier; photographs on Wikimedia Commons ("Kurashiki Ohara Art Museum02nt3200.jpg", "Ohara Museum of Art 20190324.jpg",
"Chuo - panoramio (24).jpg", the 1934 view "大原美術館（1934年）.jpg"); ja.wikipedia (architect, two storeys, Ionic
order). No heights are published: the cornice at about 10 m and the pediment's peak at 12 m are scaled from visitors on
the steps; the portico's depth (3.5 m), the column size and the east wing's 8 m are estimates.
`along` runs along the front from its west corner to the east; `out` runs back from the front into the building.
"""


def draw(h):
    s = h.site(110.5, 34.596299, 133.7706313)
    part = h.part
    p = []
    # The temple front: steps, two corner piers, two Ionic columns, the entablature over them.
    p.append(part(s.box(1.9, 11.3, -2.6, 0.0), 0, 1.0))
    p.append(part(s.box(0.0, 13.2, 0.0, 3.5), 0, 1.0))
    p.append(part(s.box(0.0, 1.9, 0.0, 3.5), 1.0, 8.4))
    p.append(part(s.box(11.3, 13.2, 0.0, 3.5), 1.0, 8.4))
    for a in (4.9, 8.3):
        p.append(part(s.circle(a, 1.0, 0.55, 16), 1.0, 8.4))
    p.append(part(s.box(0.0, 13.2, 0.0, 3.5), 8.4, 10.0))
    # The gallery behind the portico, two storeys under the same eaves.
    p.append(part(s.box(0.0, 13.2, 3.5, 29.2), 0, 10.0))
    # One gabled roof over front and gallery, its ridge running back from the pediment.
    p.append(part(s.box(-0.3, 13.5, -0.3, 29.2), 10.0, 12.0, 2.0, 'gabled'))
    # The glazed joint, set back, and the east wing behind it.
    p.append(part(s.box(13.2, 16.1, 7.0, 29.2), 0, 7.0))
    p.append(part(s.box(16.1, 27.7, 0.9, 29.2), 0, 8.0))
    o = s.ring([(0.0, 0.0), (13.2, 0.0), (13.2, 7.0), (16.1, 7.0), (16.1, 0.9), (27.7, 0.9), (27.6, 29.2),
                (8.1, 29.2), (4.6, 29.3), (-0.1, 29.1)])
    # Its mark: the temple front, pediment over two piers and two columns.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '##.#...#.##',
            '##.#...#.##',
            '##.#...#.##',
            '##.#...#.##',
            '###########']
    # The portico faces north-northeast; the camera looks back at it, south-southwest, from the bridge.
    return {'o': [o], 'p': p, 'v': 200, 'g': mark}
