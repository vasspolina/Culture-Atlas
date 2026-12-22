"""49 Nord 6 Est, Frac Lorraine, Metz: the Hotel Saint-Livier, 1 and 1 bis rue des Trinitaires, the oldest town house
in Metz (12th century, openings of the 13th and 16th centuries, a 16th-century vestibule and staircase), classed as a
historic monument in 1939, restored in the 1980s and opened as the Frac's exhibition house in May 2004.

There is no mapped file for this record. OpenStreetMap maps the house as a multipolygon (relation 975966, "Hotel
Saint-Livier", outer ring round the main court, two small light wells as holes) inside the Frac's own way (63256340,
"FRAC Lorraine", 1 bis), and the gateway block on the street as a separate way (139239374); the outline and every plan
position here come from those cadastre outlines. The massing was read from photographs on Wikimedia Commons: the court
looking at the tower, the stair projection with its stone pier, the gallery on the street side (lead image of the
French Wikipedia article); the court looking north-west over the gallery's parapet; the 16th-century stair projection
close up; the carved street gate with "1 bis". Wikipedia (fr) describes a tall keep tower and a low roof set back
behind a crenellated screen wall of several metres along the street; that street front was not seen in a photograph.

Published: nothing in metres. Estimated from the photographs (storeys, window rows, the tower against the wings):
the keep tower about 28 m with corner merlons; the south-west range three storeys, 13 m to the eaves, 17 m to the
ridge; the narrow street range (gallery and screen wall) 9 m with merlons to 10.5 m; the stair projection 9 m; the
gate block 9 m; the east and back ranges 12 m to the eaves. Where the tower stands in plan is inferred (at the court's
west corner, behind the stair projection, as the photographs show it), not mapped.

`along` runs north-north-east (bearing 33.7) with the rue des Trinitaires front, from the house's west corner
(along = 0) to the gateway block's north corner (along = 28.6); `out` runs into the block, east-south-east, from the
street (out = 0) to the back of the rear range (out = 40). The pin (49.121, 6.179) lies about 50 m north-west, on the
far side of the rue des Trinitaires; the building is at about 49.12068, 6.17949.
"""


def draw(h):
    s = h.site(33.7, 49.1206807, 6.179193)
    part = h.part
    p = []

    def add(pts, base, top, roof=0, shape=''):
        p.append(part(s.ring(pts), base, top, roof, shape))

    # outline: the house round its court (court left open), and the gateway block
    house = [(27.9, 8.3), (27.6, 12.5), (24.3, 26.4), (24.1, 27.6), (22.1, 37.9), (11.6, 35.0), (10.6, 39.8),
             (6.5, 38.9), (7.7, 29.3), (8.7, 24.6), (0.7, 23.0), (0.4, 25.2), (-5.3, 24.7), (-3.2, 11.3),
             (-1.6, 11.0), (-0.4, 2.8), (0.0, 0.0), (13.6, 0.8), (22.7, 0.4), (22.8, 2.1), (13.4, 2.9),
             (12.8, 7.4), (13.6, 7.5), (13.4, 8.7), (12.4, 8.5), (12.5, 7.9), (9.4, 7.9), (8.6, 17.6),
             (22.3, 20.4), (23.5, 8.0)]
    gate = [(22.7, 0.4), (24.1, 0.3), (28.6, -0.2), (27.9, 8.3), (23.5, 8.0), (22.8, 2.1)]
    outline = [s.ring(house), s.ring(gate)]

    # south-west range, three storeys under a low tiled roof
    add([(-0.4, 2.8), (0.0, 0.0), (8.0, 0.5), (8.0, 5.0), (9.4, 7.9), (8.6, 17.6), (8.7, 24.6), (0.7, 23.0),
         (0.4, 25.2), (-5.3, 24.7), (-3.2, 11.3), (-1.6, 11.0)], 0, 17, 4, 'gabled')
    # the keep tower, flat top with a merlon at each corner
    add([(8.0, 0.5), (13.8, 0.8), (13.6, 5.6), (8.0, 5.2)], 0, 25.5)
    for a0, o0 in ((8.0, 0.5), (12.6, 0.7), (12.4, 4.4), (8.0, 4.0)):
        add([(a0, o0), (a0 + 1.2, o0), (a0 + 1.2, o0 + 1.2), (a0, o0 + 1.2)], 25.5, 28)
    # 16th-century stair projection in the court's west corner, with its stone pier
    add([(9.4, 5.2), (13.5, 5.4), (13.4, 7.9), (9.4, 7.9)], 0, 9, 1.5, 'hipped')
    add([(12.4, 7.4), (13.6, 7.5), (13.4, 8.7), (12.4, 8.5)], 0, 6)
    # street range: the gallery behind the crenellated screen wall
    add([(13.8, 0.8), (22.7, 0.4), (22.8, 2.1), (13.6, 2.9)], 0, 9)
    a = 14.3
    while a < 22.2:
        add([(a, 0.75), (a + 0.9, 0.7), (a + 0.9, 1.7), (a, 1.75)], 9, 10.5)
        a += 1.9
    # gateway block, 1 bis, with the carved gate
    add(gate, 0, 9, 2, 'hipped')
    # east range on the court
    add([(23.5, 8.0), (27.9, 8.3), (27.6, 12.5), (24.3, 26.4), (24.1, 27.6), (22.3, 20.4)], 0, 15, 3, 'gabled')
    # back range ("en fond de cour"), with the two light wells inside it
    add([(8.6, 17.6), (22.3, 20.4), (24.1, 27.6), (22.1, 37.9), (11.6, 35.0), (10.6, 39.8), (6.5, 38.9),
         (7.7, 29.3), (8.7, 24.6)], 0, 15.5, 3.5, 'hipped')

    mark = [
        '....#.#....',
        '....###....',
        '....###....',
        '....###....',
        '....###....',
        '#.#.###.#.#',
        '###########',
        '###########',
        '#######.###',
        '######...##',
    ]
    return {'o': outline, 'p': p, 'v': 124, 'g': mark}
