"""National Museum of History, Nanhai Road, Taipei, beside the Botanical Garden (reopened after rebuilding, February 2024).

A palace-style building of red walls and green tiled roofs: a tall middle block under a double-eaved hip-and-gable roof, a
two-storey porch of six red columns between white walls before it, and long lower wings with tiled front eaves, each
carrying a smaller roofed storey set back. From visitors' photographs on taiwantravelblog.com (the porch from the front,
the east wing and its new glass front from the porch) and Esri's satellite picture. The ground follows
OpenStreetMap's outline, turned to one straight front; the roofs are read off the satellite picture, which lies about 5 m further
south and leans. No height is published: the porch eaves (9.5 m) and wing eaves (7.5 m) are measured against people in
the photographs; the ridge of the middle block (22.5 m) and the upper storeys of the wings are estimated. The back, towards
the lotus pond, is seen only from above. `along` runs 74 degrees, `out` runs 164 degrees, to the street front.
"""


def draw(h):
    s = h.site(74, 25.031571183, 121.51119606)
    p = []

    def add(a0, a1, o0, o1, base, top, roof=0, shape='', down=None):
        q = h.part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = down
        p.append(q)

    # The wings: a flat roof behind a sloping front of tiles, and a smaller storey set back on each.
    add(-44, -20, -5, 9, 0, 9.6)
    add(-44, -20, 9, 13.6, 0, 9.6, 2.2, 'skillion', 164)
    add(10, 36, -5, 9, 0, 9.6)
    add(10, 36, 9, 13.6, 0, 9.6, 2.2, 'skillion', 164)
    add(-40, -24.5, -7, 5, 0, 15.6, 3, 'hipped')
    add(16.5, 30.5, -7, 5, 0, 15.6, 3, 'hipped')
    add(30.5, 36.4, -5, 5, 0, 12)
    add(-31.2, -20, -13, -5, 0, 10)
    add(10, 16, -14.5, 5, 0, 14)
    # The glass fronts added before the wings.
    add(-42, -18, 13.6, 16.6, 0, 4.3)
    add(10, 34, 13.6, 16.6, 0, 4.3)
    # The middle block and its two tiers of eaves.
    add(-21, 11, -13.2, 13, 0, 14.5, 2.6, 'hipped')
    add(-19, 9, -11.2, 10, 0, 17)
    add(-21, 11, -13, 11.5, 17, 20, 2.6, 'hipped')
    add(-17, 7, -7.5, 6, 18.8, 22.5, 3.2, 'gabled')
    # The porch: white walls at the sides, six columns, a tiled roof.
    add(-17, -13.4, 13, 17, 0, 9.5)
    add(3.4, 7, 13, 17, 0, 9.5)
    for i in range(6):
        a = -13 + 16 * i / 5
        add(a - 0.4, a + 0.4, 16, 16.8, 0, 9.5)
    add(-18.5, 8.5, 9, 18.4, 9.5, 13.6, 3.6, 'hipped')
    add(-12.5, 2.5, 16.8, 18.6, 0, 0.6)
    o = s.ring([(-44, 13.6), (-44, -5), (-40, -7), (-31.2, -7), (-31.2, -13.2), (10, -13.2), (10, -14.5), (16, -14.5), (16.5, -7), (30.5, -7), (36.4, -5),
                (36, 13.6), (34, 16.6), (8.5, 16.6), (7, 18.4), (-17, 18.4), (-18.5, 16.6), (-42, 16.6)])
    mark = ['...#####...',
            '..#######..',
            '.#########.',
            '...#####...',
            '..#######..',
            '###########',
            '.##.#.#.##.',
            '###.#.#.###',
            '###.#.#.###',
            '###########']
    return {'o': [o], 'p': p, 'v': 330, 'g': mark}
