"""Château de Montsoreau, Musée d'Art contemporain: the white castle on the bank of the Loire.

A long range between two square battlemented towers faces the river, with a walk on corbels, a steep slate roof, tall
dormers and chimneys. Behind it, on the court, stand a stair turret with a slate spire and a Renaissance stair; a gabled
wing with a round tower turns the east corner and lower roofs lie to the west.
Sources: OpenStreetMap's outline; the IGN's lidar surface, terrain and orthophoto; photographs from the river, the east,
and above the court (Wikimedia Commons, through French Wikipedia).
Measured (lidar, above the river road at about 34 m): battlements 27 m, ridge 31 m, court turret 29.5 m, Renaissance stair
23.6 m, east wing 27.8 m, round tower 21.6 m, west roofs 19 to 21 m, chimneys 31 to 35 m.
Estimated from photographs: the spire (37.5 m, 40 with its finial), the corbelled walk at 19.4 m, the size of the dormers.
The court lies 7.7 m above the river road; the map is flat, so the walls on the court are drawn down to the road's level.
The terrace buildings on the far side of the court and the ruined pavilion are not drawn.
`along` runs up the river front from west to east; `out` runs from the river to the court.
"""


def draw(h):
    import math
    lat, lon = 47.215555555, 0.062222222
    s = h.site(119.2, lat + 34 / 111320, lon - 8 / (math.cos(math.radians(lat)) * 111320))
    part, box, ring = h.part, s.box, s.ring
    p = []

    def tower(a0, a1, o0, o1):
        p.append(part(box(a0, a1, o0, o1), 0, 25.2))
        b0, b1, c0, c1, t = a0 - 0.5, a1 + 0.5, o0 - 0.5, o1 + 0.5, 1.1
        for q in ((b0, b1, c0, c0 + t), (b0, b1, c1 - t, c1), (b0, b0 + t, c0, c1), (b1 - t, b1, c0, c1)):
            p.append(part(box(*q), 24.4, 27.0))
    tower(4.9, 15.2, -5.3, 8.6)
    tower(36.2, 49.2, -5.6, 5.6)
    # The range between them: corbelled walk, the storey set back above it, the steep roof.
    p.append(part(box(15.2, 36.2, -3.7, 6.7), 0, 19.0))
    p.append(part(box(15.2, 36.2, -4.3, 7.3), 18.6, 20.0))
    p.append(part(box(15.2, 37.5, -2.7, 6.0), 20.0, 31.0, 9.0, 'gabled'))
    for a in (18.4, 23.0, 29.6, 34.0):                                  # dormers on the river
        p.append(part(box(a - 1.1, a + 1.1, -2.9, 0.8), 20.0, 29.6, 3.4, 'gabled'))
        p[-1][5] = 119.2
    for a in (18.6, 27.2, 35.0):                                        # and on the court
        p.append(part(box(a - 1.1, a + 1.1, 2.6, 6.2), 20.0, 29.6, 3.4, 'gabled'))
        p[-1][5] = 119.2
    for a, o, t, wa, wo in ((25.0, -1.7, 33.0, .6, 1.0), (31.3, 1.4, 34.6, .7, 1.6), (13.2, 2.0, 33.2, .7, 1.8), (38.6, 0.5, 32.6, .6, 1.2), (44.2, 6.6, 30.4, 1.6, .7)):
        p.append(part(box(a - wa, a + wa, o - wo, o + wo), 20, t))
    p.append(part(box(32.6, 36.0, -6.0, -3.6), 0, 8.8))                 # the broken stub by the east tower
    # The stair turret on the court, with its spire.
    p.append(part(s.circle(13.4, 8.9, 3.3, 8), 0, 29.6))
    p.append(part(s.circle(13.4, 8.9, 3.6, 8), 29.4, 37.6, 8.0, 'cone'))
    p.append(part(box(13.28, 13.52, 8.78, 9.02), 37, 40))
    # The Renaissance stair, the gabled east wing and the round tower.
    p.append(part(ring([(38.6, 5.6), (42.6, 5.6), (42.6, 10.7), (40.3, 11.0), (38.6, 10.1)]), 0, 23.6))
    p.append(part(ring([(38.3, 5.6), (42.9, 5.6), (42.9, 11.0), (40.2, 11.4), (38.3, 10.4)]), 22.7, 23.1))
    p.append(part(box(42.6, 50.4, 5.6, 14.8), 0, 27.8, 6.4, 'gabled'))
    p[-1][5] = 119.2
    p.append(part(box(50.4, 54.7, 9.2, 14.8), 0, 22.2, 1.6, 'skillion'))
    p[-1][5] = 119.2
    p.append(part(s.circle(51.0, 8.4, 3.9, 20), 0, 20.2))
    p.append(part(s.circle(51.0, 8.4, 4.3, 20), 19.6, 24.0, 2.6, 'cone'))
    p.append(part(box(45.9, 47.3, 13.7, 14.8), 22, 31.2))
    p.append(part(box(51.9, 53.1, 11.6, 12.8), 21, 29.0))
    p.append(part(box(49.2, 53.6, -0.8, 4.8), 0, 10.6, 4.4, 'hipped'))   # the lean-to at the foot of the east tower
    # The lower roofs west of the castle and by its gate.
    p.append(part(ring([(-1.4, -0.9), (1.1, -1.3), (0.8, -3.1), (4.9, -4.0), (4.9, 9.2), (-0.8, 9.5)]), 0, 17.2))
    p.append(part(ring([(-1.4, -0.9), (4.9, -1.2), (4.9, 9.2), (-0.8, 9.5)]), 17.2, 20.4, 3.2, 'skillion'))
    p[-1][5] = 299.2
    p.append(part(box(4.6, 14.3, 8.6, 15.1), 0, 16.8))
    p.append(part(box(4.6, 14.3, 8.6, 15.1), 16.8, 21.2, 4.4, 'skillion'))
    p[-1][5] = 209.2
    o = [(-0.8, 9.5), (4.4, 9.2), (4.4, 15.1), (14.4, 15.1), (14.4, 12.2), (16.7, 9.2), (17, 6.7), (38.6, 6.7), (38.6, 10.1), (42.6, 10.7), (42.6, 14.8), (54.7, 14.8), (54.7, 9.2),
         (53.6, 5.5), (53.6, -0.8), (49.2, -0.8), (49.2, -5.6), (36, -6), (32.6, -6), (32.6, -3.7), (15.2, -3.7), (15.2, -5.3), (4.9, -5.3), (0.8, -3.1), (-1.4, -0.9)]
    mark = ['.......#...',
            '..#..#.#...',
            '..#.######.',
            '###.#.#.###',
            '####.#.####',
            '###########',
            '#.#######.#',
            '###.#.#.###',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # From across the Loire, as in the photographs, turned a little to the east end.
    return {'o': [ring(o)], 'p': p, 'v': 215, 'g': mark}
