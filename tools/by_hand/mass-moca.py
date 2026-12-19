"""MASS MoCA (Massachusetts Museum of Contemporary Art), North Adams: the former Arnold Print Works, later Sprague
Electric, red-brick mill buildings of about 1870 to 1900 (Italianate industrial) between the north and south branches of
the Hoosic River; converted by Bruner/Cott, opened 1999, Building 6 (three storeys, on the triangle where the branches
meet) opened 2017.

The record stands for the whole campus, so the campus is drawn: every numbered mill building as OpenStreetMap outlines it
(the outlines were checked against Esri aerial imagery and sit on the roofs), the bridges and links between them, the
campanile and James Turrell's C.A.V.U. Skyspace. OpenStreetMap gives storeys only, one flat height per building; here each
stands at about 4.5 m a mill storey, with the roofs the aerial view and photographs show: low gables on Building 5 (the big
gallery on the north river), Building 12 (on the Marshall Street car park) and both halves of Building 17 (on the south
river), flat or near-flat roofs elsewhere. Building 6 is published as three storeys (Architectural Record). The campanile,
at the corner of Buildings 4 and 10 over the entrance courtyard, is estimated from the Commons photographs "MASS MoCA main
entrance" and "Arnold Print Works, North Adams, MA", scaled on the four-storey Building 10 (about 18 m): shaft to the
belfry cornice about 26.5 m, steep pyramid roof with clock dormers to about 34.5 m. All heights are estimates except the
Skyspace (12 m, as tagged). Rings are kept below as millionths of a degree from (42.7 N, 73.1 W): RINGS[id] = [(lon, lat)].
`along`/`out` are used only for the gabled roofs, each in its own frame along the building's longest wall.
"""
import math

RINGS = {
    '1161838202': [(-14044,2156),(-14071,1995),(-14079,1950),(-13742,1916),(-13738,2226),(-14033,2221),(-14044,2156)],  # Building 1 3
    '96018522': [(-14970,2097),(-14486,2043),(-14454,2208),(-14939,2258),(-14970,2097)],  # Building 2 2
    '1162546154': [(-14044,2156),(-14454,2208),(-14486,2043),(-14071,1995),(-14044,2156)],  # Building 2 3
    '1161838201': [(-15726,2248),(-15751,2127),(-15667,2118),(-15586,2109),(-15352,2085),(-15137,2060),(-15087,2055),(-14982,2042),(-14970,2097),(-14939,2258),(-15704,2355),(-15726,2248)],  # Building 4 3
    '225078493': [(-17032,2249),(-16388,2184),(-15909,2134),(-15784,2121),(-15753,2117),(-15751,2127),(-15726,2248),(-15805,2257),(-15798,2283),(-16185,2326),(-16796,2395),(-17008,2388),(-17032,2249)],  # Building 5 3
    '1162546158': [(-15704,2355),(-16168,2404),(-16185,2326),(-15798,2283),(-15805,2257),(-15726,2248),(-15704,2355)],  # Building 5A 3
    '96018521': [(-17008,2388),(-18159,2364),(-18173,2307),(-18177,2289),(-17714,1949),(-17685,1927),(-16684,1831),(-16679,1860),(-16675,1883),(-16673,1896),(-16781,1906),(-17070,2028),(-17059,2094),(-17088,2097),(-17083,2124),(-17054,2121),(-17032,2249),(-17008,2388)],  # Building 6 3
    '1161838203': [(-16171,1899),(-16133,1895),(-15904,1871),(-15868,2045),(-15862,2071),(-15857,2097),(-15915,2103),(-15909,2134),(-16388,2184),(-16393,2157),(-16440,2162),(-16463,2048),(-16150,2014),(-16171,1899)],  # Building 7 3
    '96018525': [(-16145,1836),(-16522,1873),(-16554,1876),(-16555,1873),(-16560,1849),(-16568,1808),(-16525,1804),(-16051,1758),(-16048,1772),(-16008,1768),(-16004,1786),(-15988,1783),(-15914,1826),(-15913,1830),(-15907,1856),(-15904,1871),(-16133,1895),(-16145,1836)],  # Building 8 2
    '1161839309': [(-15412,1802),(-15413,1793),(-15420,1767),(-15454,1610),(-15317,1563),(-15278,1757),(-15272,1788),(-15412,1802)],  # Building 10 3
    '1161839311': [(-15352,2085),(-15412,1802),(-15272,1788),(-15191,1781),(-15163,1927),(-15145,2022),(-15137,2060),(-15352,2085)],  # Building 10 4
    '1162546159': [(-14868,1473),(-14801,1467),(-14621,1451),(-14543,1857),(-14911,1895),(-14942,1757),(-15191,1781),(-15272,1788),(-15278,1757),(-14823,1710),(-14868,1473)],  # Building 11 3
    '768970895': [(-14868,1473),(-15247,1523),(-15243,1538),(-15317,1563),(-15278,1757),(-14823,1710),(-14868,1473)],  # Hunter Center 3
    '1161838200': [(-14487,1354),(-13745,1358),(-13745,1531),(-14450,1525),(-14489,1496),(-14488,1390),(-14487,1354)],  # Building 12 2
    '1162546156': [(-14877,1420),(-14919,1258),(-14753,994),(-14548,996),(-14551,1354),(-14551,1390),(-14618,1389),(-14619,1396),(-14810,1413),(-14877,1420)],  # Building 13 3
    '214831557': [(-15326,1049),(-15404,1213),(-15257,1251),(-15289,1322),(-15261,1329),(-15190,1259),(-15116,1104),(-15326,1049)],  # Building 14 4
    '214831572': [(-14981,532),(-14965,500),(-15052,478),(-15299,997),(-15223,1016),(-15216,1002),(-15081,1036),(-14857,564),(-14981,532)],  # Building 15 
    '214831803': [(-16036,1458),(-16441,1482),(-16444,1460),(-16491,1463),(-16488,1488),(-16590,1494),(-16579,1591),(-16576,1620),(-15993,1579),(-16036,1458)],  # Building 17 3
    '1161838199': [(-15993,1579),(-15537,1450),(-15598,1337),(-16036,1458),(-15993,1579)],  # Building 17 2
    '214831754': [(-16076,1319),(-16029,1414),(-15843,1365),(-15889,1270),(-16076,1319)],  # Building 18 1
    '214831782': [(-16447,1233),(-16446,1316),(-16280,1315),(-16281,1232),(-16447,1233)],  # Building 19 1
    '214831685': [(-15844,1232),(-15676,1271),(-15643,1193),(-15811,1154),(-15844,1232)],  # Building 25 
    '1162546160': [(-15907,1856),(-15413,1793),(-15420,1767),(-15913,1830),(-15907,1856)],  # - 2
    '1162546161': [(-16576,1620),(-16598,1621),(-16525,1804),(-16568,1808),(-16641,1624),(-16645,1596),(-16579,1591),(-16576,1620)],  # - 2
    '1162546155': [(-14801,1467),(-14810,1413),(-14877,1420),(-14868,1473),(-14801,1467)],  # - 3
    '1162546157': [(-16675,1883),(-16555,1873),(-16560,1849),(-16679,1860),(-16675,1883)],  # - 2
    '1162554589': [(-15753,2117),(-15868,2045),(-15862,2071),(-15784,2121),(-15753,2117)],  # - 2
    '1162548547': [(-14487,1354),(-14488,1390),(-14551,1390),(-14551,1354),(-14487,1354)],  # - 2
    '1161839310': [(-15095,2017),(-15087,2055),(-15137,2060),(-15145,2022),(-15095,2017)],  # - 6
    '214831857': [(-16914,1497),(-16934,1482),(-16959,1474),(-16990,1471),(-17019,1476),(-17045,1488),(-17066,1510),(-17073,1532),(-17070,1555),(-17057,1573),(-17037,1588),(-17010,1598),(-16980,1601),(-16951,1596),(-16923,1583),(-16905,1564),(-16897,1543),(-16900,1518),(-16914,1497)],  # C.A.V.U. (Skyspace) 
}

# id: (base, top, roof, shape); a gabled roof is set on a box fitted to the outline
HEIGHTS = {
    '1161838202': (0, 14, 0, ''),       # Building 1, on Marshall Street
    '96018522': (0, 10, 0, ''),         # Building 2, two storeys
    '1162546154': (0, 14, 0, ''),       # Building 2, three storeys
    '1161838201': (0, 15, 0, ''),       # Building 4
    '225078493': (0, 14, 3.5, 'gabled'),  # Building 5, the long gallery
    '1162546158': (0, 13, 0, ''),       # Building 5A
    '96018521': (0, 15, 0, ''),         # Building 6, three storeys (2017)
    '1161838203': (0, 14, 0, ''),       # Building 7 (Sol LeWitt)
    '96018525': (0, 9, 0, ''),          # Building 8
    '1161839309': (0, 14, 0, ''),       # Building 10, three storeys
    '1161839311': (0, 18, 0, ''),       # Building 10, four storeys, the entrance front
    '1162546159': (0, 14, 0, ''),       # Building 11
    '768970895': (0, 15, 0, ''),        # Hunter Center (theatre)
    '1161838200': (0, 9, 3, 'gabled'),  # Building 12
    '1162546156': (0, 15, 0, ''),       # Building 13
    '214831557': (0, 17, 0, ''),        # Building 14, four storeys
    '214831572': (0, 9, 0, ''),         # Building 15
    '214831803': (0, 12, 3, 'gabled'),  # Building 17, west half
    '1161838199': (0, 9, 3, 'gabled'),  # Building 17, east half
    '214831754': (0, 5, 0, ''),         # Building 18
    '214831782': (0, 5, 0, ''),         # Building 19
    '214831685': (0, 5, 0, ''),         # Building 25
    '1162546160': (0, 9, 0, ''),        # link over the south river, Building 8 to 10
    '1162546161': (0, 9, 0, ''),        # link over the south river, Building 8 to 17
    '1162546155': (0, 13, 0, ''),       # link, Hunter Center to 13
    '1162546157': (0, 9, 0, ''),        # stair by Building 8
    '1162554589': (0, 14, 0, ''),       # link, Building 7 to 4
    '1162548547': (0, 9, 0, ''),        # link, Building 13 to 12
}


def ll(ring):
    return [[round(-73.1 + x / 1e6, 6), round(42.7 + y / 1e6, 6)] for x, y in ring]


def draw(h):
    part = h.part
    p, o = [], []

    def frame(ring):
        """A frame along the ring's longest wall, at its first corner."""
        best = max(range(len(ring) - 1), key=lambda i: math.hypot((ring[i + 1][0] - ring[i][0]) * 0.735, ring[i + 1][1] - ring[i][1]))
        a, b = ring[best], ring[best + 1]
        bearing = math.degrees(math.atan2((b[0] - a[0]) * math.cos(math.radians(a[1])), b[1] - a[1])) % 360
        return h.site(bearing, a[1], a[0])

    for i, (base, top, roof, shape) in HEIGHTS.items():
        ring = ll(RINGS[i])
        o.append(ring)
        if shape == 'gabled':
            s = frame(ring)
            pts = [s.of(q) for q in ring]
            a0, a1 = min(q[0] for q in pts), max(q[0] for q in pts)
            o0, o1 = min(q[1] for q in pts), max(q[1] for q in pts)
            p.append(part(ring, base, top - roof))
            p.append(part(s.box(a0, a1, o0, o1), top - roof - 0.01, top, roof, 'gabled'))
        else:
            p.append(part(ring, base, top))
    # The campanile: brick shaft and belfry to the cornice, then the steep slate pyramid with its clock dormers.
    tower = ll(RINGS['1161839310'])
    o.append(tower)
    p.append(part(tower, 0, 34.5, 8.0, 'pyramidal'))
    # James Turrell's C.A.V.U. Skyspace, a round drum with a shallow dome, west of Building 17.
    sky = ll(RINGS['214831857'])
    o.append(sky)
    p.append(part(sky, 0, 12, 3, 'dome'))
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '....#.#....',
            '....###....',
            '###.###.###',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # From Marshall Street into the entrance courtyard, looking west at Building 10 and the campanile.
    return {'o': o, 'p': p, 'v': 262, 'g': mark}
