"""Voortrekker Monument, Monument Hill, Pretoria (Gerard Moerdijk, built 1937 to 1949, opened 16 December 1949).

From photographs of the north (entrance) face from the foot of its stair (Wikimedia Commons, "Voortrekker Monument.jpg"),
Sara Buijskes's 1949 view of the north and east faces with the laager in front ("Voortrekker Monument By Sara Buijskes
1949.jpg"), an Esri aerial view, and OpenStreetMap, whose outline of the building (39.5 m square with a shallow porch on
the north), retaining walls of the terrace and line of the wagon laager match the aerial view and are kept here. Published:
the 40 m square base and a height of 40 m ("130 feet" in reports of the architect's model at the Empire Exhibition; Structurae gives 41 m; some sources
say 62 m, which the photographs do not support). Estimated from the photographs: the height is taken from the entrance
landing, which the 28-step stair lifts about 4.5 m above the gravel terrace, and the terrace about 1.5 m above the path
inside the laager; the main block rises to about 26 m above the entrance, then steps in at the shoulders to the 25 m square
upper block with its scalloped band, a thin cap and the square roof light over the dome (16 m, as OpenStreetMap maps it).
The middle of each face, where the great arched window is, is set back a little between corner piers about 10 m wide.
The laager wall of 64 granite wagons is taken as 3 m high and 1.2 m thick; the corner statues are left out.
`along` runs east along the north face; `out` runs south, so the north face is at out = -20.
"""


def draw(h):
    s = h.site(90, -25.776378, 28.175796)
    part = h.part

    def ring(pts):              # (east, north) in metres from the pin
        return s.ring([(e, -n) for e, n in pts])

    def box(e0, e1, n0, n1):
        return ring([(e0, n0), (e1, n0), (e1, n1), (e0, n1)])

    def square(half, ce=0.0, cn=0.1):
        return box(ce - half, ce + half, cn - half, cn + half)

    p = []
    ground, terrace, entry = 0.0, 1.5, 6.0
    # The gravel terrace inside the laager, as the retaining walls outline it, open to the gate on the north.
    west = [(-25.5, 44.0), (-26.3, 39.0), (-26.4, 34.6), (-26.3, 31.2), (-28.1, 29.0), (-29.9, 24.2), (-32.8, 11.4),
            (-32.9, 5.6), (-32.7, -1.0), (-32.0, -5.8), (-31.2, -9.1), (-29.4, -13.6), (-28.0, -16.4), (-26.6, -19.1),
            (-26.6, -26.6), (-20.4, -26.6), (-17.8, -28.6), (-15.0, -30.1), (-11.9, -31.6), (-7.6, -33.1), (-4.4, -33.7)]
    east = [(4.4, -33.6), (7.0, -33.3), (10.0, -32.6), (13.1, -31.4), (15.3, -30.3), (17.6, -29.2), (20.4, -27.2),
            (26.8, -27.3), (26.8, -20.4), (28.3, -17.4), (33.3, -6.7), (34.1, 0.5), (33.0, 12.2), (30.6, 22.7), (28.2, 29.0),
            (27.7, 31.8), (27.3, 37.4), (26.8, 40.7), (26.2, 43.5)]
    p.append(part(ring(west + east), ground, terrace))
    # The broad stair up to the entrance on the north, between its planted cheeks, in four flights.
    for n0, n1, top in ((31.25, 34.0, 2.6), (28.5, 31.25, 3.75), (25.75, 28.5, 4.9), (19.9, 25.75, entry)):
        p.append(part(box(-17.0, 16.0, n0, n1), terrace, top))
    # The porch with the wildebeest reliefs, the door and the statue of the Voortrekker mother in front of it.
    p.append(part(box(-13.6, 15.3, 19.6, 23.0), terrace, entry + 7.0))
    # The main block: the 40 m square to the shoulders, the middle of each face set back between the corner piers.
    body = entry + 26.0
    p.append(part(square(19.0), terrace, body))
    for ce in (-14.75, 14.75):
        for cn in (-14.65, 14.85):
            p.append(part(square(5.0, ce, cn), terrace, body))
    # The shoulders, stepping in to the upper block.
    for half, z0, z1 in ((17.0, body, body + 1.2), (15.3, body + 1.2, body + 2.4), (13.9, body + 2.4, body + 3.5)):
        p.append(part(square(half), z0, z1))
    # The upper block with the scalloped band, its cap, and the roof light over the dome at 40 m above the entrance.
    p.append(part(square(12.7), body + 3.5, entry + 37.0))
    p.append(part(square(11.6), entry + 37.0, entry + 39.0))
    p.append(part(square(8.0), entry + 39.0, entry + 40.0))
    # The laager: 64 granite ox-wagons in a ring round the terrace, open at the gate on the north.
    line = [(-12.6, 71.9), (-23.3, 66.3), (-33.5, 56.8), (-38.7, 49.4), (-43.4, 39.9), (-46.9, 26.8), (-47.9, 16.4),
            (-47.5, 5.4), (-45.5, -5.3), (-40.1, -18.8), (-30.1, -32.0), (-18.9, -39.9), (-5.5, -44.3), (4.6, -44.7),
            (18.1, -40.7), (33.8, -28.3), (44.5, -10.0), (47.6, 0.6), (49.0, 23.5), (45.2, 37.0), (37.4, 53.9),
            (27.6, 64.3), (14.5, 71.6)]
    for (e0, n0), (e1, n1) in zip(line, line[1:]):
        de, dn = e1 - e0, n1 - n0
        ln = (de * de + dn * dn) ** 0.5
        oe, on = -dn / ln * 0.6, de / ln * 0.6
        p.append(part(ring([(e0 + oe, n0 + on), (e1 + oe, n1 + on), (e1 - oe, n1 - on), (e0 - oe, n0 - on)]), ground, 3.0))
    # The ground the building covers, as OpenStreetMap outlines it.
    o = ring([(-19.7, 19.9), (-19.8, -19.6), (0.1, -19.7), (19.6, -19.8), (19.8, 20.0), (15.3, 19.9), (15.3, 22.8),
              (4.0, 22.9), (-2.5, 23.0), (-8.2, 23.1), (-13.5, 23.1), (-13.7, 19.6)])
    # Its mark: the north face, the upper block on its shoulders over the great arched window and the porch.
    mark = ['...#####...',
            '..#######..',
            '..#######..',
            '.#########.',
            '###########',
            '####...####',
            '###.....###',
            '###.....###',
            '###.....###',
            '###########',
            '###########']
    # Seen from the foot of the stair: the camera looks south at the north face.
    return {'o': [o], 'p': p, 'v': 180, 'g': mark}
