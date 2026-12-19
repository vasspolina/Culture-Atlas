"""Ilulissat Icefjord Centre (Kangiata Illorsua), Ilulissat, Greenland (Dorte Mandrup Arkitekter, competition 2016, opened 2021).

The plan is OpenStreetMap's outline of the building (way 961525329, "Kangiata Illorsua"): a boomerang about 100 m long
round its middle, with one arm running west and one running north from an elbow on the south-east corner. The elbow
reaches out over the rock toward the small lake to the south-east, and the trail to the icefjord leaves from the west
end. From the photographs (Wikimedia Commons, "Ilulissat Isfjordscenter, Greenland (54067577094).jpg", the view from the
north end; Adam Mork's photographs on designboom and e-architect: the aerial view south-west over the lake toward the
fjord, the view across the lake, and the view down onto the roof deck) and Architectural Record's text: the section is
a triangle at the north entrance, a rectangle along the middle and a triangle again at the west (published: "south")
end; the roof is one walkable deck, twisted: it rises from the ground along the west edge of the north end (whose high
corner is on the east), runs level over the elbow, and at the west end falls to the ground on the south side (its high
edge on the north, a full-height glazed wall in the view from the north end). Published: the length (about 330 ft) and the triangular,
rectangular, triangular sections; the room height averages 21.5 ft. Estimated from the photographs: the level deck at
7.5 m, the high corners of the two ends at 9 m, and the floor at the elbow about a metre above the rock.

The arms are cut into slices between the outline's outer (south and east) edge and its inner (north and west) edge,
each slice a part whose roof falls from the outer edge to the inner one; `t` runs round the middle from the west end
(0) to the north end (1).
"""
import math

# OpenStreetMap way 961525329, [lon, lat]: the outer edge from the west end round the elbow to the north end, then the
# inner edge the same way.
OUTER = [(-51.1105791, 69.207832), (-51.1096338, 69.2079493), (-51.1094343, 69.2079879), (-51.1092535, 69.2080228),
         (-51.1091065, 69.2081016), (-51.1088512, 69.2085038)]
INNER = [(-51.1106804, 69.2080196), (-51.1099609, 69.2080705), (-51.1096746, 69.2081008), (-51.1095201, 69.2081317),
         (-51.1094715, 69.2081921), (-51.1093704, 69.2085479)]
NORTH_MID = (-51.1090461, 69.2085226)

DECK, HIGH = 7.5, 9.0
WEST_END, NORTH_END = 0.24, 0.74     # where the level deck begins and ends


def draw(h):
    s = h.site(0)
    xy = lambda p: ((p[0] - s.lon) * s.k, (p[1] - s.lat) * 111320)     # metres east, north of the pin
    ll = lambda e, n: [round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)]
    outer, inner = [xy(p) for p in OUTER], [xy(p) for p in INNER]

    def sample(line, t):
        seg = [math.dist(line[i], line[i + 1]) for i in range(len(line) - 1)]
        d = t * sum(seg)
        for i, L in enumerate(seg):
            if d <= L or i == len(seg) - 1:
                f = min(1.0, d / L)
                return (line[i][0] + (line[i + 1][0] - line[i][0]) * f, line[i][1] + (line[i + 1][1] - line[i][1]) * f)
            d -= L

    def heights(t):
        """(outer edge, inner edge) heights of the roof at t."""
        if t < WEST_END:
            f = max(0.0, (t - 0.03) / (WEST_END - 0.03))
            return DECK * f, HIGH + (DECK - HIGH) * f
        if t > NORTH_END:
            f = max(0.0, (0.97 - t) / (0.97 - NORTH_END))
            return HIGH + (DECK - HIGH) * f, DECK * f
        return DECK, DECK

    cuts = [0, 0.03, 0.08, 0.13, 0.18, 0.24, 0.32, 0.40, 0.46, 0.52, 0.58, 0.66, 0.74, 0.80, 0.85, 0.90, 0.95, 1.0]
    p = []
    for t0, t1 in zip(cuts, cuts[1:]):
        o0, o1, i0, i1 = sample(outer, t0), sample(outer, t1), sample(inner, t0), sample(inner, t1)
        if t1 == 1.0:
            # The north end's middle corner, so the slice keeps the outline's three-cornered end.
            ring = [ll(*o0), ll(*o1), ll(*xy(NORTH_MID)), ll(*i1), ll(*i0)]
        else:
            ring = [ll(*o0), ll(*o1), ll(*i1), ll(*i0)]
        ring.append(ring[0])
        ho, hn = heights((t0 + t1) / 2)
        mo = ((o0[0] + o1[0]) / 2, (o0[1] + o1[1]) / 2)
        mi = ((i0[0] + i1[0]) / 2, (i0[1] + i1[1]) / 2)
        down = math.degrees(math.atan2(mi[0] - mo[0], mi[1] - mo[1]))     # from the outer edge toward the inner
        if ho < hn:
            down += 180
        hi, lo, down = max(ho, hn), min(ho, hn), round(down % 360)
        lifted = 0.32 <= t0 and t1 <= 0.66
        base = 1.0 if lifted else 0
        if hi - lo < 0.05:
            p.append([[ring], base, round(hi, 2), 0, 'flat', None, 0])
        else:
            p.append([[ring], base, round(hi, 2), round(hi - max(lo, base), 2), 'skillion', down, 0])
        if lifted:
            # The elbow stands out over the rock: under it, only the inner half reaches down to the ground.
            q0 = ((o0[0] * 0.45 + i0[0] * 0.55), (o0[1] * 0.45 + i0[1] * 0.55))
            q1 = ((o1[0] * 0.45 + i1[0] * 0.55), (o1[1] * 0.45 + i1[1] * 0.55))
            r = [ll(*q0), ll(*q1), ll(*i1), ll(*i0)]
            p.append([[r + [r[0]]], 0, 1.0, 0, 'flat', None, 0])

    o = [ll(*xy(q)) for q in OUTER + [NORTH_MID] + INNER[::-1]]
    o.append(o[0])
    # Its mark on the map: the boomerang seen from above, north up, the elbow on the south-east.
    mark = ['........##.',
            '........##.',
            '........##.',
            '........##.',
            '.......###.',
            '......###..',
            '##########.',
            '#########..',
            '.######....']
    # The view from the north-east, as in the photographs: over the north arm and the elbow toward the fjord.
    return {'o': [o], 'p': p, 'v': 225, 'g': mark}
