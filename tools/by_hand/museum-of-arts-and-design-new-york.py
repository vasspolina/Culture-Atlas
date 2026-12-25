"""Museum of Arts and Design, 2 Columbus Circle, New York: Edward Durell Stone's gallery building (1959-1964) as
rebuilt by Brad Cloepfil of Allied Works (2005-2008): a plain block of terracotta over a ground floor of glass, with a
metal screen round the plant on the roof.

Measured: OpenStreetMap's outline of the block (its frontages match the published 74, 76, 97 and 41 ft to within a
metre) and the city's building footprints (BIN 1024910: roof 157.07 ft = 47.9 m above the ground; Docomomo US gives
158 ft). The 47.9 m is taken as the top of the roof screen.
From photographs (Wikimedia Commons: from the north-west, 2ColumbusCircle.JPG and Museum of Arts and Design crop.jpg;
from the north-east, Museum of Arts and Design (MAD) - NYC (51395616531).jpg) and Esri's straight-down aerial:
- the front on the circle is one smooth concave curve between sharp corners; Stone's rounded corners are gone;
- the ground-floor glass is flush with the terracotta above it, so his columns stand inside and are not drawn;
- the terracotta rises unbroken to one parapet. The glass of the upper floors (an H on the front, upright strips on the
  other sides, the restaurant's band across the H) is flush with it, so it makes no volume and is only in the mark;
- the screen follows all four sides about 1.9 m in from the edge, and is open to the sky, with plant standing inside.
The heights between ground and top were worked out by fitting the camera of those three photographs to the outline:
the terracotta starts at 4.3 m and ends at 44.2 m, each to about a metre.
Not drawn: the slots cut across the terracotta. They are deep, but only about 0.3 to 0.6 m high (published: 2 ft).
Estimated: the curve's depth (1.2 m, from the outline's points), the screen's thickness, and the height of the two
blocks inside it: their plan is from the aerial, but no photograph shows them from the side, only that they stay
below the screen. The south side was seen only from above.
`along` runs east (bearing 95) along the front on Columbus Circle; `out` runs south, toward 58th Street.
"""
import math

# OpenStreetMap's four corners of the block, [lon, lat]: north-west and north-east on the circle, south-east, south-west.
NW, NE = [-73.982106, 40.767502], [-73.981829, 40.767479]
SE, SW = [-73.981861, 40.767263], [-73.982181, 40.767401]
CURVE = 1.2                                             # how far the front bows in, metres
GLASS, PARAPET, SCREEN = 4.3, 44.2, 47.9                # top of the ground-floor glass, the terracotta, the roof screen


def front(a, b, depth, n=8):
    """The concave front from a to b (along, out): a circle's arc, bowed in (toward `out`) by depth in the middle."""
    L = math.hypot(b[0] - a[0], b[1] - a[1])
    ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
    r = (L * L / 4 + depth * depth) / (2 * depth)
    pts = []
    for i in range(n + 1):
        t = L * i / n
        d = math.sqrt(r * r - (t - L / 2) ** 2) - (r - depth)
        pts.append((a[0] + ux * t - uy * d, a[1] + uy * t + ux * d))
    return pts


def inset(pts, d):
    """The polygon pts (metres, either winding) moved inward by d."""
    n = len(pts)
    area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
    sgn = 1 if area > 0 else -1
    lines = []
    for i in range(n):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
        L = math.hypot(x1 - x0, y1 - y0)
        nx, ny = -(y1 - y0) / L * sgn, (x1 - x0) / L * sgn      # inward normal
        lines.append(((x0 + nx * d, y0 + ny * d), (x1 - x0, y1 - y0)))
    out = []
    for i in range(n):
        (p, r), (q, s) = lines[i - 1], lines[i]
        den = r[0] * s[1] - r[1] * s[0]
        if abs(den) < 1e-9:
            out.append(q); continue
        t = ((q[0] - p[0]) * s[1] - (q[1] - p[1]) * s[0]) / den
        out.append((p[0] + r[0] * t, p[1] + r[1] * t))
    return out


def draw(h):
    s = h.site(95)
    nw, ne, se, sw = (s.of(c) for c in (NW, NE, SE, SW))
    block = front(nw, ne, CURVE) + [se, sw]
    full = s.ring(block)
    p = [h.part(full, 0, GLASS),                        # the ground floor, glass
         h.part(full, GLASS, PARAPET)]                  # the terracotta block
    # The metal screen round the plant: a wall open to the sky.
    screen = h.part(s.ring(inset(block, 1.9)), PARAPET, SCREEN)
    screen[0].append(s.ring(inset(block, 2.3)))
    p.append(screen)
    # The two larger blocks inside it: the bulkhead over the core, and the long unit by the Broadway side.
    for plan in ([(5.2, 9.4), (15.2, 9.4), (15.4, 18.7), (7.3, 15.3), (5.2, 14.1)],
                 [(17.1, 9.2), (19.8, 9.2), (19.8, 19.1), (16.9, 19.1)]):       # metres from the north-west corner
        p.append(h.part(s.ring([(nw[0] + a, nw[1] + o) for a, o in plan]), PARAPET, 46.7))
    # Its mark: the front from the circle, with the glass H and the slots below it.
    mark = ['.#########.',
            '###########',
            '#..###..###',
            '#.......###',
            '#..###..###',
            '#..###..###',
            '######..###',
            '##......###',
            '###########',
            '##......###',
            '#.#.#.#.#.#']
    # Seen from Columbus Circle: the camera looks south at the curved front.
    return {'o': [full], 'p': p, 'v': 180, 'g': mark}
