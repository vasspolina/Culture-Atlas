"""Site of the First National Congress of the CPC, 76-78 Xingye Road, Shanghai (shikumen row houses of about 1920; the
neighbouring 70-74 restored to match in 1952; a shikumen-style extension at 82-88, west of the site, in 1999).

This is the old site only. The 2021 memorial hall stands across Huangpi South Road, at the southeast corner of the
junction (OpenStreetMap way 435452367), not joined to it, and is not drawn here.

Sources: OpenStreetMap way 372180467 (named for the site, 2 levels), whose rectangle, 52.9 m along Xingye Road by
26.5 m deep, matches the whole block in Esri World Imagery; the imagery, which shows the block split by a narrow lane
into an east half (the original row facing Xingye Road with a second row of houses behind it, rounded corner on Huangpi
South Road) and a west half (two gabled ranges with a flat middle and two skylights: the 1999 extension, whose published
footprint of 715 m2 is this half's size); the Chinese Wikipedia article for the house numbers, the dates and the
extension; and Wikimedia Commons photographs of the front from Xingye Road and the side ("中共一大会址正面2021 (1).jpg",
"中共一大会址侧面2021 (1).jpg"). Published: the numbers, dates, the extension's footprint. Estimated from the photographs
(door width taken as 1.5 m): the courtyard wall along the street 5.8 m high, the two-storey houses behind it 7 m to the
eaves with a low tiled roof to about 9.5 m; the lane, row depths and the flat middle from the imagery.

`along` runs west along Xingye Road from the block's southeast corner (Xingye Road at Huangpi South Road); `out` runs
north, away from Xingye Road, into the block.
"""


def draw(h):
    s = h.site(253.7, 31.2220152, 121.4709987)
    part = h.part
    L, D = 52.9, 26.5
    p = []
    # The east half: the original houses. Along the street, the high courtyard wall with the four stone-framed gates.
    p.append(part(s.box(0, 24.5, 0, 2.6), 0, 5.8))
    # The front row of two-storey houses behind their courtyards, ridge along the street.
    p.append(part(s.box(0, 24.5, 2.6, 13.0), 0, 9.5, 2.5, 'gabled'))
    # The low back wings between the two rows.
    p.append(part(s.box(0, 24.5, 13.0, 16.4), 0, 4.6))
    # The back row on the lane, its end wall on Huangpi South Road as high as the front row.
    p.append(part(s.box(0, 24.5, 16.4, D), 0, 9.5, 2.5, 'gabled'))
    # The west half, the 1999 extension: two gabled ranges, front and back, and a flat middle with two skylights.
    p.append(part(s.box(26.0, L, 0, 10.2), 0, 9.8, 2.8, 'gabled'))
    p.append(part(s.box(26.0, L, 10.2, 16.2), 0, 5.6))
    p.append(part(s.box(31.5, 34.5, 11.7, 14.7), 5.6, 6.8))
    p.append(part(s.box(42.0, 45.0, 11.7, 14.7), 5.6, 6.8))
    p.append(part(s.box(26.0, L, 16.2, D), 0, 9.8, 2.8, 'gabled'))
    o = s.box(0, L, 0, D)
    # Its mark: one shikumen gate under its arched pediment in the street wall, the house's eaves behind.
    mark = ['...........',
            '###########',
            '...........',
            '....###....',
            '..##...##..',
            '.#########.',
            '.#.#...#.#.',
            '.#.#...#.#.',
            '.#.#...#.#.',
            '.#.#...#.#.',
            '###########']
    # Seen from Xingye Road: the front faces south-southeast, so the camera looks north-northwest.
    return {'o': [o], 'p': p, 'v': 344, 'g': mark}
