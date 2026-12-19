"""Kiasma, Museum of Contemporary Art, Mannerheiminaukio 2, Helsinki (Steven Holl, competition 1992, opened 1998).

Two volumes. A straight block runs along Mannerheimintie on the west, and a curved, zinc-clad wing runs up its east side
and widens at the north end over the reflecting pool. The wing's roof is a vault. At the south it is high along the
tall glazed east facade, which drops as it curves north. At the north end it stands as a tall wall on the west, and its
end face is the well-known arch that sweeps down to the ground at the northern tip.
Sources: the outline and the split between the two volumes are OpenStreetMap's (way 8042215, named Kiasma, and its
part 89538802, the curved wing). The massing comes from Wikimedia Commons photographs: "Kiasma 1.jpg" (south-east
corner and east facade), "Kiasma 3.jpg" and "Kiasma Helsinki2.jpg" (south front from the square), "Kiasma 4.jpg" (the
west side and north end from across Mannerheimintie), "Kiasmamodernartmuseum.JPG" (north end from the park), and two
construction photographs of 1996-97 (the east facade's curved trusses, the north end's arch). Published figures: about
12,000 m2 gross, 5 storeys (Finnish Wikipedia). OpenStreetMap gives a plan about 121 m long and 27 m wide; one source
gives 132 x 28 m. Heights are estimates from the photographs: the vault's top about 24 m, the west block 12.5 m at
the street, its roof rising to about 17 m against the wing.
The vault is drawn as stacked bands. The height falls with distance east of a line from the south-east corner to the
west corner of the north end, on a quarter-ellipse taken from the arch on the north end's face.
`along` runs north (bearing 353.5) up Mannerheimintie from the south-west corner; `out` runs east, toward the Post
House. The south front is at along = 0, the west face at out = 0.
"""

import math

# OpenStreetMap's outline (way 8042215), [lon, lat], from the south-east corner of the entrance recess.
OUTLINE = [[24.9368213, 60.1715156], [24.9366194, 60.1715031], [24.936572, 60.1717155], [24.9364627, 60.1721929],
           [24.9364407, 60.1722063], [24.9363798, 60.1722335], [24.9362784, 60.1722865], [24.9361721, 60.1723376],
           [24.9360613, 60.1723826], [24.9361377, 60.1724297], [24.9363311, 60.1725519], [24.9363808, 60.1725858],
           [24.93668, 60.1723571], [24.9366903, 60.1723494], [24.9367262, 60.1723209], [24.9367499, 60.1723017],
           [24.9368109, 60.1722434], [24.9368217, 60.1722319], [24.9368319, 60.1722212], [24.9369059, 60.1721402],
           [24.9369818, 60.1720512], [24.9369913, 60.1720289], [24.9370002, 60.1719987], [24.9370168, 60.1719403],
           [24.9371009, 60.1715623], [24.9369329, 60.1715496], [24.9369126, 60.1715479], [24.9368836, 60.171546],
           [24.9368475, 60.1715439], [24.9368539, 60.1715181], [24.9368213, 60.1715156]]


def clip(poly, f, limit):
    """The part of a polygon (list of (along, out)) where f(point) <= limit."""
    out = []
    n = len(poly)
    for i in range(n):
        p, q = poly[i], poly[(i + 1) % n]
        fp, fq = f(p) - limit, f(q) - limit
        if fp <= 0:
            out.append(p)
        if (fp < 0 < fq) or (fq < 0 < fp):
            t = fp / (fp - fq)
            out.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
    return out


def draw(h):
    s = h.site(353.5, 60.1715031, 24.9366194)
    part = h.part
    pts = [s.of(q) for q in OUTLINE[:-1]]          # 30 corners in metres
    # The inner edge of the curved wing, as OpenStreetMap's part draws it, from the south front to the west face.
    inner = [(3.2, 17.8), (10.3, 17.9), (19.2, 17.5), (26.8, 17.2), (33.8, 16.3), (41.8, 14.9), (49.6, 12.6),
             (58.7, 9.5), (67.9, 5.5)]
    west = pts[0:4] + inner[::-1] + pts[26:30]      # the straight block
    wing = inner + pts[3:25]                         # the curved wing
    p = []

    def add(poly, base, top):
        if len(poly) >= 3:
            p.append(part(s.ring([(round(a, 2), round(o, 2)) for a, o in poly]), base, top))

    # The west block: 12.5 m at the street, its roof stepping up toward the wing as it does seen from the square.
    for lo, hi, top in ((-99, 6, 12.5), (6, 11, 14.0), (11, 14.5, 15.5), (14.5, 99, 17.0)):
        band = clip(clip(west, lambda q: q[1], hi), lambda q: -q[1], -lo)
        add(band, 0, top)

    # The vault: distance east of the crown line from the south-east corner (0, 27) to the north end's west corner.
    a0, o0 = 0.0, 27.0
    a1, o1 = pts[8]
    L = math.hypot(a1 - a0, o1 - o0)
    nx, ny = -(o1 - o0) / L, (a1 - a0) / L           # normal pointing east of the line
    if nx < 0:
        nx, ny = -nx, -ny

    def dist(q):
        return (q[0] - a0) * nx + (q[1] - o0) * ny

    span, top, k = 27.2, 24.0, 2.5

    def reach(z):
        """How far east of the crown line the roof stays at or above z (a quarter-superellipse)."""
        t = 1 - (1 - (z / top) ** k) ** (1 / k)
        return span * (1 - t)

    levels = [0, 4.0, 8.0, 11.5, 15.0, 18.0, 20.5, 22.3, 23.4, 24.0]
    for z0, z1 in zip(levels, levels[1:]):
        band = wing if z0 == 0 else clip(wing, dist, reach((z0 + z1) / 2))
        add(band, z0, z1)

    o = [s.at(a, b) for a, b in pts]
    mark = ['....#####..',
            '..#######..',
            '.########..',
            '.##########',
            '###########',
            '###########',
            '###########']
    # Seen from the park to the north-west, as in the photographs: the arch of the north end and the long west side.
    return {'o': [o + [o[0]]], 'p': p, 'v': 125, 'g': mark}
