"""Jeonju National Museum (opened 26 October 1990).

A long pale stone hall that faces east under tiled roofs: in the middle a tall gabled roof over a porch of four columns,
to each side a lower wing whose roof is cut flat along the top. Flat-roofed rooms stand before and behind the wings. South
of it the children's museum: a long flat-roofed building crossed by one great tilted roof that comes down over its door.
Plans: OpenStreetMap's outline for the main building; the children's museum, which the map lacks, is read off the Esri
aerial and moved 5 m to agree with the main building, so its place is good to a few metres. Seen: the main front, the
children's museum's door (Wikimedia Commons) and the museum's own view from the air. No height is published. Measured off
those against people, doors and the 26 m porch: main eave 9 m, ridge 16.5 m; wings 8.5 and 12.5 m; tilted roof 7.5 to 14 m.
The flat rooms' heights are guesses. The roof ornaments, the cafe, the gate and the outbuildings behind are left out.
`along` runs east to the front (bearing 102) from the pin, `out` runs south.
"""


def draw(h):
    s = h.site(102, 35.801, 127.0897)
    p = []

    def add(ring, base, top, roof=0, shape='', falls=None):
        p.append([[ring], base, top, roof, shape, falls, 0])

    # The middle: the hall, the porch's columns with the beam across them, the great roof with its ridge along the front.
    add(s.box(-18, 13.5, -51, -24), 0, 9)
    for o in (-49.4, -41.5, -33.5, -25.6):
        add(s.circle(18.6, o, 0.8, 10), 1.2, 9)
    add(s.box(13.5, 19.6, -50.6, -24.4), 0, 1.2)
    add(s.box(13.5, 19.4, -50.2, -24.8), 7, 9)
    add(s.box(19.6, 22, -47, -28), 0, 0.8)
    add(s.box(22, 24.4, -47, -28), 0, 0.4)
    add(s.box(0.5, 21, -52, -23), 9, 16.5, 6.9, 'skillion', 102)
    add(s.box(-20, 0.5, -52, -23), 9, 16.5, 6.9, 'skillion', 282)
    # The wings: walls, the two slopes and the flat top between them.
    for o0, o1 in ((-80.5, -52), (-23, 3.5)):
        add(s.box(-14.5, 13, o0 + (1 if o0 < -60 else 0), o1 - (1 if o1 > 0 else 0)), 0, 8.5)
        add(s.box(1.5, 14.5, o0, o1), 8.5, 12.5, 3.6, 'skillion', 102)
        add(s.box(-7, 1.5, o0, o1), 8.5, 12.3)
        add(s.box(-16, -7, o0, o1), 8.5, 12.5, 3.6, 'skillion', 282)
    # The flat rooms: behind the middle, at the ends, and the two that flank the forecourt.
    add(s.box(-38, -18, -53.3, -22), 0, 7)
    add(s.box(-34.3, -14.5, -62.5, -53.3), 0, 5)
    add(s.box(3.5, 19, 2.5, 10.3), 0, 5)
    add(s.box(13, 23.7, -82.6, -52.5), 0, 5)
    add(s.box(23.7, 44, -72, -52.6), 0, 5)
    add(s.box(35.8, 44.2, -79.5, -72), 0, 5)
    add(s.box(13, 41, -17.7, 4.9), 0, 5)
    # The children's museum: the long block, the lower rooms west of it, the tall box, then the tilted roof on its columns.
    add(s.box(26, 85, 38, 52), 0, 9.5)
    add(s.box(13, 26, 32, 52), 0, 6)
    add(s.box(6, 48, 23.5, 32), 0, 8)
    add(s.box(36, 46, 32, 42), 0, 13)
    add(s.box(50, 72, 28, 38), 0, 7)
    for a in (54.5, 63.5, 72.5):
        add(s.circle(a, 25.6, 0.6, 10), 0, 7)
    add(s.ring([(50, 24), (77, 24), (72, 45), (45, 45)]), 7, 14, 6.4, 'skillion', 12)
    o = [(44.5, -79.4), (35.9, -79.7), (35.7, -71.7), (23.5, -72.1), (23.9, -82.5), (10.2, -83), (10, -79.8), (-14.5, -79.8), (-14.5, -62.5),
         (-34.3, -62.5), (-34.5, -53.3), (-38, -53.3), (-38, -22), (-14.5, -22), (-14.5, 2.8), (3.6, 3.5), (3.5, 10.3), (19, 10.3), (19, 4.9),
         (41, 4.9), (41, -17.7), (17, -17.7), (17, -24), (21.3, -24), (21.3, -51), (17, -51), (17.2, -55.9), (43.6, -52.5)]
    o2 = [(6, 23.5), (77, 24), (74, 38), (85, 38), (85, 52), (13, 52), (13, 32), (6, 32)]
    # The front: the tall tiled roof between the two lower ones, the four columns.
    mark = ['...#####...',
            '...#####...',
            '..#######..',
            '###########',
            '###########',
            '...#.#.#...',
            '####.#.####',
            '###########']
    return {'o': [s.ring(o), s.ring(o2)], 'p': p, 'v': 285, 'g': mark}
