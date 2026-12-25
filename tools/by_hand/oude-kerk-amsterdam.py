"""Oude Kerk, Oudekerksplein 23, Amsterdam: the city's oldest building, begun around 1300 as a small church of
St Nicholas and grown by 1555 into a hall church with a raised nave and choir, aisles, a ring of side chapels, a
five-sided ambulatory round the choir and the Lady Chapel (Mariakapel, 1550-55) north-east of it. The west tower has
a stone base; its open timber spire of 1563-65 is ascribed to Joost Bilhamer. The transepts were never raised.

Sources: the footprint is the church as OpenStreetMap maps it (way 57857592, from the Dutch building register, BAG pand
0363100012178469); the positions of the tower, nave, aisles, chapels, apse and ambulatory follow the building:part ways
mapped inside it (whose heights, a flat 23 m everywhere, are not used). Every height except the spire is read from the
3D BAG model of the same building (LOD 2.2, from the AHN aerial laser survey; ground at 1.1 m NAP): nave ridge about
26.5 m over eaves about 15 m; aisle ridges 22 to 22.5 m; the chapels along both sides under rows of transverse gables
to 20 to 22 m; the ambulatory at about 14 m; the tower's square body to about 33 m. The tower's total height is
published (Dutch Wikipedia: 70 m; 67 m in other sources; 67 m is used); the two octagonal stages of the spire and
where they change are estimated, since the laser survey catches only part of the open spire. No photograph was
downloaded (Wikimedia refused requests at the time); the massing rests on the mapped plan and the laser survey.

Coordinates: s runs along the church axis from the nave's west end eastwards (bearing 86), n square to it, positive
to the south. The nave is 11.8 m wide (n -5.9 to 5.9) and 59.6 m long; the tower stands west of it, s -9.9 to 0.
"""
import math

OUTLINE = [[4.8978748, 52.3745935], [4.897887, 52.3746016], [4.8979051, 52.3746021], [4.897903, 52.3746195], [4.8978973, 52.3746212], [4.8978993, 52.3746238], [4.8979057, 52.3746219], [4.8979385, 52.3746362], [4.8979381, 52.3746406], [4.8979436, 52.3746407], [4.8979438, 52.3746365], [4.8979802, 52.3746257], [4.897984, 52.3746292], [4.8979891, 52.3746272], [4.8979854, 52.374624], [4.8980378, 52.3746258], [4.8980358, 52.3746425], [4.8980502, 52.3746432], [4.8980519, 52.3746307], [4.8981875, 52.374637], [4.8981859, 52.3746499], [4.8981994, 52.3746503], [4.8982014, 52.374634], [4.8982069, 52.3745931], [4.8984655, 52.3746045], [4.8984797, 52.3744944], [4.8985972, 52.3744807], [4.8986702, 52.3744207], [4.898671, 52.3744132], [4.8986767, 52.3743556], [4.8986197, 52.3742959], [4.8985065, 52.3742693], [4.8985114, 52.3742236], [4.8982564, 52.3742125], [4.8982633, 52.3741478], [4.8982683, 52.3741005], [4.8982891, 52.3741014], [4.8982897, 52.3740925], [4.8982689, 52.3740916], [4.8982707, 52.3740783], [4.8982604, 52.3740778], [4.8982589, 52.3740889], [4.8981117, 52.3740826], [4.898113, 52.3740714], [4.8981023, 52.374071], [4.8981007, 52.3740863], [4.8980883, 52.3740859], [4.8980851, 52.3740877], [4.8980044, 52.3740846], [4.8980046, 52.3740811], [4.897998, 52.3740811], [4.8979976, 52.3740866], [4.8979647, 52.3740929], [4.8979664, 52.3740779], [4.8978836, 52.3740743], [4.8978763, 52.3741361], [4.8976432, 52.3741261], [4.8976363, 52.3741863], [4.8975987, 52.3741849], [4.8975874, 52.3741844], [4.8975761, 52.374184], [4.8975605, 52.3741938], [4.8975587, 52.3742139], [4.897572, 52.3742247], [4.8975941, 52.3742255], [4.8976314, 52.3742268], [4.8976219, 52.3743079], [4.8975067, 52.3743047], [4.8974752, 52.3743037], [4.8974724, 52.3743368], [4.8974702, 52.3743367], [4.8974699, 52.3743453], [4.8974721, 52.3743453], [4.89747, 52.3743685], [4.8974678, 52.3743685], [4.8974676, 52.3743761], [4.8974698, 52.3743761], [4.8974687, 52.3743933], [4.8975048, 52.3743946], [4.8976108, 52.3743982], [4.8975989, 52.3745136], [4.8975932, 52.3745614], [4.8975925, 52.3745693], [4.8976061, 52.37457], [4.8976072, 52.374562], [4.8978778, 52.3745735], [4.8978748, 52.3745935]]


def draw(h):
    site = h.site(90)
    u = (math.sin(math.radians(86)), math.cos(math.radians(86)))
    O = (-30.95, -1.95)   # metres east, north of the pin: the middle of the nave's west end

    def P(s, n):
        x = O[0] + s * u[0] + n * u[1]
        y = O[1] + s * u[1] - n * u[0]
        return site.at(x, -y)

    def ring(pts):
        r = [P(s, n) for s, n in pts]
        return r + [r[0]]

    def box(s0, s1, n0, n1):
        return ring([(s0, n0), (s1, n0), (s1, n1), (s0, n1)])

    def octagon(s, n, r):
        return ring([(s + r * math.cos(math.radians(22.5 + 45 * i)), n + r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)])

    p = []

    def add(r, base, top, roof=0, shape='', across=0):
        p.append([[r], base, top, roof, shape, None, across])

    # Nave and choir under one roof, and the polygonal apse that ends it.
    add(box(0, 59.6, -5.9, 5.9), 0, 26.5, 11.5, 'gabled')
    add(ring([(59.6, -5.9), (63.3, -5.0), (65.2, -2.0), (65.2, 2.0), (63.1, 4.9), (59.6, 5.9)]), 0, 25.5, 10.5, 'pyramidal')
    # Aisles, each under its own roof.
    add(box(0, 59.5, -17.7, -5.9), 0, 22, 8, 'gabled')
    add(box(0, 59.6, 5.9, 17.7), 0, 22.5, 8.5, 'gabled')
    # Ambulatory round the choir.
    add(ring([(59.6, -12.5), (67.4, -10.5), (72.0, -3.4), (71.9, 3.8), (67.5, 10.2), (59.6, 12.5), (65.2, 2.0), (65.2, -2.0)]), 0, 14.5, 4.5, 'hipped')
    # North chapels: transverse gables over the western bays, then the Lady Chapel block and the chapels east of it.
    for i, top in enumerate((20.5, 20.5, 21, 23)):
        add(box(7.675 * i, 7.675 * (i + 1), -24.2, -17.7), 0, top, top - 13, 'gabled', 1)
    add(box(30.7, 41.8, -29.7, -17.7), 0, 22, 9, 'gabled')
    add(box(41.8, 50.6, -24.9, -17.7), 0, 20, 7, 'gabled', 1)
    add(box(50.6, 59.5, -24.9, -17.7), 0, 21, 8, 'gabled', 1)
    add(ring([(59.5, -24.9), (62.1, -25.7), (67.2, -21.6), (66.0, -15.0), (59.5, -17.7)]), 0, 18, 5, 'pyramidal')
    add(box(18, 29, -30.5, -24.2), 0, 7, 3, 'hipped')                  # low chapels against the north side
    # South chapels: three transverse gables, then the tall chapel by the choir.
    for i in range(3):
        add(box(10.23 * i, 10.23 * (i + 1), 17.7, 24.3), 0, 21.5, 8.5, 'gabled', 1)
    add(box(30.7, 42.2, 17.7, 31.5), 0, 22, 9, 'gabled')
    add(box(15.9, 30.7, 24.4, 31.2), 0, 9, 3.5, 'hipped')              # low south annexes
    # Low pieces in the corners beside the tower, and the stair turret at the south-west.
    add(ring([(-9.8, -6.0), (0, -6.0), (0, -18.9)]), 0, 11)
    add(ring([(-9.9, 3.8), (0, 4.2), (0, 13.0), (-2.6, 13.1)]), 0, 11)
    add(octagon(-3.3, 15.4, 2.0), 0, 27, 5, 'pyramidal')
    # West tower: square body, two open octagonal stages and the spire (67 m).
    add(box(-9.9, 0, -6.0, 4.0), 0, 33)
    add(octagon(-4.95, -1.0, 4.3), 33, 45)
    add(octagon(-4.95, -1.0, 3.2), 45, 54)
    add(octagon(-4.95, -1.0, 2.4), 54, 67, 13, 'pyramidal')

    return {
        'o': [OUTLINE],
        'p': p,
        'v': 15,
        'g': ['..#........',
              '..#........',
              '.###.......',
              '..#........',
              '.###.......',
              '.###...#...',
              '.###..###..',
              '.###.#####.',
              '.##########',
              '.##########',
              '.##########'],
    }
