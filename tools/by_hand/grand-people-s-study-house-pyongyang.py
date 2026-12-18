"""Grand People's Study House, Pyongyang (opened 1982), the national library on the west side of Kim Il Sung Square.

There is no saved mapped file for it; the footprint and the heights here are read from OpenStreetMap (way 594224301,
named for the building, and the 40 building parts mapped inside it, fetched from the OpenStreetMap API on 18 Dec 2026)
and redrawn as boxes in metres. The mapping is detailed and agrees with the photographs seen (Wikimedia Commons: the
east front from across the Taedong, the north side from Mansudae Fountain Park, two close views of a corner pavilion
and the entrance terrace), so its layout is kept: a 24 m body about 120 by 136 m with a pavilion at each corner and at
the middle of each side, and on it the stepped middle, a 50 m pavilion to the west and the 60 m main pavilion to the
east, over the square. Published: the opening year, ten storeys, 100,000 square metres of floor, 600 rooms. No height
or plan dimension is published that I could find: every height is the OpenStreetMap mapper's estimate (eaves 24 m,
tiers at 31, 38 and 48 m, ridges 50 and 60 m), and the plan sizes are measured from the mapped outline. The eave
skirts round the body are drawn 2 m high where the map gives 1 m, so that they show.
`along` runs north-north-east with the front on the square (bearing 14); `out` runs east-south-east, to the square
and the river. The entrance front is at out = 83, the back at out = -83.
"""

OUTLINE = [(23.6, -83.8), (23.8, -65.0), (37.0, -65.1), (37.0, -67.6), (43.3, -67.6), (43.2, -73.5), (66.2, -73.7),
           (66.2, -67.9), (71.6, -67.9), (71.9, -39.8), (65.4, -39.8), (65.5, -22.5), (72.8, -22.5), (72.8, -14.0),
           (78.4, -14.0), (78.8, 30.9), (73.3, 30.9), (73.3, 36.8), (66.1, 36.9), (66.4, 59.1), (73.3, 59.1),
           (73.6, 90.1), (68.5, 90.2), (68.6, 94.2), (45.6, 94.5), (45.6, 90.4), (40.2, 90.4), (40.1, 81.1),
           (22.1, 81.3), (22.2, 83.3), (-14.4, 83.7), (-14.4, 81.7), (-34.4, 81.8), (-34.3, 92.7), (-40.0, 92.7),
           (-40.0, 97.1), (-62.9, 97.4), (-63.0, 92.9), (-67.7, 93.0), (-68.0, 62.0), (-61.9, 61.9), (-62.2, 39.2),
           (-69.5, 39.3), (-69.6, 32.4), (-75.1, 32.4), (-75.5, -12.5), (-70.1, -12.5), (-70.1, -20.1), (-62.8, -20.2),
           (-62.9, -38.8), (-69.5, -38.7), (-69.8, -66.8), (-64.0, -66.9), (-64.1, -73.7), (-41.5, -73.9),
           (-41.4, -67.1), (-35.2, -67.2), (-35.1, -64.4), (-22.1, -64.5), (-22.3, -83.3)]


def draw(h):
    s = h.site(14)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', fall=None, across=0):
        q = part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5], q[6] = fall, across
        p.append(q)

    # The body, to the 24 m eaves, with the low tiled skirts that run round it between the pavilions.
    box(-59.4, 62.5, -60.5, 76.5, 0, 24)
    box(-55, 57.3, -65, -55, 24, 26, 2, 'skillion', 284)
    box(57.2, 66.4, -46.5, 70, 24, 26, 2, 'skillion', 14)
    box(-63, -54, -46.5, 72.4, 24, 26, 2, 'skillion', 194)
    box(-42.6, 49, 69.5, 81.5, 24, 26, 2, 'skillion', 104)

    # The four corner pavilions: each a block under a hipped roof, with a smaller roof turned to the front or back.
    for a0, a1 in ((42.4, 71.1), (-66.3, -37.7)):
        n = a0 > 0
        box(a0, a1, 63.5, 88, 0, 24)                                                   # east corners, on the square
        box(a0 + (6.4 if n else 6.3), a1 - (5.8 if n else 5.8), 85.5, 93.5, 0, 24)
        box(a0 - 2.5 if n else a0 - 1.7, a1 + 2.5 if n else a1 + 3.2, 59.2, 90.3, 24, 31, 7, 'hipped')
        box(a0 + 3 if n else a0 + 3.2, a1 - 2.6 if n else a1 - 2.4, 74.5, 95.5, 24, 28, 4, 'half-hipped', None, 1)
        box(a0 - 2.4 if n else a0 - 0.3, a1 - 2.5 if n else a1, -65, -42.3, 0, 24)       # west corners
        box(a0 + 3.3 if n else a0 + 5.3, a1 - 8.8 if n else a1 - 6.7, -71.3, -64, 0, 24)
        box(a0 - 5.3 if n else a0 - 3.5, a1 + 0.7 if n else a1 + 2.7, -67.6, -39.3, 24, 31, 7, 'hipped')
        box(a0 + 0.9 if n else a0 + 2.3, a1 - 4.8 if n else a1 - 3.6, -73.7, -53.5, 24, 28, 4, 'half-hipped', None, 1)

    # The pavilions at the middle of the north and south sides: two roofs crossing, 33 and 34 m.
    for a0, a1, b0, b1, c0, c1, o in ((48.2, 75, 50.7, 73, 45.9, 78.6, -1), (-72.3, -45.6, -70, -47.5, -75.3, -42.6, 1)):
        box(a0, a1, -19 + o, 34 + o, 0, 24)
        box(b0, b1, -22.4 + o, 37 + o, 24, 33, 9, 'hipped')
        box(c0, c1, -13.8 + o, 31.2 + o, 24, 34, 10, 'hipped')
    # The pavilion at the middle of the back (west), and the entrance pavilion on the square, lower, gable to the front.
    box(-18.1, 19.8, -79.5, -48, 0, 24)
    box(-22.2, 23.8, -83.5, -44, 24, 34, 10, 'hipped')
    box(-14.5, 22.1, 63.2, 83.5, 0, 24)
    box(-14.5, 22.1, 63.2, 83.5, 24, 27, 3, 'gabled')

    # The stepped middle. A 31 m block with a long roof on its west edge and lean-to roofs on its north and south.
    box(-37, 40, -25, 44.5, 0, 31)
    box(-39.8, 42.3, -29.5, -11, 31, 40, 9, 'hipped')
    box(29.6, 42.7, -19.8, 32.7, 31, 38, 7, 'skillion', 14)
    box(-39.6, -26.7, -20, 33.3, 31, 38, 7, 'skillion', 194)
    # The west pavilion, 50 m.
    box(-22.9, 24.9, -34.5, -8.8, 0, 39)
    box(-27.7, 30, -39, -7.2, 39, 50, 11, 'hipped')
    # The main pavilion over the square: a 38 m tier under a wide roof, and the top storeys under the highest roof, 60 m.
    box(-38.1, 41.8, 19.6, 44.5, 0, 38)
    box(-44.2, 47.8, 13.6, 50.4, 38, 48, 10, 'hipped')
    box(-24, 27.2, 13, 51.3, 0, 48)
    box(-30, 33.2, 7, 57.3, 48, 60, 12, 'hipped')

    # Its mark: the east front, three tiers of roofs over the colonnade, a pavilion at each end.
    mark = ['...#####...',
            '....###....',
            '..#######..',
            '...#####...',
            '##.#####.##',
            '###########',
            '.#.#.#.#.#.',
            '###########']
    # Seen from Kim Il Sung Square, looking west-north-west at the entrance front.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 284, 'g': mark}
