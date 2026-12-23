"""Museum of Arts and Design, 2 Columbus Circle, New York: Edward Durell Stone's marble-clad gallery building
(1959-1964, nine storeys over a columned loggia), re-clad and reworked by Brad Cloepfil of Allied Works (2005-2008):
terracotta panels cut by glazed slots, glass top floors, the ground loggia closed behind a glass wall.

From the Wikipedia article "2 Columbus Circle" (lot frontages: Columbus Circle 74 ft on the north, Broadway 76 ft on the
east, 58th Street 97 ft on the south, Eighth Avenue 41 ft on the west; the concave curve on the circle kept; the
original loggia of concrete columns kept and enclosed behind a glass wall; ten storeys above ground today), Docomomo US
(nine storeys plus mechanical penthouse, 158 ft = 48.2 m), and OpenStreetMap, whose outline (the whole block, a curved
north side and a short west side) matches those frontages to within a metre and is kept as it is, together with its
two heights (45 m to the main roof, a slightly smaller top to 49 m). Published: the lot, the storeys, the 48.2 m
overall. Estimated: the main roof at 45 m (OpenStreetMap), the penthouse inset 2 m, the loggia storey 4.5 m high with
the glass 1.5 m behind the column line, the columns 0.9 m square about 4 m apart, the glazed top floor 3.5 m. No
photograph could be fetched in this session (Wikimedia's search was down); the massing is the plain slab the sources
describe, curved toward the circle.
`along` runs east (bearing 95) along the curved front on Columbus Circle; `out` runs south, toward 58th Street.
"""
import math

# OpenStreetMap's outline of the block, [lon, lat], counter-clockwise from the north-west corner on the circle.
RING = [[-73.982106, 40.767502], [-73.982019, 40.767484], [-73.981888, 40.767477], [-73.981829, 40.767479],
        [-73.981861, 40.767263], [-73.982181, 40.767401]]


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
    part = h.part
    m = [s.of(c) for c in RING]
    full = s.ring(m)
    p = []
    # The loggia storey: the glass wall behind the column line, and the columns round the block.
    p.append(part(s.ring(inset(m, 1.5)), 0, 4.5))
    n = len(m)
    for i in range(n):
        (a0, o0), (a1, o1) = m[i], m[(i + 1) % n]
        L = math.hypot(a1 - a0, o1 - o0)
        k = max(1, round(L / 4.0))
        ua, uo = (a1 - a0) / L, (o1 - o0) / L
        for j in range(k if L > 6 else 0):
            c = (j + 0.5) / k * L
            ca, co = a0 + ua * c, o0 + uo * c
            # 0.9 m square, set 0.45 m inside the edge
            ia, io = -uo, ua
            mid = (sum(x for x, _ in m) / n, sum(y for _, y in m) / n)
            if (mid[0] - ca) * ia + (mid[1] - co) * io < 0:
                ia, io = -ia, -io
            ca, co = ca + ia * 0.45, co + io * 0.45
            p.append(part(s.ring([(ca + ua * 0.45 + ia * 0.45, co + uo * 0.45 + io * 0.45),
                                  (ca - ua * 0.45 + ia * 0.45, co - uo * 0.45 + io * 0.45),
                                  (ca - ua * 0.45 - ia * 0.45, co - uo * 0.45 - io * 0.45),
                                  (ca + ua * 0.45 - ia * 0.45, co + uo * 0.45 - io * 0.45)]), 0, 4.5))
    # The terracotta slab over the loggia, the full block, and the glazed top floor on it.
    p.append(part(full, 4.5, 41.5))
    p.append(part(full, 41.5, 45.0))
    # The mechanical penthouse, set in from the walls.
    p.append(part(s.ring(inset(m, 2.0)), 45.0, 48.2))
    # Its mark: the slab curved toward the circle, the glass top band, the slots, the columned loggia.
    mark = ['...#####...',
            '###########',
            '#.........#',
            '###########',
            '#.#######.#',
            '#.#######.#',
            '#....#....#',
            '#.#######.#',
            '#.#######.#',
            '###########',
            '#.#.#.#.#.#']
    # Seen from Columbus Circle: the camera looks south at the curved front.
    return {'o': [full], 'p': p, 'v': 180, 'g': mark}
