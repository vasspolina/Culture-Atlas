"""Palazzo Ducale, Gubbio: Federico da Montefeltro's palace of the 1470s, given to Francesco di Giorgio Martini.

Seen from its hanging garden: a long stone hall over five deep arches, its roof leaning against a taller range that ends
in a line of battlements, and a tower-like wing at the right end. Behind, one level up the hill, two ranges face each other
across the court of honour, whose fourth side stands on corbels before the remains of the older communal palace.

Measured: plan, roofs and levels all come from the survey by the Turin Polytechnic (laboratory of Geomatics, September
2018; drawings 2 and 7 to 16 in Vittorio Scolamiero's thesis, 2019, webthesis.biblio.polito.it/10108): garden -7.0 m,
court 0, hall eaves +6.8 to +7.5, battlements +18.2, tower wing +13.6 to +11.0, court ridges +14.3, old palace +21.5.
The survey's plan was set on the map by the front's foot in Esri's aerial (within about 1 m).
Heights here are counted from the garden, the side the palace is known from; the court's floor is drawn 7 m up.
Estimated: the strip of roof by the north-west corner (about +13) and where a few roofs meet.
Left out: the garden and its walls, the chimneys, the terrace behind the old palace, the outer steps.

Frame: `along` runs down the survey's sheet (south-east), `out` towards the garden. `q` turns a point of the roof plan
(pixels of drawing 2 shown 2408 wide, 25.6 to the metre) into that frame.
"""
import math

DOWN = 230.9     # the way the front faces


def draw(h):
    s = h.site(127.5, 43.35395, 12.57955)
    q = lambda x, y: (y / 25.6 - 26.3, 48.3 - x / 25.6)
    r = lambda *P: s.ring([q(*p) for p in P])

    def lean(ring, top, fall, way, base=0):
        return [[ring], base, top, fall, 'skillion', way, 0]
    # along the front: metres from its left corner, metres back from the wall
    A, B = (663, 262), (455, 1095)
    n = math.hypot(B[0] - A[0], B[1] - A[1])
    ux, uy = (B[0] - A[0]) / n, (B[1] - A[1]) / n

    def f(m, back, at=(663, 262)):
        return at[0] + 25.6 * (m * ux + back * uy), at[1] + 25.6 * (m * uy - back * ux)

    def bay(m0, m1, b0, b1, at=(663, 262)):
        return r(f(m0, b0, at), f(m1, b0, at), f(m1, b1, at), f(m0, b1, at))
    p = [
        # the hall: arches below, the great room above
        lean(r(A, B, (722, 1160), (925, 275)), 18.3, 4.0, DOWN, 5.9),
        h.part(r(f(0, 2), f(33.5, 2), (722, 1160), (925, 275)), 0, 5.9),
        # the battlemented range, stepping down to the court
        lean(r((925, 275), (722, 1182), (970, 1240), (1195, 315)), 24.7, 2.5, DOWN - 180),
        lean(r((1195, 315), (1335, 337), (1125, 1238), (974, 1215)), 21.9, 1.8, DOWN - 180),
        # the wing at the right end
        lean(r(B, (430, 1235), (818, 1330), (1105, 1340), (1116, 1234), (976, 1215), (722, 1160)), 21.1, 2.8, 141),
        lean(r((1105, 1225), (1170, 1205), (1150, 1342), (1105, 1340)), 20.6, 0.7, 37.5),
        # round the court: north-west range, entrance range, the side on corbels
        h.part(r((1187, 228), (1740, 312), (1722, 469), (1240, 400)), 0, 21.3, 1.3, 'gabled'),
        lean(r((941, 214), (1181, 248), (1171, 310), (926, 272)), 20.5, 1.0, 315),
        h.part(r((1130, 1131), (1700, 1195), (1712, 1072), (1150, 999)), 0, 21.3, 1.6, 'gabled'),
        lean(r((1630, 420), (1722, 434), (1650, 935), (1560, 922)), 21.5, 1.2, 225.5),
        lean(r((1560, 922), (1757, 952), (1725, 1140), (1535, 1113)), 22.5, 2.3, 225.5),
        h.part(r((1300, 400), (1640, 450), (1560, 1060), (1160, 1000)), 0, 7.0),
        # the old communal palace
        lean(r((1734, 330), (2020, 370), (1970, 660), (1690, 622)), 28.4, 3.8, 315.2),
        [[r((1673, 642), (1870, 670), (1840, 815), (1650, 788))], 0, 25.1, 1.3, 'gabled', None, 1],
        h.part(r((1652, 790), (1775, 812), (1752, 950), (1643, 930)), 0, 24.7, 0.8, 'gabled'),
    ]
    for m0, m1 in ((0, 2.85), (7.3, 8.9), (13.2, 14.9), (19.2, 20.8), (25.0, 26.7), (30.9, 33.5)):
        p.append(h.part(bay(m0, m1, 0, 2), 0, 5.9))
    for i in range(16):      # merlons
        p.append(h.part(bay(i * 2.29, i * 2.29 + 1.15, -0.3, 0.6, (925, 275)), 23.8, 25.2))
    o = [r(A, B, (430, 1235), (818, 1330), (1150, 1342), (1175, 1136), (1700, 1195), (1712, 1138), (1725, 1140), (1757, 952),
           (1775, 812), (1840, 815), (1870, 670), (1970, 660), (2020, 370), (1734, 330), (1740, 312), (1187, 228), (1181, 248),
           (941, 214), (926, 272))]
    return {'o': o, 'p': p, 'v': 51, 'g': [
        '#.#.#.#.#..',
        '#########..',
        '##########.',
        '###########',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#..#..#.###',
        '#..#..#.###']}
