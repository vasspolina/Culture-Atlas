"""Kvareli Foundation for Contemporary Art, on the Inaishvili estate at the foot of the Greater Caucasus, Kvareli,
Kakheti, Georgia (opened 2 November 2026; architect not named in the sources seen).

A two-storey gallery. Its south-south-west front is a long upper storey of blood-red vertical slats in a silver-grey
stone frame, raised over a dark recessed ground floor. A wing clad in grey stone joins it on the east, its face set
back and turned. Behind them a lower wing runs north-north-east into the rising hillside. Its roof is the rooftop
auditorium, with a tall concrete screen wall at the far end. A red stair or lift box stands on the roof's east edge.
The pond lies west of the back wing.

Sources: OpenStreetMap way 1113298195 (building=yes, tourism=gallery, mapped 6 December 2026, no name and no heights).
Its outline matches the drone photograph: the red front, the turned grey face, the straight west edge of the back wing
and the narrow back strip where the wall stands. The outline here is that way. Esri's aerial predates the building and
shows only the pond, which sits where the photographs put it. Photographs seen: The Art Newspaper, 29 October 2026, a
drone view from the south (courtesy Midamo) and a distant view from the fields with the estate hotel to the west; the
foundation's site, a close view of the red slats. Two renderings on the foundation's site were used only to read the
roof as stepped seats running down toward the screen, and are not drawn from. Published: two storeys, red slats in a
silver-grey frame, a rooftop auditorium (The Art Newspaper). Estimated from the distant photograph, scaled to the 46 m
front: ground floor 3.8 m, red storey up to 11.8 m, red box 3.5 m above the roof, screen wall top about 1.3 m above the
front roof edge. The drone view makes the wall about 5 m tall, which puts the back roof about 4 m below the main roof.
The split between the full-height front block and the lower back wing (32 m back) is also an estimate.

Frame: h.site(113.9) at the front's west corner (OSM node at 41.956209, 45.8365232): `along` runs east-south-east
along the red front, `out` runs square to it toward the front (south-south-west). The building lies at negative out.
"""

LAT, LON, BEARING = 41.956209, 45.8365232, 113.9

# The OpenStreetMap outline in (along, out): red front E-F, grey wing F-G-H, east edge H-I, back A-I, west B-C-D.
E, F, G, H = (0.0, 0.0), (36.5, 0.0), (33.9, -13.5), (45.7, -19.7)
I, A, B, C, D = (27.5, -62.6), (12.3, -56.8), (15.7, -47.5), (18.2, -18.9), (-1.3, -12.4)

GROUND, ROOF = 3.8, 11.8          # recessed ground floor; top of the red storey and the main roof
BACK_TOP, BACK_LOW = 11.0, 7.8    # the back wing's stepped roof runs down toward the screen wall
SPLIT = -32.0                     # where the full-height front block ends (out)


def lerp(p, q, t):
    return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)


def at_out(p, q, o):
    """The point on edge p-q at the given out."""
    return lerp(p, q, (o - p[1]) / (q[1] - p[1]))


def band(poly, o_hi, o_lo):
    """The piece of a polygon between two lines of constant out (o_hi > o_lo)."""
    def clip(pts, keep, o):
        res = []
        for i in range(len(pts)):
            p, q = pts[i], pts[(i + 1) % len(pts)]
            if keep(p):
                res.append(p)
            if keep(p) != keep(q):
                res.append(at_out(p, q, o))
        return res
    pts = clip(poly, lambda p: p[1] <= o_hi + 1e-9, o_hi)
    return clip(pts, lambda p: p[1] >= o_lo - 1e-9, o_lo)


def draw(h):
    s = h.site(BEARING, LAT, LON)
    part = h.part
    p = []
    sw = at_out(C, B, SPLIT)    # back wing's west corner at the split
    se = at_out(H, I, SPLIT)    # and its east corner
    front = [E, F, G, H, se, sw, C, D]
    back = [sw, se, I, A, B]

    # Front block: a dark recessed ground floor under the whole front, the red and grey storey above it.
    core = [(1.5, -3.0), (34.5, -3.0), (33.0, -15.0), (42.5, -20.5), (se[0] - 1.5, SPLIT), (sw[0] + 1.0, SPLIT),
            (C[0] + 0.5, C[1] + 1.5), (0.5, -11.0)]
    p.append(part(s.ring(core), 0, GROUND))
    p.append(part(s.ring(front), GROUND, ROOF))

    # Back wing, half in the hillside: its roof is the auditorium, stepped seats running down toward the screen.
    steps = 5
    stage = -52.0
    for i in range(steps):
        o_hi = SPLIT + (stage - SPLIT) * i / steps
        o_lo = SPLIT + (stage - SPLIT) * (i + 1) / steps
        top = BACK_TOP - (BACK_TOP - BACK_LOW) * i / (steps - 1)
        piece = band(back, o_hi, o_lo)
        if len(piece) >= 3:
            p.append(part(s.ring(piece), 0, round(top, 2)))
    piece = band(back, stage, -70.0)
    p.append(part(s.ring(piece), 0, BACK_LOW))

    # The concrete screen wall along the back edge A-I, standing on the low end of the auditorium.
    wa, wi = lerp(A, I, 0.04), lerp(A, I, 0.96)
    nx, ny = (I[1] - A[1]), -(I[0] - A[0])     # square to A-I, pointing into the building
    n = (nx * nx + ny * ny) ** 0.5
    t = 0.8
    inward = (nx / n * t, ny / n * t)
    if (inward[1] < 0):                        # make sure it points toward the front (larger out)
        inward = (-inward[0], -inward[1])
    wall = [wa, wi, (wi[0] + inward[0], wi[1] + inward[1]), (wa[0] + inward[0], wa[1] + inward[1])]
    p.append(part(s.ring(wall), BACK_LOW, 13.1))

    # The red stair or lift box on the roof's east edge.
    p.append(part(s.box(37.0, 40.0, -30.5, -27.5), ROOF, ROOF + 3.5))

    o = [s.ring([E, F, G, H, I, A, B, C, D])]

    # Its mark: the red slatted storey in its frame, raised on a dark ground floor, the screen wall behind.
    mark = ['....##.....',
            '....##..#..',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.###',
            '#.#.#.#.###',
            '###########',
            '.#.......#.']
    # Looking north-north-east at the red front, the hill behind it.
    return {'o': o, 'p': p, 'v': 24, 'g': mark}
