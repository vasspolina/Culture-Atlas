"""Dar El-Nimer, the former Villa Salem, Beirut (Lucien Cavro, 1930s, by the foundation's own site).

From the foundation's photograph of the south-west corner, a street view of the west front (beirut.com), Cavro's sheet
of the east front (on the foundation's site) and Esri's aerial views of several years. Two deep slabs run round the
south end as balconies, square at the south-west corner, rounded where they meet the stair tower on the west; round
columns carry them, and the plainer north half has no balcony.

Read off Cavro's sheet: floors 4.20 m apart, slab edge 0.65, roof wall 1.40, ground 0.96 below the ground floor on the
east, the east front 7.22 + 4.17 + 2.72 + 14.43 m long, its balcony 2.35 m deep to the columns' line. The outline is
OpenStreetMap's (its length and its step on the east agree with the sheet). Estimated from the photographs: the ground
floor 1.3 m above the street, the tower's top 3.4 m above the roof, the depth of the corner porch, the south columns.
`along` runs up the west front, 3.6 degrees east of north, from the south-west corner; `out` runs east.
"""


def draw(h):
    lat, lon = h.pin
    k = 92400
    s = h.site(3.6, lat - 4.0 / 111320, lon - 6.9 / k)
    part = h.part
    ground, first, roof = 1.3, 5.5, 9.7
    p = []
    n0 = 17.0                                                 # where the balconies end on the west
    # The slab round the south end: square corners south, a rounded end at the stair tower.
    slab = [(0, 0), (14.6, 0), (15.6, 0.25), (16.4, 0.8), (16.9, 1.5), (n0, 2.2), (n0, 17.0), (14.4, 17.0), (14.4, 20.1), (0, 20.1)]
    p.append(part(s.ring(slab), 0, ground))
    for z in (first, roof):
        p.append(part(s.ring(slab), z - 0.65, z))
    # The rooms behind: a porch open at the south-west corner, the east half further forward.
    rooms = [(3.6, 2.2), (31.9, 2.2), (31.9, 9.4), (29.2, 9.4), (29.2, 17.2), (10.3, 17.2), (10.3, 16.1), (3.2, 16.1), (3.2, 9.0), (3.6, 9.0)]
    p.append(part(s.ring(rooms), 0, roof - 0.65))
    # The north half's roof and the wall round it.
    north = [(n0, 2.2), (31.9, 2.2), (31.9, 9.4), (29.2, 9.4), (29.2, 17.2), (n0, 17.2)]
    p.append(part(s.ring(north), roof - 0.65, roof))
    for a0, a1, o0, o1 in ((20.2, 31.9, 2.2, 2.5), (31.6, 31.9, 2.2, 9.4), (28.9, 31.9, 9.1, 9.4), (28.9, 29.2, 9.1, 17.2),
                           (14.4, 29.2, 16.9, 17.2), (n0 - 0.3, n0, 5.0, 17.2)):
        p.append(part(s.box(a0, a1, o0, o1), roof, roof + 1.4))
    # The stair tower on the west front.
    p.append(part(s.box(n0, 20.2, 0.7, 5.4), 0, roof + 3.3))
    p.append(part(s.box(n0 - 0.12, 20.32, 0.58, 5.52), roof + 3.3, roof + 3.5))
    # Round columns under both slabs.
    for a, o in ((0.9, 0.9), (0.9, 7.0), (0.9, 13.1), (0.9, 19.2), (4.6, 19.2), (8.1, 19.2), (11.6, 19.2)):
        for z0, z1 in ((ground, first - 0.65), (first, roof - 0.65)):
            p.append(part(s.circle(a, o, 0.24, 10), z0, z1))
    # The door's small canopy and steps on the east.
    p.append(part(s.box(14.5, 17.2, 17.2, 18.6), 3.9, 4.15))
    p.append(part(s.box(14.5, 17.2, 17.2, 18.6), 0, ground - 0.3))
    # The railing of the balcony and of the roof, along the two sides seen from the street.
    for z in (first, roof):
        p.append(part(s.box(0.05, 14.6, 0.05, 0.12), z + 0.9, z + 1.0))
        p.append(part(s.box(0.05, 0.12, 0.05, 20.0), z + 0.9, z + 1.0))
    mark = ['##.........',
            '##.........',
            '###########',
            '###########',
            '##.##.#.#.#',
            '##.##.#.#.#',
            '###########',
            '###########',
            '##.##.#.#.#',
            '##.##.#.#.#',
            '###########']
    out = [(0, 0), (n0, 0), (n0, 0.7), (20.2, 0.7), (20.2, 2.2), (31.9, 2.2), (31.9, 9.4), (29.2, 9.4), (29.2, 17.2), (14.4, 17.2), (14.4, 20.1), (0, 20.1)]
    return {'o': [s.ring(out)], 'p': p, 'v': 52, 'g': mark}
