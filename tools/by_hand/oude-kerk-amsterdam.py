"""Oude Kerk, Oudekerksplein 23, Amsterdam: the city's oldest building, begun around 1300 as a small church of
St Nicholas and grown by 1571 into a basilica with a raised nave and choir, aisles, a ring of side chapels, a
five-sided ambulatory round the choir and the Lady Chapel (Mariakapel, 1550-55) north-east of it. The west tower has
a brick body; its open timber spire of 1563-65 is ascribed to Joost Bilhamer. The transepts were never raised.

Plan: the footprint and every part's place are the church as OpenStreetMap maps it (way 57857592 and the building:part
ways inside it), whose flat heights are not used.

Heights: read from the Dutch aerial laser survey itself (AHN surface model, 0.5 m grid, PDOK; ground at 1.1 m NAP),
shifted 1.2 m west and 0.9 m south to lie on the mapped plan. Nave ridge 26 m over eaves at 19 m, cross gables to 26.5 m;
aisle ridges 22 m; chapels and transepts 22 to 22.5 m over eaves at 13 to 14 m; ambulatory gables about 17 m; baptistery
16.5 m; low chapels, portals and sacristy 7 to 11 m; tower gallery 35 m, upper gallery about 44 m, crown about 65 m;
ridge turret's crown 34.5 m. (The 3D BAG model of the same survey smooths over the nave's cross roofs and spire.)

Roofs: the roof plan of 1565, which is the present one, among H. Janse's drawings of the roofs' growth (RCE 20370854,
with a scale), and photographs: from the air (RCE 20370855), from the tower along the roofs (Commons, "Blick vom Turm
aufs Dach 4", 2017), from the south (RCE 20318913), south-east (20319415), north (20012176), north-east (20011928), west
(20011922) and south-west (20012180). The nave carries six narrow cross roofs, the crossing one wide one and the choir two;
three chapels a side and the transepts run their roofs through to the aisle ridges.

Tower: its stages are taken from the measured elevation and section by W. Springer and A. Decker (RCE 20012138), scaled
so that its two galleries meet the laser survey. That puts the ball at about 68 m; published totals are 67 m and 70 m
(Dutch Wikipedia). The cross and weathercock above the ball are left out.

Estimated: the widths of the thinner stages of spire and turret, the eaves of the low chapels, the buttresses' height
(13 m). Simplified: the open arcades and bulging roofs of the spire are plain octagons, and the small end hips of
the Lady Chapel's roofs are gables. The houses built against the church are separate buildings and are left out.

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

    # Nave and choir under one roof, crossed by six narrow roofs, the crossing's wide one and the choir's two.
    add(box(0, 59.6, -5.9, 5.9), 0, 26, 7, 'gabled')
    for s0, s1, top in ((0.7, 5.8, 26.5), (5.8, 10.9, 26.5), (10.9, 16.0, 26.5), (16.0, 21.1, 26.5), (21.1, 26.2, 26.5),
                        (26.2, 31.3, 26.5), (31.3, 41.5, 26), (41.5, 50.6, 26), (50.6, 59.6, 26)):
        add(box(s0, s1, -5.9, 5.9), 0, top, top - 19, 'gabled')
    # The apse: half a tent whose point is the end of the ridge (the other half lies inside the choir).
    add(ring([(59.6, -5.9), (63.2, -5.0), (65.2, -2.0), (65.2, 2.0), (63.2, 5.0), (59.6, 5.9), (56.0, 5.0), (54.0, 2.0), (54.0, -2.0), (56.0, -5.0)]),
        0, 26, 7, 'pyramidal')
    # Aisles, each under its own roof, and the low flat roofs that join the transepts to the raised crossing.
    add(box(0, 59.6, -17.7, -5.9), 0, 22, 8, 'gabled')
    add(box(0, 59.6, 5.9, 17.7), 0, 22, 8, 'gabled')
    add(box(33.0, 39.0, -8.6, -5.9), 14, 18)
    add(box(33.0, 39.0, 5.9, 8.6), 14, 18)
    # Ambulatory: five bays, each with a gable facing outwards.
    out = [(59.6, -12.6), (67.4, -10.5), (71.9, -3.5), (71.9, 3.8), (67.5, 10.2), (59.7, 12.6)]
    inn = [(59.6, -5.9), (63.2, -5.0), (65.2, -2.0), (65.2, 2.0), (63.1, 4.9), (59.6, 5.9)]
    for i in range(5):
        a, b = out[i], out[i + 1]
        fall = (86 + math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))) % 360   # the slopes fall along the outer wall
        add(ring([a, b, inn[i + 1], inn[i]]), 0, 17, 4.5, 'gabled')
        p[-1][5] = round(fall)
    # North side: three chapels, the transept, and the Lady Chapel's two roofs with the flat one between them.
    for s in (0, 10.23, 20.47):
        add(box(s, s + 10.23, -24.2, -11.8), 0, 22, 9, 'gabled')
    add(box(30.7, 41.8, -29.7, -11.8), 0, 22, 9, 'gabled')
    add(box(41.9, 51.0, -24.8, -11.8), 0, 22, 9, 'gabled')
    add(box(51.0, 59.5, -24.8, -11.8), 0, 22, 8, 'gabled')
    add(box(48.6, 53.6, -24.8, -11.8), 13, 19)
    # Low against the north side: stair turret, porch and Holy Sepulchre chapel; the sacristy at the north-east.
    add(octagon(20.9, -25.7, 1.6), 0, 7, 1.5, 'dome')
    add(ring([(21.5, -29.4), (24.2, -31.0), (26.9, -29.4), (26.9, -24.2), (21.5, -24.2)]), 0, 9, 3.5, 'pyramidal')
    add(box(26.9, 30.7, -29.3, -24.2), 0, 9, 2.5, 'gabled')
    add(ring([(67.3, -21.6), (64.7, -16.7), (59.6, -18.4), (59.6, -24.0), (62.1, -25.6)]), 0, 9.5, 5, 'pyramidal')
    # South side: three chapels and the transept, with the churchwardens' room and the south porch against them.
    for s in (0, 10.23, 20.47):
        add(box(s, s + 10.23, 11.8, 24.4), 0, 22.5, 8.5, 'gabled')
    add(box(30.7, 42.2, 11.8, 31.4), 0, 22, 8, 'gabled')
    add(box(15.9, 21.5, 24.4, 31.3), 0, 11, 5, 'pyramidal')
    add(ring([(21.6, 29.6), (23.9, 30.5), (26.4, 29.8), (26.4, 24.4), (21.5, 24.4)]), 0, 9, 3, 'pyramidal')
    add(box(26.4, 30.7, 24.4, 30.7), 0, 9, 2, 'pyramidal')
    # The transepts' corner buttresses.
    for b in ((30.6, 31.6, -31.1, -29.7), (40.9, 41.8, -31.2, -29.7), (30.7, 31.4, 31.4, 32.7), (41.5, 42.2, 31.4, 32.7), (42.2, 43.6, 30.2, 31.2)):
        add(box(*b), 0, 13)
    # Baptistery at the south-west corner: a small polygon under a pointed roof.
    add(octagon(-3.3, 15.35, 1.95), 0, 16.5, 4, 'pyramidal')
    add(box(-3.3, 0, 13.1, 17.6), 0, 16, 3.5, 'gabled', 1)
    # Ridge turret on the crossing: two open stages, the crown, the ball.
    add(octagon(36.4, 0, 1.5), 24, 29.3)
    add(octagon(36.4, 0, 1.0), 29.3, 33)
    add(octagon(36.4, 0, 0.9), 33, 35.3, 2.3, 'dome')
    add(octagon(36.4, 0, 0.35), 35, 36.8, 1.8, 'pyramidal')
    # West tower: brick body and gallery; then octagons: the clock stage, a gallery, the bell arcade under its cornice, the
    # bulging roof, a gallery, the upper arcade and its roof, the open crown and the needle.
    add(box(-9.9, 0, -6.0, 4.0), 0, 33.5)
    add(box(-10.2, 0.3, -6.3, 4.3), 33.5, 35.3)
    c = (-5.0, -1.1)
    add(octagon(*c, 4.3), 35.3, 43.4)
    add(octagon(*c, 4.6), 43.4, 44.2)
    add(octagon(*c, 3.1), 44.2, 50.1)
    add(octagon(*c, 3.4), 50.1, 51)
    add(octagon(*c, 2.6), 51, 55.5)
    add(octagon(*c, 2.2), 55.5, 56.9)
    add(octagon(*c, 1.5), 56.9, 60)
    add(octagon(*c, 1.2), 60, 62.4)
    add(octagon(*c, 1.45), 62.4, 65.4, 3, 'dome')
    add(octagon(*c, 0.5), 65, 68, 3, 'pyramidal')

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
