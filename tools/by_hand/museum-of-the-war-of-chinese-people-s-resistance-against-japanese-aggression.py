"""Museum of the War of Chinese People's Resistance Against Japanese Aggression, Wanping fortress, Beijing (opened 1987;
second phase 1997; plaza rebuilt 2005; interiors and an underground hall under the south plaza, 2024-25, with the
building above ground kept as it was).

From two views of the south front across the plaza (Wikimedia Commons, "War museum.jpg" and the panoramio photograph
of the front at the 65th anniversary, 2010), Esri World Imagery of the roof, and OpenStreetMap's multipolygon
(relation 14180537, which the imagery matches). The sources describe an "I"-shaped plan behind a symmetrical,
paifang-like white front of two wings. The roof shows that plan: a front range of three grey-tiled sections, a big
chamfered hall in the middle, lower roofs either side of it and a rear range, with small octagonal turrets along the
edges, fifteen in all. Published: the 95 m entrance hall (the whole front range) with 7 m clear height, and the central
hall's 9.3 m clear height (2025 renovation reports); the 14-step terrace before the door. Plan positions come from
the footprint and the imagery. Heights are estimates scaled from the photographs, checked against those clear
heights: wings about 10 m to the eave ridge, the central front 12 m, the hall behind 14 m, the two turrets that frame
the door 15 m.
`along` runs east-north-east along the front (bearing 78.3) from its middle; `out` is negative going back (north) into
the building. The front wall is at out = 0.
"""


def draw(h):
    s = h.site(78.3, 39.85069, 116.219898)
    part = h.part
    p = []
    # The terrace and steps before the door.
    p.append(part(s.box(-22, 20, 0, 7), 0, 1.2))
    p.append(part(s.box(-18, 16, -1, 3.5), 1.2, 2.2))
    # The front range: two wings and the central section, white walls under low grey-tiled hipped roofs.
    for a0, a1 in ((-49.5, -14.5), (12.5, 47.5)):
        p.append(part(s.box(a0, a1, -1, -25), 0, 8.6))
        p.append(part(s.box(a0 - 0.6, a1 + 0.6, -0.2, -25.6), 8.6, 10.0, 1.4, 'hipped'))
    p.append(part(s.box(-14.5, 12.5, -1, -25), 0, 10.4))
    p.append(part(s.box(-11.5, 9.5, -0.2, -25.6), 10.4, 12.0, 1.6, 'hipped'))
    # The two towers that frame the central section: a broad chamfered face and a taller octagonal turret behind it.
    for a in (-13.0, 11.0):
        p.append(part(s.ring([(a - 3.5, -1), (a + 3.5, -1), (a + 4, -2), (a + 4, -9), (a - 4, -9), (a - 4, -2)]), 0, 14.0))
        p.append(part(s.circle(a, -5.5, 2.5, 8), 0, 15.0))
    # The central hall behind, a chamfered block with its own tiled eave, ringed by a lower flat roof.
    p.append(part(s.box(-27, 25, -25, -59), 0, 9.4))
    hall = [(-19, -28), (17, -28), (21, -32), (21, -50), (17, -54), (-19, -54), (-23, -50), (-23, -32)]
    p.append(part(s.ring(hall), 0, 12.6))
    p.append(part(s.ring([(x * 1.04 - 0.1, y * 1.0) for x, y in hall]), 12.6, 14.0, 1.4, 'hipped'))
    # The lower roofs either side of the hall, where the small courts are.
    p.append(part(s.box(-51, -27, -25, -57.3), 0, 8.0))
    p.append(part(s.ring([(-51, -57.3), (-27, -57.3), (-27, -59), (-40.5, -65.6), (-45.2, -64.6)]), 0, 8.0))
    p.append(part(s.box(25, 49.3, -25, -60), 0, 8.0))
    # The rear range along the north side.
    p.append(part(s.box(-40.5, 40, -59, -76.5), 0, 8.8))
    p.append(part(s.box(-41.1, 40.6, -58.4, -77.2), 8.8, 10.0, 1.2, 'hipped'))
    # The small octagonal turrets on the edges, a little above the roofs.
    for a, o in ((-47, -3), (45, -4), (-47.5, -21), (-47.5, -37), (-47.5, -54), (45.5, -23), (45.5, -38), (45.5, -56),
                 (-37, -75), (-10, -74.5), (6, -74.5), (34, -75)):
        p.append(part(s.circle(a, o, 2.3, 8), 0, 11.5))
    # The ground the building covers, as OpenStreetMap outlines it.
    o = [[116.2193724, 39.8506061], [116.2193041, 39.8506349], [116.2191778, 39.8511016], [116.2192273, 39.8511763],
         [116.2192768, 39.8511933], [116.2192632, 39.8512641], [116.2192973, 39.8513008], [116.2201067, 39.851445],
         [116.220175, 39.8514214], [116.2202126, 39.8512903], [116.2202638, 39.8513008], [116.2203218, 39.8512746],
         [116.2204516, 39.850821], [116.2204243, 39.8507738], [116.2199083, 39.8506915], [116.2193724, 39.8506061]]
    # Its mark: the south front, the two turrets over the hall's eave, the central eave and the tiled wings.
    mark = ['..#.....#..',
            '..#######..',
            '.###...###.',
            '.#########.',
            '###.....###',
            '###########',
            '####...####',
            '####...####']
    # The front faces south-south-east across the plaza, so the camera looks north-north-west.
    return {'o': [o], 'p': p, 'v': 348, 'g': mark}
