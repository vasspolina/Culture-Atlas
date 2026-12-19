"""Alhambra, Granada, the monument the Patronato de la Alhambra y Generalife runs (Nasrid, 13th to 14th century:
Alcazaba under Muhammad I, Comares under Yusuf I, the Court of the Lions under Muhammad V; Palace of Charles V by
Pedro Machuca from 1527; church of Santa Maria, 1581 to 1618).

The record is the body that runs the monument, and its pin falls inside the walls on the church of Santa Maria (the
OpenStreetMap match was that church alone, a 37 by 27 m block). The building it stands for is the Alhambra itself, so
the whole walled hill is drawn here; the Generalife, across its own ravine to the east, is left out. Footprints are
taken from OpenStreetMap (read 18 Dec 2026): the enclosure wall (way 92528618, simplified to 5 m), the Alcazaba
(way 26935518), the Palace of Charles V (relation 2640220), the Nasrid palace rooms around the Courts of the Myrtles
and the Lions, and the named towers. Every height tag there is a placeholder 10 or 12 m, so heights come from published
figures and photographs (the view from the Mirador de San Nicolas, Wikimedia Commons; the Alcazaba from the west).

Published: the Palace of Charles V, 63 m square on two storeys (Wikipedia); Torre de la Vela 26.8 m and Torre del
Homenaje 26 m (Wikipedia, Patronato); the Comares tower 45 m, but that counts the drop down the Darro side, which the flat
map cannot show, so it stands here 30 m above the palace floor (estimated from the Court of the Myrtles, where it rises
about three times the portico). Estimated from photographs: the wall 10 m, its towers 13 to 16 m, the palace rooms 8 to
13 m under low tiled hip roofs, the Sala de las Dos Hermanas and the Abencerrajes with their raised pyramid roofs,
Charles V's palace 17.5 m to the cornice. The round court of Charles V's palace (31 m across in OpenStreetMap) is left
open by drawing the square as four quarters.

Positions are in metres from the pin: `along` runs east, `out` runs south; the helpers below take (east, north).
"""
import math

# The enclosure wall, (east, north) m from the pin, simplified from OpenStreetMap way 92528618.
WALL = [(-103, -22), (-108, -35), (-96, -40), (-89, -24), (37, -78), (89, -117), (73, -136), (83, -146), (100, -125),
        (135, -152), (137, -162), (141, -156), (172, -170), (176, -179), (179, -173), (212, -180), (217, -216),
        (230, -213), (231, -182), (284, -185), (284, -193), (290, -185), (317, -188), (321, -197), (327, -194),
        (323, -186), (343, -177), (364, -178), (363, -144), (375, -119), (306, -82), (311, -73), (302, -68), (297, -77),
        (280, -62), (257, -27), (269, -21), (265, -14), (253, -20), (217, 23), (220, 34), (213, 27), (177, 52),
        (186, 60), (182, 70), (191, 84), (186, 91), (168, 80), (157, 92), (118, 81), (67, 120), (33, 113), (3, 140),
        (-31, 129), (-31, 137), (-47, 137), (-47, 122), (-188, 132), (-232, 103), (-253, 109), (-251, 99), (-331, 83),
        (-339, 66), (-316, 45), (-274, 46), (-273, 38), (-256, 36), (-255, 47), (-175, 42), (-152, 21), (-157, 14),
        (-148, -3)]
# The Alcazaba's walls (way 26935518, simplified).
ALCAZABA = [(-243, 111), (-253, 109), (-247, 83), (-260, 80), (-260, 84), (-283, 82), (-281, 60), (-276, 60), (-275, 50),
            (-269, 49), (-270, 42), (-262, 41), (-261, 55), (-188, 56), (-189, 51), (-179, 50), (-179, 76), (-175, 75),
            (-174, 91), (-178, 92), (-179, 104), (-172, 104), (-172, 116), (-183, 116), (-183, 107), (-191, 104),
            (-193, 108), (-198, 105), (-196, 101), (-218, 89), (-220, 92), (-226, 88), (-224, 86), (-237, 80),
            (-240, 84)]


def band(ring, width, chunk):
    """A closed wall line as strips `width` m thick on its inner side, `chunk` corners to a strip."""
    n = len(ring)
    area = sum(ring[i][0] * ring[(i + 1) % n][1] - ring[(i + 1) % n][0] * ring[i][1] for i in range(n))
    sign = 1 if area > 0 else -1

    def normal(a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        return (-dy / L * sign, dx / L * sign)
    inner = []
    for i in range(n):
        n1, n2 = normal(ring[i - 1], ring[i]), normal(ring[i], ring[(i + 1) % n])
        mx, my = n1[0] + n2[0], n1[1] + n2[1]
        L = math.hypot(mx, my)
        if L < 0.3:
            mx, my, L = n2[0], n2[1], 1
        mx, my = mx / L, my / L
        f = min(width / max(mx * n2[0] + my * n2[1], 0.4), width * 2.5)
        inner.append((ring[i][0] + mx * f, ring[i][1] + my * f))
    strips = []
    for i0 in range(0, n, chunk):
        idx = [(i0 + j) % n for j in range(min(chunk, n - i0) + 1)]
        strips.append([ring[i] for i in idx] + [inner[i] for i in reversed(idx)])
    return strips


def draw(h):
    s = h.site(90)
    part = h.part
    p = []

    def R(pts):
        return s.ring([(x, -y) for x, y in pts])

    def add(pts, top, roof=0, shape='', base=0):
        p.append(part(R(pts), base, top, roof, shape))

    # The enclosure wall and the Alcazaba's walls.
    for strip in band(WALL, 2.5, 18):
        add(strip, 10)
    for strip in band(ALCAZABA, 3.0, 18):
        add(strip, 12)
    # The Alcazaba's towers: la Vela with its bell gable, the keep (Homenaje), Quebrada, Cubo, Armas, Hidalgos, Polvora.
    add([(-280, 77), (-265, 78), (-264, 64), (-279, 63)], 26.8)
    add([(-273.5, 69.5), (-270.5, 69.7), (-270.6, 71.3), (-273.6, 71.1)], 30.5, base=26.8)
    add([(-179, 104), (-172, 104), (-172, 116), (-183, 116), (-183, 104)], 26)
    add([(-178, 92), (-174, 91), (-175, 75), (-184, 76), (-183, 92)], 18)
    add([(-166, 129), (-162, 126), (-162, 123), (-163, 118), (-176, 118), (-176, 125), (-175, 128), (-171, 130)], 15)
    add([(-253, 109), (-251, 99), (-248, 86), (-247, 83), (-240, 84), (-243, 101), (-243, 111)], 15)
    add([(-281, 94), (-291, 93), (-289, 81), (-279, 82)], 14)
    add([(-269, 49), (-270, 42), (-262, 41), (-261, 49)], 12)

    # The Palace of Charles V: a 63 m square round an open circular court, as four quarters.
    c5 = h.site(101, *reversed(s.at(-62.0, -40.4)))
    for q in range(4):
        a0 = q * 90
        mids = [(31.4 * math.cos(math.radians(a)), 31.4 * math.sin(math.radians(a))) for a in (a0, a0 + 90)]
        corner = (31.4 * math.sqrt(2) * math.cos(math.radians(a0 + 45)), 31.4 * math.sqrt(2) * math.sin(math.radians(a0 + 45)))
        arc = [(15.5 * math.cos(math.radians(a0 + 90 - 10 * i)), 15.5 * math.sin(math.radians(a0 + 90 - 10 * i))) for i in range(10)]
        p.append(part(c5.ring([mids[0], corner, mids[1]] + arc), 0, 17.5))

    # The church of Santa Maria, on the pin, and the bath of the mosque beside it; the Puerta del Vino; the Justicia gate.
    add([(1, 8), (2, 14), (13, 11), (11, 4), (18, 2), (16, -9), (11, -8), (9, -13), (-3, -11), (-2, -5), (-13, -4),
         (-19, -1), (-17, 11), (-3, 10)], 13, 3.5, 'hipped')
    add([(32, -8), (30, -13), (40, -20), (39, -24), (48, -26), (45, -36), (24, -29), (21, -27), (23, -6)], 6, 1.5, 'hipped')
    add([(-138, 24), (-136, 32), (-129, 30), (-131, 22)], 12)
    add([(-103, -22), (-108, -35), (-96, -40), (-90, -27), (-97, -24)], 16)

    # Nasrid palaces. Court of the Myrtles: west, east and south ranges, the Sala de la Barca, its portico, Comares.
    add([(-50, 114), (-56, 114), (-56, 84), (-57, 76), (-50, 76)], 10, 2.5, 'hipped')
    add([(-28, 110), (-30, 75), (-25, 74), (-24, 87), (-22, 106), (-22, 114), (-28, 114)], 10, 2.5, 'hipped')
    add([(-58, 71), (-25, 64), (-25, 74), (-30, 75), (-57, 76)], 12, 2.5, 'hipped')
    add([(-56, 114), (-56, 122), (-25, 121), (-25, 114)], 12, 2.5, 'hipped')
    add([(-50, 110), (-28, 110), (-28, 114), (-50, 114)], 8)
    add([(-47, 122), (-47, 137), (-31, 137), (-31, 121)], 30)
    add([(-16, 131), (-31, 129), (-31, 121), (-25, 121), (-25, 125), (-16, 125)], 12, 2.5, 'hipped')
    # Court of the Lions: its four galleries, the two pavilions at its ends, the halls on its four sides.
    add([(15, 65), (12, 68), (-17, 68), (-19, 67), (-1, 66)], 7, 1.5, 'hipped')
    add([(-15, 83), (-15, 68), (-19, 67), (-19, 85)], 7, 1.5, 'hipped')
    add([(15, 85), (12, 82), (-15, 83), (-19, 85)], 7, 1.5, 'hipped')
    add([(15, 65), (12, 68), (12, 82), (15, 85)], 7, 1.5, 'hipped')
    add([(-15, 73), (-11, 73), (-11, 78.5), (-15, 78.5)], 10, 2.5, 'pyramidal')
    add([(8, 72), (12, 72), (12, 78), (8, 78)], 10, 2.5, 'pyramidal')
    add([(-9, 56), (-9, 65), (3, 65), (3, 54)], 13.5, 3.5, 'pyramidal')
    add([(-19, 67), (-20, 57), (-9, 56), (3, 54), (22, 52), (22, 62), (15, 62), (15, 65), (-1, 66)], 9, 2, 'hipped')
    add([(-5, 97), (-5, 88), (4, 88), (4, 97)], 15, 3.5, 'pyramidal')
    add([(-13, 97), (-13, 90), (-23, 90), (-23, 87), (-19, 85), (15, 85), (16, 89), (7, 89), (8, 97)], 9, 2, 'hipped')
    add([(15, 85), (15, 62), (22, 62), (23, 89), (16, 89)], 10, 2.5, 'hipped')
    add([(-19, 87), (-19, 67), (-25, 67), (-24, 87)], 9, 2, 'hipped')
    # North of the Lions: Daraxa, the baths, the rooms round the Lindaraja garden, the Peinador de la Reina.
    add([(-13, 102), (-13, 97), (8, 97), (8, 101), (2, 104), (-3, 104), (-3, 102)], 11, 2, 'hipped')
    add([(-23, 90), (-13, 90), (-13, 106), (-22, 106)], 7, 1.5, 'hipped')
    add([(-8, 113), (-9, 102), (-13, 102), (-13, 106), (-15, 106), (-15, 113)], 9, 2, 'hipped')
    add([(5, 132), (3, 125), (18, 120), (13, 103), (13, 97), (8, 97), (8, 102), (12, 116), (-8, 123), (-8, 113),
         (-17, 113), (-17, 121), (-16, 131), (-1, 134)], 9, 2, 'hipped')
    add([(-1, 134), (-2, 139), (3, 140), (5, 132), (-1, 131)], 17, 3, 'hipped')
    # West of Comares: the Mexuar and its court, the Cuarto Dorado, the Machuca and Mohamed towers.
    add([(-63, 118), (-75, 118), (-75, 84), (-65, 84), (-65, 99), (-63, 105)], 10, 2.5, 'hipped')
    add([(-56, 84), (-65, 84), (-65, 99), (-63, 105), (-56, 105)], 8, 2, 'hipped')
    add([(-56, 116), (-56, 122), (-63, 122), (-63, 116)], 9, 2, 'hipped')
    add([(-85, 124), (-85, 128), (-81, 128), (-81, 123), (-86, 123)], 13)
    add([(-115, 120), (-127, 119), (-127, 129), (-115, 128)], 14)
    # The Partal: the Torre de las Damas and its portico.
    add([(61, 114), (67, 114), (67, 120), (61, 120)], 13, 2, 'hipped')
    add([(43, 109), (61, 109), (61, 114), (43, 114)], 8, 1.5, 'hipped')

    # Towers along the wall.
    for ring, top in (([(162, 80), (157, 86), (151, 81), (155, 75)], 16),                 # Picos
                      ([(257, -27), (269, -21), (265, -14), (253, -20)], 15),             # Cautiva
                      ([(302, -68), (295, -80), (304, -85), (311, -73)], 16),             # Infantas
                      ([(212, -180), (217, -216), (228, -215), (231, -208), (231, -182)], 14),  # Siete Suelos
                      ([(135, -152), (132, -158), (137, -162), (141, -156)], 13),         # Bruja
                      ([(89, -117), (73, -136), (83, -146), (100, -125)], 14),            # Cabezas
                      ([(45, -85), (49, -80), (58, -87), (53, -92)], 13)):                # Abencerrajes
        add(ring, top)

    outline = [R(WALL)]
    # Its mark: Comares standing over the palace roofs and the wall, Charles V's palace behind it to the right.
    mark = ['....###....',
            '....###....',
            '....###..##',
            '#...#######',
            '##.########',
            '###########',
            '###########']
    # From the Mirador de San Nicolas in the Albaicin, looking south-east across the Darro.
    return {'o': outline, 'p': p, 'v': 147, 'g': mark}
