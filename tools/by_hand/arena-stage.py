"""Arena Stage at the Mead Center for American Theater, 1101 6th Street SW (Bing Thom Architects, 2008-2010; it wraps
Harry Weese's Fichandler Stage, 1961, and Kreeger Theater, 1971).

Sources: the Wikipedia infobox aerial taken from the southeast (Wikimedia Commons, "ArenaStage12-2020.jpg"), the view
across Maine Avenue ("Arena Stage 2011.jpg"), a construction panorama from Maine Avenue ("Arena stage panorama.jpg"),
Esri World Imagery at zoom 19, OpenStreetMap way 238899866, and figures from Architectural Record and StructureCraft.
The building is one teardrop roof on a glass wall. The tail points northwest along Maine Avenue and cantilevers out
over a terrace, and the round end sits at the south. The Kogod Cradle is an oval concrete drum on the 6th Street side
and rises through the roof. A lower back-of-house block fills the north strip.
Published figures: a roof about 500 ft (152 m) long, a cantilever of 85 to 90 ft (26 to 27 m), a glass wall about
45 ft (13.7 m) high, and timber columns 45 to 63 ft (14 to 19 m) tall. Estimated: the roof edge was traced from the
imagery and moved about 5 m southwest to undo the lean of the photograph. The roof is taken as about 4 m thick, from
14.5 m up to 18 to 21 m and rising toward the south. The Cradle drum is about 27 by 30 m and 25.5 m high, with its
rooftop screen at 28 m, judged from the aerial. The back-of-house block is 13 to 15.5 m. Frame: h.site(0) at the pin,
so `along` runs north and `out` runs east, in metres from the pin.
"""
import math

# The roof's edge, traced from the imagery, in metres east and north of the pin: from the tail's tip along its north
# side to the Cradle and the point beside it, down 6th Street, round the south end and back up Maine Avenue.
ROOF = [(-76.0, 61.5), (-66.7, 57.7), (-51.2, 54.4), (-35.6, 51.5), (-20.1, 46.8), (-7.7, 40.9), (1.6, 36.0),
        (6.5, 32.4), (9.3, 29.3), (10.9, 25.4), (13.2, 21.5), (18.6, 17.7), (24.8, 15.3), (30.2, 13.3), (35.4, 11.2),
        (31.8, 5.3), (31.0, -2.5), (32.9, -10.2), (34.1, -25.7), (33.3, -41.2), (29.5, -50.5), (21.7, -55.2),
        (10.9, -56.7), (1.6, -55.2), (-6.2, -50.5), (-13.9, -44.3), (-20.1, -36.6), (-24.0, -27.3), (-26.3, -16.4),
        (-29.4, -8.7), (-35.6, -2.5), (-44.9, 5.3), (-51.2, 13.0), (-57.4, 23.9), (-63.6, 36.3), (-69.8, 48.7)]

# The axis the roof runs on: from the tail's tip to the south end (a bearing of about 143 degrees).
TIP = (-76.0, 61.5)
AXIS = (math.sin(math.radians(143)), math.cos(math.radians(143)))


def _t(p):
    return (p[0] - TIP[0]) * AXIS[0] + (p[1] - TIP[1]) * AXIS[1]


def _clip(poly, t0, t1):
    """The piece of a polygon whose distance from the tip, along the axis, lies between t0 and t1."""
    def half(pts, keep, edge):
        out = []
        for i, a in enumerate(pts):
            b = pts[(i + 1) % len(pts)]
            ia, ib = keep(a), keep(b)
            if ia:
                out.append(a)
            if ia != ib:
                ta, tb = _t(a), _t(b)
                f = (edge - ta) / (tb - ta)
                out.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f))
        return out
    poly = half(poly, lambda p: _t(p) >= t0, t0)
    return half(poly, lambda p: _t(p) <= t1, t1) if poly else poly


def _inset(poly, d):
    """The polygon moved inward by about d metres at every corner (enough for a smooth outline like this one)."""
    area = sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1] for i in range(len(poly)))
    sgn = 1 if area > 0 else -1
    out = []
    n = len(poly)
    for i in range(n):
        a, b, c = poly[i - 1], poly[i], poly[(i + 1) % n]
        normals = []
        for p, q in ((a, b), (b, c)):
            ex, ey = q[0] - p[0], q[1] - p[1]
            L = math.hypot(ex, ey) or 1
            normals.append((-ey / L * sgn, ex / L * sgn))     # points inward
        nx, ny = normals[0][0] + normals[1][0], normals[0][1] + normals[1][1]
        L = math.hypot(nx, ny) or 1
        cos_half = max(0.5, (nx / L) * normals[0][0] + (ny / L) * normals[0][1])
        out.append((b[0] + nx / L * d / cos_half, b[1] + ny / L * d / cos_half))
    return out


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):                      # metres east, north -> a ring
        return s.ring([(n, e) for e, n in pts])

    p = []
    # The glass wall, 45 ft high, set in under the roof's edge; it stops where the tail's cantilever begins.
    glass = _clip(_inset(ROOF, 3.5), 30, 999)
    p.append(part(ring(glass), 0, 14.5))
    # The terrace under the cantilever: a one-storey plinth below the tail.
    p.append(part(ring(_clip(_inset(ROOF, 5.0), 8, 31)), 0, 4.0))
    # Back of house along the north line, behind the tail, and its taller block on 6th Street north of the Cradle.
    p.append(part(ring([(-62.0, 58.7), (20.0, 58.6), (20.0, 30.0), (6.0, 30.0), (-8.0, 38.5), (-36.0, 49.0),
                        (-62.0, 55.0)]), 0, 13.0))
    p.append(part(ring([(20.0, 58.6), (33.2, 58.5), (33.2, 28.0), (20.0, 28.0)]), 0, 15.5))
    # The roof: one slab about 4 m thick, a little higher at each step toward the round south end.
    for t0, t1, top in ((0, 45, 18.0), (45, 95, 19.0), (95, 130, 20.0), (130, 999, 21.0)):
        piece = _clip(ROOF, t0, t1)
        if len(piece) >= 3:
            p.append(part(ring(piece), 14.5, top))
    # The entrance canopy on 6th Street, on its own timber posts.
    p.append(part(ring([(30.5, -24.0), (37.5, -22.0), (38.0, -8.0), (31.5, -7.0)]), 4.2, 5.0))
    # The Kogod Cradle: the oval concrete drum, rising through the roof, with the curved screen round its top terrace
    # (open to the southeast) and the small block on top.
    ca, co = 18.0, 16.0                 # its middle: north, east
    oval = [(co + 13.5 * math.sin(2 * math.pi * i / 36), ca + 15.0 * math.cos(2 * math.pi * i / 36)) for i in range(36)]
    p.append(part(ring(oval), 0, 25.5))
    p.append(part(s.arc(ca, co, 14.6, 15.6, 160, 460, 30), 24.0, 28.0))
    p.append(part(ring([(16.0, 20.0), (25.0, 20.0), (25.0, 29.0), (16.0, 29.0)]), 25.5, 28.5))

    # The ground the building covers, as OpenStreetMap outlines it (way 238899866).
    o = [[-77.0213483, 38.8778385], [-77.021308, 38.8778381], [-77.0211579, 38.8778304], [-77.0209754, 38.8778152],
         [-77.0200746, 38.8778257], [-77.0200774, 38.8776247], [-77.020103, 38.8776064], [-77.0200747, 38.877569],
         [-77.0200706, 38.8775219], [-77.0200783, 38.8774607], [-77.0200023, 38.8774155], [-77.0200432, 38.8773421],
         [-77.020053, 38.8772793], [-77.0200476, 38.8772333], [-77.0200235, 38.8771477], [-77.0200127, 38.8770892],
         [-77.0200101, 38.8770141], [-77.0200262, 38.8769389], [-77.0200503, 38.876893], [-77.0200932, 38.876847],
         [-77.0201495, 38.8768136], [-77.0201935, 38.8767966], [-77.0202217, 38.8767857], [-77.0202942, 38.8767844],
         [-77.0203881, 38.8767969], [-77.0204685, 38.8768275], [-77.0205276, 38.8768658], [-77.0205866, 38.8769138],
         [-77.0206429, 38.8769723], [-77.0206724, 38.8770266], [-77.0207051, 38.8770994], [-77.0207222, 38.8771685],
         [-77.0207689, 38.8772326], [-77.0208387, 38.8772793], [-77.0209058, 38.8773189], [-77.0209487, 38.8773607],
         [-77.0210223, 38.877448], [-77.0211494, 38.8775987], [-77.021243, 38.87771], [-77.0212652, 38.8777364],
         [-77.0213276, 38.8778105], [-77.0213483, 38.8778385]]
    # Its mark: the thick roof sweeping over the glass on its posts, the tail's tip at the left, the Cradle at the right.
    mark = ['........##.',
            '........##.',
            '#.......##.',
            '##########.',
            '.##########',
            '...#..#..##',
            '...#..#..##',
            '...#..#..##',
            '..#########']
    # Seen as in the Wikipedia aerial: from 6th and M Streets, the camera looks northwest at the Cradle, the point of the
    # roof beside it, the entrance and the round south end.
    return {'o': [o], 'p': p, 'v': 320, 'g': mark}
