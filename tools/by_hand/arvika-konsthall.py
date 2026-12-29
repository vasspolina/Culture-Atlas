"""Arvika Konsthall: a small former bank of 1903 on Storgatan.

One tall storey of rendered masonry with arched windows, open to the street and to a yard on its east side, under a
steep slate roof that is cut off flat at the top, with an arched pediment over the middle of the street front.

Which building: OpenStreetMap names it, the regional nature map puts the hall at the same spot, and the street
photographs show it in this gap (the house to its west, the yard and the corner building to its east). Its record's own
point lies about 27 m to the east.
Plan: OpenStreetMap's front (8.7 m wide); no satellite picture shows this roof clearly enough to check it. The depth
(8 m) and all heights are measured in photographs whose cameras were solved from that width; no open height survey was
found. Three pictures give cornices of 5.4, 5.7 and 6.6 m and roof tops of 8.6, 8.9 and 10.0 m; people standing at the
front in one of them give about 5.7 m for the cornice. Used: 5.8 and 9.1 m, good to about a metre. The inset of the
roof's flat top (2 m) comes from the same fits; that it is flat is inferred.
Left out: the chimney, the ornament, and the low ranges in the yard behind, which no photograph shows clearly.

`along` runs east-south-east with the street front from its west corner, `out` south towards the street.
"""


def draw(h):
    b = 110.5
    lat, lon = h.site(b, 59.654167, 12.594611).at(-30.5, 4.9)[::-1]
    s = h.site(b, lat, lon)
    part, p = h.part, []
    wide, deep, eave, top = 8.7, 8.0, 5.8, 9.1
    p.append(part(s.box(0, wide, -deep, 0), 0, eave - .5))
    p.append(part(s.box(-.35, wide + .35, -deep - .35, .35), eave - .5, eave))      # the cornice
    i = 2.0                                                                         # the steep roof: four slopes
    A, B, C, D = (0, 0), (wide, 0), (wide, -deep), (0, -deep)
    a, c, d, e = (i, -i), (wide - i, -i), (wide - i, -deep + i), (i, -deep + i)
    for ring, down in (((A, B, c, a), b + 90), ((B, C, d, c), b), ((C, D, e, d), b + 270), ((D, A, a, e), b + 180)):
        q = part(s.ring(ring), eave, top, round(top - eave, 2), 'skillion')
        q[5] = down % 360
        p.append(q)
    p.append(part(s.ring([a, c, d, e]), eave, top))
    q = part(s.box(1.8, 6.1, -1.6, .35), eave, eave + 1.1, 1.1, 'round')            # the arched pediment
    q[5] = b
    p.append(q)
    outer = s.ring([(0, -deep), (wide, -deep), (wide, 0), (0, 0)])
    # Its mark: the cut-off roof, the arched pediment, the door and two arched windows.
    mark = ['...#####...',
            '..#######..',
            '.#########.',
            '####...####',
            '###.###.###',
            '###########',
            '#..#...#..#',
            '#..#...#..#',
            '#..#...#..#',
            '#..########']
    # From Storgatan to the south-east, looking north-west.
    return {'o': [outer], 'p': p, 'v': 335, 'g': mark}
