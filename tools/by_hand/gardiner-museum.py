"""Gardiner Museum, 111 Queen's Park, Toronto (Keith Wagland, 1984; rebuilt with a third floor by KPMB, 2006).

The footprint is OpenStreetMap's; the roofs inside it are measured from the City of Toronto's orthophotographs of 2018
and 2021 (8 cm to the pixel), and the volumes come from three photographs of the Queen's Park front on Wikimedia Commons
(GardinerMuseum.jpg, Gardiner Museum 2013.jpg, Gardiner Museum, Toronto (30397622482).jpg). Heights are estimates: the
front box and the roof slab, whose widths the orthophotographs give, set the scale of the photographs.
`along` runs up Queen's Park (bearing 344), `out` runs away from the street.
"""


def draw(h):
    s = h.site(344, 43.66815, -79.3932)
    part, box = h.part, s.box
    p = [
        # The body, three floors, and the slightly higher roof over its middle.
        part(box(-16.2, 3.4, -1.3, 23.9), 0, 12.8),
        part(box(3.4, 10.7, 3.0, 23.9), 0, 12.8),
        part(box(10.7, 18.4, 5.9, 23.9), 0, 12.8),
        part(box(-12.6, 18.4, 5.4, 23.9), 12.8, 13.8),
        # The ground floor under the front, dark and set back.
        part(box(-16.6, -5.3, -11.0, -1.3), 0, 3.7),
        # The posts under the box.
        part(box(-17.9, -16.8, -18.4, -17.2), 0, 3.4),
        part(box(-13.0, -11.9, -18.4, -17.2), 0, 3.4),
        # The box that stands out over the door: a deep frame round its window, the terrace on its roof.
        part(box(-18.3, -11.4, -18.9, -1.3), 3.4, 8.2),
        part(box(-18.3, -11.4, -19.8, -18.9), 3.4, 3.9),
        part(box(-18.3, -11.4, -19.8, -18.9), 7.7, 8.2),
        part(box(-18.3, -17.7, -19.8, -18.9), 3.9, 7.7),
        part(box(-12.0, -11.4, -19.8, -18.9), 3.9, 7.7),
        # The louvred block beside it and the glazed room behind the terrace, under one stone roof slab.
        part(box(-11.4, -5.4, -14.5, -1.3), 3.7, 12.0),
        part(box(-15.4, -11.4, -12.0, -1.3), 8.2, 12.0),
        part(box(-16.7, -5.4, -14.5, -1.3), 12.0, 12.8),
        # The stone boxes that step back to its left.
        part(box(-5.4, 0.6, -13.2, -1.3), 0, 3.7),
        part(box(-5.4, 0.6, -12.0, -1.3), 3.7, 7.0),
        part(box(-5.4, 0.6, -7.4, -1.3), 7.0, 9.6),
    ]
    outline = s.ring([(18.4, 5.9), (18.4, 23.9), (-16.2, 23.9), (-16.2, 12.3), (-18.3, 12.3), (-18.3, -19.8), (-11.4, -19.8),
                      (-11.4, -13.2), (0.6, -13.2), (0.6, -1.3), (3.4, -1.3), (3.4, 3.0), (10.7, 3.0), (10.7, 5.9)])
    # The front: the louvred block under its slab, the terrace, and the framed box on its posts.
    mark = ['..########.',
            '..####...#.',
            '..####.....',
            '..####.....',
            '##.########',
            '##.##.....#',
            '...##.....#',
            '#####.....#',
            '#..########',
            '#....#...#.',
            '#....#...#.']
    return {'o': [outline], 'p': p, 'v': 74, 'g': mark}
