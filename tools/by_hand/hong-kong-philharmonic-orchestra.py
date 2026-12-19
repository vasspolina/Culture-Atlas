"""Hong Kong Philharmonic Orchestra: its home, the Hong Kong Cultural Centre, 10 Salisbury Road, Tsim Sha Tsui
(Architectural Services Department, design led by José Lei; built 1986 to 1989 by Kumagai Gumi, opened November 1989).
The orchestra is a Venue Partner there; its concerts are in the Concert Hall and its offices in the Administration
Building.

The Auditoria Building is two windowless, pink-tiled wings that meet along a narrow slot running north-east from the
harbour front: the Concert Hall wing to the west, the Grand Theatre wing to the east. Each roof is a hung surface
(the first cable-net roof in Hong Kong) that falls in a concave sweep from one high edge to the slot: the Concert Hall
from its west face, the Grand Theatre from its south face on the harbour. From the water the two read as a low box,
a long sag and a tall box. OpenStreetMap maps the building as one ring (way 37664345, 'Hong Kong Cultural Centre')
with no height; the ring agrees with Esri's aerial, which shows both roof planes and the slot, so it is kept as the
wall line, and the slot is placed from the aerial (from the arc at the harbour front to the north-east corner).

Heights are estimates measured off two photographs from the harbour (Wikimedia Commons, 'Hong Kong Cultural Centre
viewed from Victoria Harbour.JPG' and 'Hong Kong Cultural Centre 201408.jpg'), scaled by the clock tower beside it
(44 m to the tip of its 7 m rod, published): the Grand Theatre's south edge about 54 m, the Concert Hall's west edge
about 34 m, the bottom of the sag at the slot about 19 m. Both sweeps fit a parabola, height falling with the square
of the distance from the high edge, and are drawn as steps of equal height. The inclined skirt at the foot of the
walls (an arcade under a sloping canopy) is drawn as two low steps outside the wall line, about 6 m high (estimated).
Other photographs seen: the east face of the Grand Theatre from the piazza ('Hong Kong Cultural Centre Outside
View.jpg'), the north face along Salisbury Road ('Salisbury Road 201506.jpg') and the Salisbury Road entrance.

East of the Grand Theatre, the low glazed restaurant block (two storeys on a podium, published) and the
Administration Building's block toward Salisbury Road are drawn as plain blocks from the aerial, at estimated heights
(14 m and 20 m). The paved terraces between them and the separate block north of the Concert Hall are left out.
The Hong Kong Museum of Art to the east is drawn in its own file; nothing here reaches it.
Positions are metres east and north of the record's pin.
"""

# OpenStreetMap way 37664345, the Auditoria Building's wall line.
RING = [[114.16957, 22.29417], [114.16959, 22.29388], [114.1699, 22.29381], [114.169992, 22.293782],
        [114.170073, 22.293743], [114.170139, 22.2937], [114.17019, 22.293655], [114.170229, 22.293609],
        [114.17026, 22.29356], [114.17045, 22.293201], [114.170855, 22.293235], [114.170785, 22.294041],
        [114.170612, 22.294248], [114.16957, 22.29417]]


def draw(h):
    s = h.site(0)
    part = h.part

    def m(p):
        return ((p[0] - s.lon) * s.k, (p[1] - s.lat) * 111320)

    def en(pts):
        r = [[round(s.lon + e / s.k, 7), round(s.lat + n / 111320, 7)] for e, n in pts]
        return r + [r[0]]

    def offset(poly, d):
        """The polygon moved outward by d metres (each edge moved, neighbours intersected)."""
        n = len(poly)
        area = sum(poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1] for i in range(n))
        sg = -1 if area > 0 else 1        # outward normal side for a ring of this direction
        lines = []
        for i in range(n):
            (x0, y0), (x1, y1) = poly[i], poly[(i + 1) % n]
            L = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
            nx, ny = sg * (y1 - y0) / L * -1, sg * (x1 - x0) / L
            lines.append(((x0 + nx * d, y0 + ny * d), (x1 - x0, y1 - y0)))
        out = []
        for i in range(n):
            (p, r), (q, t) = lines[i - 1], lines[i]
            den = r[0] * t[1] - r[1] * t[0]
            if abs(den) < 1e-9:
                out.append(q)
                continue
            u = ((q[0] - p[0]) * t[1] - (q[1] - p[1]) * t[0]) / den
            out.append((p[0] + r[0] * u, p[1] + r[1] * u))
        return out

    W = [m(p) for p in RING[:-1]]
    P = W                                  # P[0] north-west corner ... P[12] north-east corner
    vs = P[5]                              # the slot meets the harbour arc here
    vn = (24.6, 47.3)                      # and the north-east side here (from the aerial)

    def walk(line, f0, f1):
        """The points of a polyline from fraction f0 to f1 of its length, corners included."""
        seg = [((line[i + 1][0] - line[i][0]) ** 2 + (line[i + 1][1] - line[i][1]) ** 2) ** 0.5 for i in range(len(line) - 1)]
        tot = sum(seg)

        def at(f):
            d = f * tot
            for i, L in enumerate(seg):
                if d <= L or i == len(seg) - 1:
                    c = d / L
                    return (line[i][0] + (line[i + 1][0] - line[i][0]) * c, line[i][1] + (line[i + 1][1] - line[i][1]) * c)
                d -= L
        pts, acc = [at(f0)], 0
        for i, L in enumerate(seg[:-1]):
            acc += L
            if f0 * tot < acc < f1 * tot:
                pts.append(line[i + 1])
        pts.append(at(f1))
        return pts, tot

    def wing(side1, side2, high, low, n):
        """A hung roof: strips between the high edge (fraction 0) and the slot (fraction 1), equal steps down."""
        _, l1 = walk(side1, 0, 1)
        _, l2 = walk(side2, 0, 1)
        e1, e2 = 1 - 1.8 / l1, 1 - 1.8 / l2      # stop short of the slot, which stays as a low gap
        out = []
        for i in range(n):
            f0, f1 = 1 - i / n, 1 - (i + 1) / n             # height fraction at the strip's two ends
            t0, t1 = 1 - f0 ** 0.5, 1 - f1 ** 0.5 if i < n - 1 else 1
            a, _ = walk(side1, t0 * e1, t1 * e1)
            b, _ = walk(side2, t0 * e2, t1 * e2)
            top = round(low + (high - low) * (f0 + f1) / 2 + (high - low) / n / 2, 1)
            out.append(part(en(a + b[::-1]), 0, top))
        return out

    p = []
    # The skirt: the inclined canopy over the arcade round the foot of the walls, as two steps.
    p.append(part(en(offset(W, 3.0)), 0, 3.0))
    p.append(part(en(offset(W, 1.5)), 3.0, 6.0))
    # The Concert Hall wing: high along its west face, sagging east to the slot.
    p += wing([P[1], P[2], P[3], P[4], vs], [P[0], P[12], vn], 34.0, 19.0, 8)
    # The Grand Theatre wing: high along its south face on the harbour, sagging north-west to the slot.
    p += wing([P[9], P[8], P[7], P[6], vs], [P[10], P[11], vn], 54.0, 19.0, 12)
    # The slot between them, glazed, a little below the bottom of the sag.
    dx, dy = vn[0] - vs[0], vn[1] - vs[1]
    L = (dx * dx + dy * dy) ** 0.5
    nx, ny = -dy / L * 1.9, dx / L * 1.9
    p.append(part(en([(vs[0] - nx, vs[1] - ny), (vn[0] - nx, vn[1] - ny), (vn[0] + nx, vn[1] + ny), (vs[0] + nx, vs[1] + ny)]), 0, 17.0))
    # East of the Grand Theatre: the restaurant block, and the Administration Building's block toward Salisbury Road.
    p.append(part(en([(41.4, -18.1), (72.9, -16.0), (72.3, 11.5), (41.4, 11.2)]), 0, 14.0))
    p.append(part(en([(22.6, 59.4), (34.0, 45.2), (41.6, 51.1), (50.4, 39.9), (72.5, 35.8), (40.7, 75.2), (32.5, 68.1)]), 0, 20.0))
    outline = en(offset(W, 3.0))
    # Its mark: the harbour elevation, the low box of the Concert Hall, the sag, the tall box of the Grand Theatre.
    mark = ['.......####',
            '.......####',
            '......#####',
            '#.....#####',
            '##...######',
            '###..######',
            '###########',
            '###########']
    # Seen from the harbour to the south-west, as from the Star Ferry: the camera looks north-east.
    return {'o': [outline], 'p': p, 'v': 35, 'g': mark}
