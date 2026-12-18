"""San Francisco Museum of Modern Art, 151 Third Street (Mario Botta, 1995; expansion Snohetta, 2016).

OpenStreetMap outlines both buildings well (Botta's front block, its round skylight and the two towers behind it, and
the long expansion behind them from Howard Street to Natoma Street) but stands every part at 16 m and the expansion at
22 m. The outline and the parts' plans are kept here; the heights come from the photographs, "2017 SFMOMA from Yerba
Buena Gardens.jpg", "SF MoMA from Yerba Buena.jpg" and "New SFMOMA.jpg" (Wikimedia Commons), scaled from two published
figures: the skylight cylinder about 130 ft (40 m) high (Wikipedia; the Christian Science Monitor gives 135 ft for the
atrium) and the expansion 200 ft (61 m; Architectural Record), ten storeys. Estimated from the photographs: Botta's
stepped brick tiers at about 15, 24 and 35 m, the skylight cut on a slope from about 27 m at the front to 40 m at the
back, the expansion's roof a little lower at its north-west end, and the low link beside the garage. `along` runs up
Third Street (north-west) from Botta's south corner; `out` runs away from Third Street, to the north-east. Botta's
block is along 0 to 65, out 0 to 49; the expansion lies behind it, out 49 to 80, and runs on south-east to Howard
Street, along -43.
"""
import math


def draw(h):
    s = h.site(315.6, 37.78546, -122.400847)
    part = h.part
    mp = h.mapped['p']
    p = []
    # Botta's lowest tier: the whole front block, to the brick band's top.
    p.append([mp[5][0], 0, 15.0, 0, '', None, 0])
    p.append([mp[2][0], 0, 15.0, 0, '', None, 0])
    p.append([mp[3][0], 0, 15.0, 0, '', None, 0])
    p.append([mp[4][0], 0, 15.0, 0, '', None, 0])
    # The second tier, set back from the street, either side of the skylight.
    p.append(part(s.box(10, 27, 18, 49), 15.0, 24.0))
    p.append(part(s.box(41.6, 58, 18, 49), 15.0, 24.0))
    # The two square brick towers behind the skylight (OpenStreetMap's two squares) and the dark recess between them.
    p.append([mp[2][0], 24.0, 35.0, 0, '', None, 0])
    p.append([mp[3][0], 24.0, 35.0, 0, '', None, 0])
    p.append(part(s.box(25.5, 43, 37, 49), 24.0, 33.0))
    # The striped cylinder: whole to the front lip of its cut, then cut on a slope that rises away from the street.
    ca, co, r = 34.3, 30.9, 9.6
    p.append(part(s.circle(ca, co, r), 0, 27.0))
    n = 6
    for i in range(n):
        o0, o1 = co - r + 2 * r * i / n, co - r + 2 * r * (i + 1) / n
        pts = []
        for k in range(13):
            o = o0 + (o1 - o0) * k / 12
            pts.append((ca - math.sqrt(max(r * r - (o - co) ** 2, 0)), o))
        for k in range(13):
            o = o1 - (o1 - o0) * k / 12
            pts.append((ca + math.sqrt(max(r * r - (o - co) ** 2, 0)), o))
        top = 27.0 + 13.0 * (i + 1) / n
        p.append(part(s.ring(pts), 27.0, round(top, 1)))
    # The expansion: the long slab behind Botta, with its rippled east face, to 60 m at the Howard Street end.
    slab = mp[1][0][0]
    p.append([[slab], 0, 57.0, 0, '', None, 0])
    p.append(part(s.ring([(-43.2, 49.2), (30, 49.1), (30, 79.6), (24.8, 80.0), (12.7, 80.0), (-3.1, 79.4), (-42.7, 75.9)]), 57.0, 60.0))
    # The low link between the expansion and the garage on Minna Street.
    p.append([mp[6][0], 0, 9.0, 0, '', None, 0])
    # Its mark: Botta's front, the striped eye between the two towers above the stepped brick.
    mark = ['...#####...',
            '..#..#..#..',
            '.##..#..##.',
            '.##..#..##.',
            '.###.#.###.',
            '.####.####.',
            '###########',
            '###########']
    # Seen from Yerba Buena Gardens across Third Street: the camera looks north-east at Botta's front and the slab behind.
    return {'o': h.mapped['o'], 'p': p, 'v': 45, 'g': mark}
