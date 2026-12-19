"""Field Museum of Natural History, Chicago (D. H. Burnham and Co., completed by Peirce Anderson of Graham, Anderson,
Probst and White; built 1915 to 1921, opened 2 May 1921).

There is no mapped file for this record. OpenStreetMap outlines the building well (way 24825537, "Field Museum", three
levels, no heights): a long white marble block, about 216 m east to west and 98 m north to south, with a central cross
range carrying the two temple porticoes, north (the main entrance, on Roosevelt Road) and south (towards Soldier
Field), and a low entrance block on the east end. The outline is kept as it is mapped. Sources: the mapped outline;
Esri World Imagery seen from above (the ranges around the two wings, the courts roofed over inside them with plant
rooms on them, the long glazed roof of Stanley Field Hall); a drone view of the south facade from Wikimedia Commons
(Field_Museum_N.jpg, 2022) and a night view of the north portico (Museo Field ... 2012-10-20, DD 08).

Published: Stanley Field Hall 300 by 70 ft (91 by 21 m), rising the full height of the building, which a 1921 museum
guide gives as about eighty feet (24 m) outside. Estimated from the photographs: the wing ranges and the cross range
24 to 24.5 m; the central range under the pediments, attic top 29.5 m, ridge 34.1 m (a classical pediment 4.6 m high
on a 36 m front); the end ranges with low pediments to 27 m; the roofed-over courts 21 m with plant rooms to 23 to
26 m; the caryatid porches beside each portico 8.5 m; the east entrance block 6 m, its glass lantern 9.5 m.

`along` runs east along the main facades (bearing 88.8, the building turned 1.2 degrees from the street grid);
`out` runs south. The north portico stands at out = -67, the south one at out = 69; Stanley Field Hall lies under the
central ridge, along = -31 to 5.
"""


def draw(h):
    s = h.site(88.8, 41.86622, -87.61689)
    part = h.part
    ring = [[-119.6, -50.1], [-100.6, -50.1], [-100.6, -47.2], [-41.2, -47.1], [-41.2, -61.1], [-30.8, -61.1],
            [-30.8, -62.9], [-30.6, -67.1], [5.4, -67.3], [5.4, -60.9], [15.9, -60.8], [15.9, -46.8], [76.1, -47.0],
            [76.2, -49.6], [94.8, -49.3], [95.3, -11.4], [109.5, -11.4], [109.5, -19.6], [114.1, -19.7], [113.9, -11.3],
            [119.4, -11.2], [119.3, 12.3], [113.5, 12.3], [113.3, 19.9], [109.6, 19.9], [109.6, 12.3], [95.5, 7.5],
            [95.1, 50.3], [76.0, 50.3], [76.1, 47.6], [15.6, 47.7], [15.6, 50.6], [15.4, 62.1], [5.1, 62.1], [4.9, 69.0],
            [-30.5, 68.7], [-30.5, 61.6], [-41.7, 61.9], [-41.6, 47.9], [-100.8, 47.9], [-100.8, 50.8], [-119.7, 50.9]]
    outline = [s.ring(ring)]
    p = []
    # The central cross range, beside the hall, from the north pylons to the south ones.
    p.append(part(s.box(-41.4, 15.8, -61.1, 62.0), 0, 24.5))
    # Stanley Field Hall and the two porticoes under one ridge: the pediments are its gable ends.
    p.append(part(s.box(-30.7, 5.2, -67.2, 68.9), 0, 34.1, 4.6, 'gabled'))
    # The caryatid porches on the faces of the pylons, two each side.
    for a in (-36, 10.6):
        p.append(part(s.box(a - 2.6, a + 2.6, -63.6, -61.1), 0, 8.5, 1.5, 'gabled'))
        p.append(part(s.box(a - 2.6, a + 2.6, 62.0, 64.5), 0, 8.5, 1.5, 'gabled'))
    # The two wings: ranges on the north and south fronts, an end range with a low pediment at each end,
    # and the court inside each wing, roofed over below the cornice.
    for a0, a1, e0, e1, n0, s0 in ((-100.6, -41.4, -119.6, -100.6, -50.1, 50.9), (15.8, 76.1, 76.1, 95.2, -49.5, 50.3)):
        p.append(part(s.box(a0, a1, -47.2, -35.0), 0, 24.0))
        p.append(part(s.box(a0, a1, 35.0, 47.8), 0, 24.0))
        p.append(part(s.box(a0, a1, -35.0, 35.0), 0, 21.0))
        p.append(part(s.box(e0, e1, n0, s0), 0, 27.0, 3.0, 'gabled'))
    # Plant rooms on the roofed courts, as seen from above (the brick one in the west wing shows from the south).
    for a0, a1, o0, o1, top in ((-99, -43, 20, 32, 26.0), (-99, -43, -6.5, 6.0, 23.5), (-97, -43, -33, -20.5, 23.0),
                                (17, 75, -8, 4.4, 24.5), (35, 66, -17, -10, 24.0), (21, 49, 18, 31, 26.0),
                                (50, 67, 18, 31, 26.0), (20, 58, 6, 17, 23.0)):
        p.append(part(s.box(a0, a1, o0, o1), 21.0, top))
    # The east entrance block and its glass lantern.
    p.append(part(s.ring([(95.3, -11.4), (109.5, -11.4), (109.5, -19.6), (114.0, -19.6), (114.0, -11.3),
                          (119.4, -11.2), (119.3, 12.3), (113.4, 12.3), (113.4, 19.9), (109.6, 19.9), (109.6, 12.3),
                          (95.4, 12.3)]), 0, 6.0))
    p.append(part(s.box(99.0, 118.5, -12.0, 9.0), 6.0, 9.5))
    # Its mark: the north portico, pediment over the columns, between the long colonnaded wings.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Roosevelt Road, looking south at the north portico.
    return {'o': outline, 'p': p, 'v': 179, 'g': mark}
