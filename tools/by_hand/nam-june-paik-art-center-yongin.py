"""Nam June Paik Art Center, 10 Baengnamjun-ro, Giheung-gu, Yongin (Kirsten Schemel with Marina Stankovic, KSMS
Schemel Stankovic Architects, Berlin; competition 2003, opened 30 April 2008; engineers schlaich bergermann partner).

A grand-piano plan wrapped in a dark screen facade of layered, partly printed glass. A straight north front runs along
Baengnamjun-ro. At its east end the plan swells into a round drum, and from there a narrower arm runs west to a sharp
corner by the stone retaining wall of the hill. The ground floor is set back behind a lit band, and the glass skin
hangs above it to a flat roof.

Sources: OpenStreetMap way 456148873 "백남준아트센터" (15 nodes, no height), which matches the Esri World Imagery aerial
to a metre or two; the outline is taken from it as it is. Photographs seen: schlaich bergermann partner's project
page, three images (the drum at dusk from the south court with the west arm curving away behind it; the straight
north front from the north-west corner; the drum's interior hall). Published: 3 storeys above ground and 2 below,
about 5,600 m2 (the centre's architecture page; 5,250 m2 gross at sbp). Estimated from the photographs: the recessed
ground floor 4.5 m high and set back 1.5 m, the glass skin to 16 m, one height for the whole roof (the aerial shows one
level). The drum's curve, mapped in ten facets, is drawn as a spline through the mapped nodes. Two parts only: the
building is one volume over a recessed base, and nothing else shows in the photographs or the aerial.

Frame: h.site(0) at the record's pin, which stands on the drum: `along` runs north, `out` runs east, in metres.
"""

WAY = [(127.1099566, 37.2694104), (127.1099098, 37.2692752), (127.1102827, 37.2692115), (127.1103266, 37.2691836),
       (127.1103582, 37.2691447), (127.1103747, 37.2690881), (127.1103738, 37.2690148), (127.1104033, 37.2689326),
       (127.1104716, 37.2688857), (127.1105813, 37.268878), (127.1106753, 37.2689206), (127.1107246, 37.2689672),
       (127.1107633, 37.2690921), (127.1107968, 37.2692422)]
PLINTH, TOP, SETBACK = 4.5, 16.0, 1.5


def inset(pts, d):
    """The polygon moved d metres inward on every side (mitred corners)."""
    n = len(pts)
    area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
    sgn = 1 if area > 0 else -1
    lines = []
    for i in range(n):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
        L = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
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


def smooth(pts, first=2, last=12, k=4):
    """The drum's curve (nodes first..last, as mapped in a few facets) drawn through the same nodes as a spline."""
    out = pts[:first]
    for i in range(first, last):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
        for j in range(k):
            t = j / k
            out.append(tuple(0.5 * (2 * p1[c] + (-p0[c] + p2[c]) * t + (2 * p0[c] - 5 * p1[c] + 4 * p2[c] - p3[c]) * t * t
                                    + (-p0[c] + 3 * p1[c] - 3 * p2[c] + p3[c]) * t ** 3) for c in (0, 1)))
    return out + pts[last:]


def draw(h):
    s = h.site(0)
    part = h.part
    loc = smooth([s.of(list(c)) for c in WAY])       # (north, east)
    full = s.ring(loc)
    p = [part(s.ring(inset(loc, SETBACK)), 0, PLINTH),   # the recessed, lit ground floor
         part(full, PLINTH, TOP)]                        # the glass skin
    return {
        'o': [full],
        'p': p,
        'v': 330,
        'g': [
            '...........',
            '.....#####.',
            '...########',
            '..#########',
            '###########',
            '###########',
            '###########',
            '###########',
            '.#########.',
            '...........',
        ],
    }
