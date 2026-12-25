"""Memory July 15 Museum (Hafıza 15 Temmuz Müzesi), Burhaniye, Üsküdar, Istanbul (opened 15 July 2019).

Built for the 15 July Association at the Asian end of the 15 Temmuz Şehitler Köprüsü, on the slope below the
Şehitler Makamı (the stone lattice dome of the martyrs' memorial, to the east; not drawn here). Architect Hilmi Şenalp
is named as its curator (Turkish Museums; Küre Ansiklopedi). Published: about 1,500 m2 on two floors (Türkiye Gazetesi;
İstiklal). No height is published.

What it is: one long folded metal roof, wood-lined below, that rises from the mosque end in the north-west to a sharp
prow in the east. The prow stands on slanted steel struts over a terrace one storey above the forecourt. The
north-east front is a row of concrete fins with lattice screens set back between them, the museum's door in the widest
bay, and a plain wall lettered HAFIZA 15 TEMMUZ at the east end. The north-west arm is lettered Şüheda Camii: a mosque
under its own lower roof, its door in the end wall under a deep overhang, a stepped minaret through the roof.

Sources seen, and what each supports:
- gzt.com, 15 July 2026, four drone photographs (from the north-east, twice, and from the east and south-east): the roof
  plan and its valley, the fins, the terrace, the struts, the south wall, the minaret's stages.
- turkishmuseums.com, a drone photograph of the whole north-east front and one of the entrance bay: the order of
  fins, screens and doors, the overhang and portal of the mosque, the retaining wall by its forecourt.
- Wikimedia Commons "Hafıza 15 Temmuz" 6 and 7, "15 Temmuz Şehitler Anıtı ve Müzesi 1"; Küre Ansiklopedi: the
  terrace wall against the lettered wall, the museum door with a person in it, the mosque's end wall.
- Esri World Imagery and OpenStreetMap way 1114859805: the plan. The mapped west and south corners are kept; the
  north-east eave follows the imagery, 2 to 4 m further out than the mapped line. The imagery is taken at a slant, so the
  whole may sit a few metres off.

Heights are measured, not published: three of the drone photographs were solved together against the plan, and checked on
people and doors. They are metres above the forecourt: mosque eave 8 to 9, museum eave 8 to 9 in the west, minaret about
24.5 (give or take 1.5), the prow about 11.5 (the least sure, give or take 2). The roof is drawn as one plane in level
bands; its slight crease from the west corner to the prow is left out. The ground is level here: its fall shows only as
the terrace (about 4 m, one storey, by eye) and the retaining wall. Not seen in any photograph: the west and south-west
walls, drawn 1 m inside the eave; the terrace's far edge is hidden by trees and is cut off just past the prow. The
struts' feet and heads are approximate. The small stone building north of the mosque (OSM way 1333668846) is left out.

`along` runs east along the south side (bearing 91) from the south-west corner; `out` runs square to it, to the south.
"""
import math

E = [29.0412651, 41.0369628]   # south-west corner, as mapped: the anchor

# the roof's corners (along, out)
S, W3, W2, V = (0, 0), (-10.5, -17.7), (-1.0, -23.2), (9.9, -24.1)     # V: the head of the valley between the two roofs
K, T1, T2 = (17.0, -33.6), (62.2, -6.2), (59.7, -4.2)                  # K: north corner; T1, T2: the prow
J, N, W1 = (14.1, -32.8), (3.3, -52.0), (-12.7, -42.5)                 # the mosque's roof: front eave J to N, end N to W1

SLAB = 0.7                                                             # the fascia


def height(p):
    """The top of the museum's roof: a plane rising to the prow."""
    return 8.7 + 0.0471 * p[0] + 0.0149 * p[1]


def clip(poly, lo, hi):
    """The part of a ring where the roof's height lies between lo and hi."""
    for sign, lim in ((1, hi), (-1, -lo)):
        out = []
        for i, a in enumerate(poly):
            b = poly[(i + 1) % len(poly)]
            da, db = sign * height(a) - lim, sign * height(b) - lim
            if da <= 0:
                out.append(a)
            if da * db < 0:
                f = da / (da - db)
                out.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f))
        poly = out
    return poly


def draw(h):
    s = h.site(91, E[1], E[0])
    parts = []

    def add(pts, base, top):
        parts.append(h.part(s.ring(pts), round(base, 2), round(top, 2)))

    def slope(pts, base, eave, top, falls):
        """A sloping slab; `falls` is the bearing it falls toward."""
        parts.append([[s.ring(pts)], round(base, 2), round(top, 2), round(top - eave, 2), 'skillion', round(falls % 360, 1), 0])

    # The museum's front: points at x metres along the eave from K and d metres behind it
    L = math.hypot(T1[0] - K[0], T1[1] - K[1])
    fu = ((T1[0] - K[0]) / L, (T1[1] - K[1]) / L)

    def front(x, d):
        return (K[0] + fu[0] * x - fu[1] * d, K[1] + fu[1] * x + fu[0] * d)

    # The mosque: x metres from the end of its roof toward the museum, d metres behind its front eave
    M = math.hypot(J[0] - N[0], J[1] - N[1])
    mu = ((J[0] - N[0]) / M, (J[1] - N[1]) / M)

    def arm(x, d):
        return (N[0] + mu[0] * x - mu[1] * d, N[1] + mu[1] * x + mu[0] * d)

    # The museum's walls, up to the underside of the roof, the screens 3 m behind the eave
    x_wall, x_east = 23.7, 29.5                                        # the lettered wall, on the line of the fins
    body = [(1.6, -1.2), (-9.0, -17.4), (-1.0, -22.0), front(1.0, 6.0), front(1.0, 3.0), front(x_wall, 3.0),
            front(x_wall, 1.0), front(x_east, 1.0), (42.5, -12.5), (45.0, -10.0), (42.5, -4.0)]
    for lo, hi in ((7, 8.5), (8.5, 9.25), (9.25, 10), (10, 11)):
        ring = clip(body, lo, hi)
        add(ring, 0, min(height(p) for p in ring) - SLAB + 0.1)
    # the fins, and the door's lattice frame in the widest bay
    for x in (1.8, 5.1, 11.4, 14.9, 18.8):
        add([front(x - 0.25, 1.0), front(x + 0.25, 1.0), front(x + 0.25, 3.0), front(x - 0.25, 3.0)], 0, height(front(x, 1.0)) - SLAB)
    add([front(6.2, 2.2), front(9.2, 2.2), front(9.2, 3.0), front(6.2, 3.0)], 0, 4.0)

    # The terrace under the prow and the struts that carry it
    add([front(x_east, 1.0), (54.0, -16.0), (60.0, -10.0), (60.0, -3.5), (42.5, -4.0), (45.0, -10.0), (42.5, -12.5)], 0, 4.0)
    for foot, head in (((47.8, -10.2), (48.7, -13.3)), ((48.9, -6.2), (53.0, -10.3)), ((49.6, -9.4), (56.0, -8.3))):
        z1 = height(head) - SLAB
        for i in range(4):
            f = (i + 0.5) / 4
            a, o = foot[0] + (head[0] - foot[0]) * f, foot[1] + (head[1] - foot[1]) * f
            parts.append(h.part(s.box(a - 0.2, a + 0.2, o - 0.2, o + 0.2), round(4 + (z1 - 4) * i / 4, 2), round(4 + (z1 - 4) * (i + 1) / 4, 2)))

    # The museum's roof, in bands along its level lines
    roof = [S, W3, W2, V, K, T1, T2]
    falls = 91 + math.degrees(math.atan2(-0.0149, -0.0471))
    cuts = [7, 8.7, 9.4, 10.1, 10.8, 12]
    for lo, hi in zip(cuts, cuts[1:]):
        ring = clip(roof, lo, hi)
        z0, z1 = min(height(p) for p in ring), max(height(p) for p in ring)
        slope(ring, z0 - SLAB, z0, z1, falls)

    # The mosque: walls, the stone frame of its door, its roof rising to the end, the minaret
    add([arm(7.3, 2.0), arm(7.3, 9.3), arm(5.0, 17.0), arm(22.5, 17.0), (9.9, -23.5), front(1.0, 3.0), arm(21.5, 2.0)], 0, 7.6)
    add([arm(6.9, 6.0), arm(7.3, 6.0), arm(7.3, 9.0), arm(6.9, 9.0)], 0, 5.4)
    slope([N, J, K, V, W2, W1], 7.5, 8.2, 9.2, 91 + math.degrees(math.atan2(mu[1], mu[0])))
    for x0, x1, d0, d1, top in ((7.4, 9.0, 2.4, 4.0, 14.4), (8.2, 9.0, 2.4, 3.2, 17.1), (7.7, 9.3, 3.2, 4.0, 20.3), (7.9, 8.8, 3.2, 4.0, 24.5)):
        add([arm(x0, d0), arm(x1, d0), arm(x1, d1), arm(x0, d1)], 7.5, top)
    # the retaining wall beside the mosque's forecourt
    add([arm(-6.0, 10.0), arm(6.8, 10.0), arm(6.8, 10.4), arm(-6.0, 10.4)], 0, 1.8)

    return {
        'o': [s.ring([S, W3, W2, W1, N, J, K, T1, T2])],
        'p': parts,
        'v': 212,
        'g': [
            '.........#.',
            '.........#.',
            '........##.',
            '........##.',
            '##......##.',
            '#######.##.',
            '###########',
            '..#.#.#.##.',
            '..#.#.#.##.',
            '###.#.#.##.',
            '###.#.#.##.',
        ],
    }
