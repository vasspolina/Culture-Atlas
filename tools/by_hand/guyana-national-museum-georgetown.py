"""Guyana National Museum, North Road, Georgetown: a two-storey modern block with a raised entrance bay and a low west wing.

Reopened here on 28 July 1951 (Wikipedia); no source read names an architect. The outer rectangle (57 by 29 m) is
OpenStreetMap's. How it divides, and the forecourt cut out of its south side, are read from Esri's aerial picture, moved
4 m east to fit. Two photographs show the south side: heights are scaled from a door and people, good to about 1 m:
entrance bay 9.6 m, east wing 8.7 m, west wing 6.4 m. The roofs, metal behind parapets, are drawn flat. The north side
and the east end were seen only from above and are estimates.

`along` runs east-south-east, `out` south-south-west to the entrance.
"""


def draw(h):
    s = h.site(105.1, 6.8134, -58.1657)
    p = []

    def box(a0, a1, o0, o1, base, top):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def walled(a0, a1, o0, o1, roof, top):              # a roof behind its parapet
        box(a0, a1, o0, o1, 0, roof)
        ring, hole = s.box(a0, a1, o0, o1), s.box(a0 + 0.4, a1 - 0.4, o0 + 0.4, o1 - 0.4)
        p.append([[ring, hole[::-1]], roof, top, 0, '', None, 0])

    walled(-33.1, -20.5, -18.1, 10.6, 6.0, 6.4)
    # Entrance bay: walls either side of the tall recessed window over the door, lintel above.
    box(-20.5, -11.0, -18.1, 5.6, 0, 9.0)
    box(-20.5, -18.6, 5.6, 6.6, 0, 9.0)
    box(-12.6, -11.0, 5.6, 6.6, 0, 9.0)
    box(-18.6, -12.6, 5.6, 6.6, 7.7, 9.0)
    for a in (-17.2, -15.75, -14.3):
        box(a, a + 0.3, 5.6, 6.3, 3.6, 7.7)
    box(-18.6, -12.6, 5.6, 6.3, 2.9, 3.6)
    box(-20.8, -10.7, -18.1, 6.9, 9.0, 9.6)
    # East wing: two rows of louvred windows between piers.
    walled(-11.0, 24.1, -18.1, 5.5, 8.3, 8.7)
    for base, top in ((0, 1.2), (3.4, 5.0), (7.0, 8.7)):
        box(-11.0, 24.1, 5.5, 6.0, base, top)
    for i in range(10):
        a = -11.0 + i * 3.84
        box(a, a + 0.54, 5.5, 6.0, 0, 8.3)
    outline = [(-33.1, -18.1), (24.1, -18.1), (24.1, 6.0), (-11.0, 6.0), (-11.0, 6.6), (-20.5, 6.6), (-20.5, 10.6), (-33.1, 10.6)]
    mark = ['...####....',
            '...#..#####',
            '...#..#...#',
            '####..#####',
            '#######...#',
            '####..#####',
            '####..#####']
    # From the forecourt on the south, as in the photographs.
    return {'o': [s.ring(outline)], 'p': p, 'v': 350, 'g': mark}
