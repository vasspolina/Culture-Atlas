"""Fort Frederik, Frederiksted, St. Croix: the Danish fort of 1752 to 1760 on the shore north of the town, red
plastered masonry, a museum of the Virgin Islands government. One-storey ranges with flat roofs close a court shaped
like a trapezium; a bastion stands at the north-west and the south-west corner, an arrowhead ravelin points inland
from the east range, and the two-storey commandant's quarters rise in the middle of the sea front. West of it lies
the sea battery: a zigzag parapet above the beach.

Plan and heights are measured from the USGS laser scan of 2018 (PR_PRVI_VI_B2), which fits OpenStreetMap's outline
of the fort (way 253996422, "Fort Frederik") to 1 to 4 m: court at 2.1 m above the sea, range roofs 4.1 to 4.6 m
above the court, the commandant's quarters 8.1 m, the battery parapet 1.8 m above its own platform. Photographs from
the sea and from the air (Alamy, Getty, NPS, heritage.vi, all captioned Fort Frederik) show the same massing. The low
walled yard inside the court is drawn as its two roofed strips. The shed north of the fort is left out.
`along` runs east, `out` runs south; the sea is at low `along`.
"""


def draw(h):
    s = h.site(90, 17.715256, -64.883453)
    part, ring = h.part, s.ring
    R = 4.3
    nw = [(-27.5, -21.5), (-12, -20), (-12, -9), (-23.5, -9)]
    north = [(-12, -16.5), (18, -19.8), (14.5, -13.5), (-8.5, -11), (-8.5, -6.5), (-18.5, -6.5), (-18.5, -9), (-12, -9)]
    east = [(18, -19.8), (20, -0.5), (27, 0.5), (21, 10), (20.5, 19.5), (14.5, 16), (14.5, -13.5)]
    south = [(-8.5, 16), (14.5, 16), (20.5, 19.5), (-8.5, 20)]
    sw = [(-20, 12.5), (-8.5, 12.5), (-8.5, 28.5), (-20, 28.5)]
    p = [part(ring(q), 0, R) for q in (nw, north, east, south, sw)]
    p.append(part(s.box(-18.5, -10, -6.5, 12.5), 0, 8.2))            # the commandant's quarters
    p.append(part(s.box(-3, 10, 1.5, 6), 0, 2.7))                     # the low strips in the court
    p.append(part(s.box(10, 14.5, 1.5, 12), 0, 3.8))
    # The sea battery: its parapet, 4 m thick on the sea side, thinner at the two ends.
    line = [(-38.5, -31), (-39, -28), (-50.5, -25.5), (-45, -8.5), (-51.5, 9), (-38.5, 20), (-38.5, 37), (-22.5, 36.5)]
    for i in range(len(line) - 1):
        (a, b), (c, d) = line[i], line[i + 1]
        w = 4 if 1 <= i <= 4 else 1.2
        n = ((c - a) ** 2 + (d - b) ** 2) ** .5
        nx, ny = -(d - b) / n * w, (c - a) / n * w
        if nx < 0 and 1 <= i <= 4:
            nx, ny = -nx, -ny
        p.append(part(ring([(a, b), (c, d), (c + nx, d + ny), (a + nx, b + ny)]), 0, 1.8))
    o = ring([(-27.5, -21.5), (-12, -20), (-12, -16.5), (18, -19.8), (20, -0.5), (27, 0.5), (21, 10), (20.5, 19.5),
              (-8.5, 20), (-8.5, 28.5), (-20, 28.5), (-20, 12.5), (-18.5, 12.5), (-18.5, -9), (-23.5, -9)])
    mark = ['...........',
            '...........',
            '...#####...',
            '...#.#.#...',
            '...#####...',
            '####.#.####',
            '###########',
            '...........',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    return {'o': [o], 'p': p, 'v': 90, 'g': mark}
