"""Centro per l'arte contemporanea Luigi Pecci, Prato (viale della Repubblica 277).

Two buildings joined: Italo Gamberini's museum of 1988, a two-storey comb of exhibition wings with saw-tooth
skylight roofs around a court, with an open-air amphitheatre on its east side; and Maurice Nio's extension
"Sensing the Waves" (NIO architecten, opened 2016), a two-level ring that wraps the old building on the west and
joins its two ends: a glazed ground floor under a bronze-gold, round-shouldered metal tube, with the antenna, an
S-curved lattice spire rising from the ring's inner edge off-centre.

Sources: OpenStreetMap (relation 3341834, "Museo d'arte contemporanea Luigi Pecci", the Gamberini outline; way
247984757, the ring; relations 3341835-7, the raised walkway and stair to the north-east), Esri aerial imagery
(the ring, the comb roofs, the amphitheatre; the antenna's red lattice top seen at the ring's inner west edge),
photographs (designboom/Lineashow 2016: the ring at dusk from the north-west, the antenna above the ring from the
south, the antenna's gold-clad leg from below; NIO's site model). Published: floor areas only (extension 7,815 m2,
Gamberini 4,310 m2), two storeys each. Estimated from photographs: glazed ground floor 4.5 m, ring tube to 13 m,
Gamberini wings 8 m with skylight ridges to 10 m, antenna about 36 m, walkway 4.5-8 m. The outlines are
OpenStreetMap's, kept as mapped (they sit on the aerial within a few metres).

Frames: `g` runs with the Gamberini grid, along = east-north-east (bearing 79.4), out = south-south-east; `e` is
plain east/north at the pin (along = north, out = east), used for the antenna. The pin is on the Gamberini roof.
"""
import math

GAMBERINI = [[11.1092248,43.8611068],[11.1092729,43.8609378],[11.108962,43.8608962],[11.1089874,43.8607974],[11.1088534,43.8607795],[11.108873,43.8607033],[11.1090088,43.8607215],[11.109015,43.8606975],[11.1091714,43.8607184],[11.1091985,43.8606132],[11.1093519,43.8606337],[11.1093817,43.8605216],[11.1093213,43.8605133],[11.1092477,43.8605032],[11.1090721,43.860479],[11.1090453,43.8605799],[11.1087459,43.8605386],[11.1086608,43.8608595],[11.1088144,43.8608806],[11.1087857,43.8609889],[11.108951,43.8610117],[11.1089638,43.8610135],[11.1089943,43.8610177],[11.1090408,43.8610238],[11.1090793,43.8610286],[11.1090596,43.8611068],[11.1090839,43.8611071],[11.1091034,43.8611125],[11.109219,43.8611306],[11.1092198,43.8611288],[11.1092248,43.8611068]]
RING = [[11.1087373,43.8602981],[11.1085931,43.8603592],[11.1084715,43.8604385],[11.1083715,43.8605547],[11.1083264,43.860686],[11.1083228,43.8607906],[11.1083625,43.8608978],[11.1084174,43.8609835],[11.1084904,43.8610511],[11.1085729,43.8610959],[11.1086688,43.8611239],[11.1087842,43.8611323],[11.1088869,43.8611109],[11.1089572,43.8610842],[11.1089923,43.8610628],[11.1090408,43.8610238],[11.108951,43.8610117],[11.1089238,43.8610287],[11.108878,43.8610444],[11.1087989,43.8610426],[11.1087206,43.8610189],[11.1086581,43.860972],[11.1086186,43.8609169],[11.1085817,43.860826],[11.1085746,43.8607365],[11.1085958,43.8606717],[11.1086238,43.8605996],[11.1086634,43.8605405],[11.1087265,43.8604781],[11.1088112,43.8604235],[11.1089157,43.860391],[11.109004,43.8603891],[11.1090779,43.8603982],[11.1091437,43.8604229],[11.1091905,43.8604463],[11.1092266,43.8604722],[11.1092477,43.8605032],[11.1093213,43.8605133],[11.1093032,43.8604573],[11.1092518,43.8603995],[11.1092013,43.8603657],[11.1091194,43.8603228],[11.1090148,43.8602968],[11.108867,43.8602848],[11.1087373,43.8602981]]
WALK = [[11.1094903,43.8611615],[11.1095028,43.8611747],[11.1095076,43.861172],[11.1096816,43.8613514],[11.1096769,43.8613537],[11.1096852,43.8613626],[11.1096595,43.8613757],[11.1096508,43.8613663],[11.1096473,43.8613679],[11.1094729,43.8611913],[11.1094778,43.8611886],[11.1094681,43.8611777],[11.109482,43.861173],[11.1094903,43.8611615]]
STAIR = [[11.1094494,43.8611434],[11.1094665,43.8611401],[11.1094785,43.861143],[11.1094879,43.8611507],[11.1094903,43.8611615],[11.109482,43.861173],[11.1094681,43.8611777],[11.1094557,43.8611768],[11.1094443,43.8611711],[11.1094389,43.8611635],[11.1094395,43.861153],[11.1094494,43.8611434]]
BRIDGE = [[11.1092198,43.8611288],[11.1092333,43.8611412],[11.1092329,43.8611442],[11.1094142,43.8611644],[11.109415,43.8611606],[11.1094389,43.8611635],[11.1094395,43.861153],[11.1094494,43.8611434],[11.1094214,43.8611398],[11.1094222,43.8611357],[11.1092379,43.8611155],[11.1092367,43.8611185],[11.1092248,43.8611068],[11.1092198,43.8611288]]


def _offset(h, ring, d):
    """The ring moved d metres inwards (negative: outwards), corner by corner; fine for a smooth ring."""
    s = h.site(0)
    p = [s.of(q) for q in ring[:-1]]   # (north, east)
    n = len(p)
    area = sum(p[i][1] * p[(i + 1) % n][0] - p[(i + 1) % n][1] * p[i][0] for i in range(n)) / 2
    sign = -1 if area > 0 else 1
    out = []
    for i in range(n):
        a, b, c = p[i - 1], p[i], p[(i + 1) % n]
        def nrm(u, v):
            de, dn = v[1] - u[1], v[0] - u[0]
            ll = math.hypot(de, dn) or 1
            return (-de / ll * sign, dn / ll * sign)   # (dn, de) pointing inwards
        n1, n2 = nrm(a, b), nrm(b, c)
        m = (n1[0] + n2[0], n1[1] + n2[1])
        ml = math.hypot(*m) or 1
        m = (m[0] / ml, m[1] / ml)
        k = d / max(0.4, m[0] * n1[0] + m[1] * n1[1])
        out.append((b[0] + m[0] * k, b[1] + m[1] * k))
    return s.ring(out)


def draw(h):
    part = h.part
    g = h.site(79.4)
    e = h.site(0)
    P = []

    # Gamberini's building: the comb of wings, then saw-tooth skylight ridges along each wing
    P.append(part([list(c) for c in GAMBERINI], 0, 8))
    wings = [(-5.4, 8.0, -36.0, -14.3), (-29.4, -5.4, -27.1, -14.8), (-41.9, -28.4, -14.8, 21.6),
             (-28.4, -17.4, -14.8, -3.2), (-28.4, -17.3, 5.4, 21.6), (-17.3, -4.5, 8.1, 32.9), (-4.5, 8.0, 20.1, 32.8)]
    for a0, a1, o0, o1 in wings:
        o = o0 + 0.8
        while o + 4.5 <= o1 - 0.5:
            P.append(part(g.box(a0 + 0.8, a1 - 0.8, o, o + 4.5), 8, 10, 2, 'gabled'))
            o += 6.0

    # Nio's ring: glazed ground floor set back under the tube, the tube, its rounded shoulder
    P.append(part(_offset(h, RING, 1.2), 0, 4.5))
    P.append(part([list(c) for c in RING], 4.5, 11.5))
    P.append(part(_offset(h, RING, 0.9), 11.5, 12.4))
    P.append(part(_offset(h, RING, 2.4), 12.4, 13))

    # the antenna: a gold-clad leg at the ring's inner west edge, then the lattice spire bending in an S
    n0, e0 = -17.0, -47.0
    P.append(part(e.box(n0 - 2.5, n0 + 2.5, e0 - 2.0, e0 + 2.0), 0, 17))
    for base, top, half, shift in [(17, 21, 2.4, 0.6), (21, 25, 2.1, 1.4), (25, 28, 1.8, 1.9), (28, 31, 1.4, 1.7),
                                   (31, 33.5, 1.0, 1.0), (33.5, 36, 0.6, 0.3)]:
        P.append(part(e.box(n0 - half, n0 + half, e0 + shift - half, e0 + shift + half), base, top))

    # the raised walkway and its stair drum to the north-east
    P.append(part([list(c) for c in BRIDGE], 4.5, 8))
    P.append(part([list(c) for c in STAIR], 0, 8.5))
    P.append(part([list(c) for c in WALK], 4.5, 8))

    return {
        'o': [[list(c) for c in GAMBERINI], [list(c) for c in RING]],
        'p': P,
        'v': 45,
        'g': [
            '......#....',
            '......##...',
            '.......#...',
            '......#....',
            '......#....',
            '.....###...',
            '..#######..',
            '.#########.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
        ],
    }
