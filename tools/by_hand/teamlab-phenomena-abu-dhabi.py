"""teamLab Phenomena Abu Dhabi, Saadiyat Cultural District (teamLab Architects with MZ Architects, opened 18 April 2025).

One white building in glass-fibre concrete panels on the channel shore, south-east of the Natural History Museum. Its
plan is a cluster of rounded lobes. The facade wall rises and dips round the plan and curls over into a rolling roof,
which carries two features: an oval crater with a raised rim west of the middle, and a flat-topped mesa with rounded
corners at the east end. Published: building area 12,157 sq m, gross floor area 17,367 sq m (teamLab Architects'
project page). Sources: the project page's photographs (the aerial from the north, with the crater and the mesa and the
channel and Sheikh Khalifa Bridge behind; the aerial from over the water with the Louvre and the Zayed National Museum
behind; the entrance arch at ground level; the long view of the dipping facade) and its long section (the person drawn
in it gives the scale), and Esri satellite imagery (the places and sizes of the crater and the mesa). OpenStreetMap's
outline (way 1389945173, tagged with the name and architect MZ Architects, about 145 by 135 m) is kept as the ground and
the edge of the facade. No heights are published: the crater rim (30.5 m, the section's peak), the mesa (25 m), the roof
(about 22 m), the facade lip (9 m in its dips to 19 m at the east end, about 6 m for the entrance arch) are estimates
from the section and the photographs. The rolling roof is drawn as three bands stepped in from the outline, each band
in runs round the plan whose heights follow the facade's ups and downs. `along` runs east, `out` runs south;
(0, 0) is the pin, which stands on the roof near its middle.
"""
import math

OUTLINE = [[54.4052454, 24.5280008], [54.4053036, 24.5280574], [54.4053862, 24.5280769], [54.4054674, 24.5280533],
           [54.4055222, 24.5279938], [54.4055335, 24.5279169], [54.4055811, 24.5278296], [54.4056445, 24.5277973],
           [54.4056775, 24.5277327], [54.4056724, 24.5276819], [54.4056496, 24.5276404], [54.4056978, 24.5275527],
           [54.4057003, 24.5274581], [54.4056851, 24.5273265], [54.4055887, 24.5272273], [54.4054948, 24.527188],
           [54.4054492, 24.5272019], [54.4054162, 24.527225], [54.4053654, 24.527195], [54.4053857, 24.5271488],
           [54.4053705, 24.5270934], [54.405061, 24.5269019], [54.4049494, 24.5268719], [54.4048479, 24.5268742],
           [54.4047186, 24.5269434], [54.4046551, 24.5270173], [54.4046399, 24.5270865], [54.4045968, 24.527045],
           [54.404512, 24.5270219], [54.4044293, 24.5270768], [54.4043913, 24.5271465], [54.4044015, 24.527218],
           [54.4043101, 24.5272457], [54.4042696, 24.5272988], [54.4042746, 24.5273888], [54.4043304, 24.5274511],
           [54.4043862, 24.5274811], [54.404366, 24.5275665], [54.404404, 24.5276311], [54.4044674, 24.5276542],
           [54.4045131, 24.5277027], [54.4045156, 24.5277742], [54.4045537, 24.5278342], [54.4046171, 24.5278619],
           [54.4046957, 24.5278596], [54.4047236, 24.5279035], [54.4047718, 24.5279196], [54.4048505, 24.5279242],
           [54.4050433, 24.5278804]]

# The facade lip, by compass bearing round the plan's middle (degrees from north, clockwise): its height in metres,
# taken straight between these and rounded to steps of 2 m.
LIP = [(0, 15), (25, 12), (45, 10), (90, 18), (115, 19), (140, 18), (175, 13), (215, 11), (255, 9), (300, 11),
       (335, 15), (360, 15)]


def draw(h):
    s = h.site(90)
    part = h.part
    p = []
    pts = [s.of(q) for q in OUTLINE]                   # (along, out) = (east, south)
    ca = sum(a for a, _ in pts) / len(pts)
    co = sum(o for _, o in pts) / len(pts)

    def shrink(i, f):
        a, o = pts[i % len(pts)]
        return (ca + (a - ca) * f, co + (o - co) * f)

    def lip(i, j):
        a = (pts[i][0] + pts[j % len(pts)][0]) / 2 - ca
        o = (pts[i][1] + pts[j % len(pts)][1]) / 2 - co
        az = math.degrees(math.atan2(a, -o)) % 360
        for (z0, h0), (z1, h1) in zip(LIP, LIP[1:]):
            if z0 <= az <= z1:
                return 2 * round((h0 + (h1 - h0) * (az - z0) / (z1 - z0)) / 2)

    # Group the outline's edges into runs of one lip height.
    n = len(pts)
    heights = [lip(i, i + 1) for i in range(n)]
    first = next(i for i in range(n) if heights[i] != heights[i - 1])
    runs, i = [], first
    while i < first + n:
        j = i
        while j + 1 < first + n and heights[(j + 1) % n] == heights[i % n]:
            j += 1
        runs.append((i, j + 1, heights[i % n]))
        i = j + 1

    # Three bands stepped in from the facade, each run of the facade with its own heights: the lip, then the roof
    # rising behind it towards its middle.
    bands = [(1.0, 0.86), (0.86, 0.72), (0.72, 0.58)]
    for i0, i1, L in runs:
        tops = [L, max(L + 2, 15), max(L + 3, 19.5)]
        for (f0, f1), top in zip(bands, tops):
            ring = [shrink(k, f0) for k in range(i0, i1 + 1)] + [shrink(k, f1) for k in range(i1, i0 - 1, -1)]
            p.append(part(s.ring(ring), 0, top))
    # The roof's middle.
    p.append(part(s.ring([shrink(k, 0.58) for k in range(n)]), 0, 22))

    def oval(a, o, ra, ro, m=32):
        return s.ring([(a + ra * math.cos(2 * math.pi * k / m), o + ro * math.sin(2 * math.pi * k / m)) for k in range(m)])

    def rounded(a, o, ha, ho, r, m=6):
        q = []
        for ka, ko, d0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
            for k in range(m + 1):
                t = math.radians(d0 + 90 * k / m)
                q.append((a + ka * (ha - r) + r * math.cos(t), o + ko * (ho - r) + r * math.sin(t)))
        return s.ring(q)

    # The swell between the crater and the mesa.
    p.append(part(oval(2, -2, 28, 26), 0, 23.5))
    # The crater, west of the middle: the mound, then the oval rim (38 by 27 m) round a shallow dish.
    ac, oc = -29, 9.5
    p.append(part(oval(ac, oc, 33, 25), 0, 25.5))
    p.append(part(oval(ac, oc, 26, 19.5), 0, 28))
    for d0 in (0, 180):
        t = [math.radians(d0 + 180 * k / 16) for k in range(17)]
        rim = [(ac + 19 * math.cos(x), oc + 13.5 * math.sin(x)) for x in t]
        rim += [(ac + 13 * math.cos(x), oc + 8.5 * math.sin(x)) for x in reversed(t)]
        p.append(part(s.ring(rim), 28, 30.5))
    # The mesa at the east end: its sloping sides, then the flat top with rounded corners (about 36 by 38 m).
    am, om = 37, 9.5
    p.append(part(rounded(am, om, 23, 23, 10), 0, 23))
    p.append(part(rounded(am, om, 18, 19, 8), 0, 25))
    # The entrance arch in the notch on the north side is too small to draw; the ground is OpenStreetMap's outline.
    o = OUTLINE + [OUTLINE[0]]
    # Its mark: the facade as seen from the north, a tall curled end, a dip, a hump over the arched entrance.
    mark = ['##.........',
            '###......##',
            '####....###',
            '#####..####',
            '###########',
            '###########',
            '########.##',
            '#######...#',
            '#######...#']
    # The entrance side, as in the photographs from the arrival road: the camera looks south-south-west.
    return {'o': [o], 'p': p, 'v': 195, 'g': mark}
