"""Tjibaou Cultural Centre (ADCK), Tina peninsula, Nouméa (Renzo Piano Building Workshop, 1991-1998).

Ten "cases", horseshoes of tall curved iroko ribs, stand in a row along the south-east side of a low spine of galleries
and offices, their backs to the trade wind off the sea. Checked in December 2026 against photographs from the sea, the
lagoon side, the north and the air (Fondazione Renzo Piano's project file, ArchDaily) and Esri World Imagery, and
against the architect's own drawings in that file: the permit drawings of 1996 (sections through cases 4 and 6, the
long elevation), the floor plan and the sheet "Geometry roof cases".

From the drawings: which case is small (1, 7, 8, 10), medium (3, 4, 5) or large (2, 6, 9); their heights, 20, 22 and
28 m above their own floor (Fondazione; the sections give 22.0 and 28.0); the inner ring of posts, 4.34, 5.62 and
6.88 m in radius; the ribs' curve, about 2.6 m outside that ring a third of the way up and back over it at the tip;
the ribs growing shorter from the back round to the front, to a little under half; the room inside, whose flat roof
falls at one slope from the back to the spine; and the roof of the spine and of the square hall, one level roof 3.15 m
above the cases' floor. Where each case stands, and the outlines of the spine and the hall, are OpenStreetMap's (ways
62112116, 62111927 and the ten case circles), and agree with the aerial view. OpenStreetMap's points are metres east
and north of the pin.

Simplified: every part stands on one level. In truth the floor of cases 1 and 2 is nearly 4 m lower than that of cases
3 to 7, and the ground drops on the lagoon side, where the spine and hall show up to 3 m more wall. Estimated: how far
the slats climb below the free ends of the ribs, and only every second rib's free end is drawn.
"""
import math

# The spine and the hall, as OpenStreetMap outlines them (metres east, north of the pin).
SPINE = [(-97.5, -87.2), (-94.7, -92.9), (-102.0, -99.5), (-100.8, -102.5), (-104.8, -106.1), (-102.3, -110.0),
         (-91.3, -101.3), (-89.1, -99.8), (-77.6, -90.7), (-71.9, -86.3), (-65.6, -81.3), (-61.1, -77.4), (-57.8, -74.7),
         (-39.9, -59.1), (-38.4, -57.7), (-35.4, -55.0), (-26.4, -46.8), (-20.7, -41.8), (-14.4, -36.1), (-9.6, -31.5),
         (-7.4, -29.5), (-3.3, -25.5), (10.0, -12.8), (15.7, -7.2), (17.4, -5.4), (28.2, 5.8), (31.2, 9.1), (32.9, 10.9),
         (40.8, 19.7), (46.8, 26.9), (48.4, 28.8), (59.8, 42.2), (61.4, 44.0), (66.2, 50.0), (62.2, 53.0), (59.1, 48.8),
         (55.9, 51.5), (52.5, 47.0), (47.0, 51.4), (43.4, 47.6), (38.2, 51.8), (34.1, 47.8), (31.7, 50.0), (13.6, 30.1),
         (10.1, 26.3), (18.2, 18.4), (-7.4, -7.5), (-2.7, -12.8), (-7.3, -17.6), (-14.9, -10.1), (-18.9, -13.5),
         (-21.3, -11.1), (-32.9, -22.6), (-31.0, -25.3), (-56.6, -48.7), (-49.8, -56.6), (-58.6, -64.8), (-63.9, -59.9),
         (-67.5, -62.8), (-70.1, -60.2), (-74.0, -63.2), (-76.2, -60.2), (-83.3, -66.0), (-81.0, -68.6), (-96.1, -81.3),
         (-94.6, -83.9)]
HALL = [(-6.3, 44.5), (-31.9, 18.5), (-7.4, -7.5), (18.2, 18.4), (10.1, 26.3)]
# The cases from north-east (1) to south-west (10): middle (east, north) and size, S small, M medium, L large.
CASES = [(65.3, 40.0, 'S'), (54.9, 23.5, 'L'), (35.7, 6.1, 'M'), (20.3, -10.1, 'M'), (-5.0, -34.4, 'M'),
         (-18.0, -49.8, 'L'), (-33.7, -60.9, 'S'), (-55.4, -79.9, 'S'), (-68.8, -93.6, 'L'), (-85.3, -103.8, 'S')]
# Radius of the inner posts, height, number of ribs, angle between ribs, the end ribs' height as a share of the tallest,
# the top of the room's roof at the back.
SIZE = {'S': (4.34, 20.0, 19, 12.8, 0.48, 9.9), 'M': (5.62, 22.0, 25, 10.0, 0.46, 11.4), 'L': (6.88, 28.0, 31, 8.2, 0.44, 12.6)}
ROOF = 3.15
# The ribs' line in section: height as a share of the tallest rib, metres outside the inner posts.
CURVE = [(0, 0.7), (0.12, 1.9), (0.32, 2.6), (0.55, 2.2), (0.78, 1.2), (1, 0)]


def bulge(f):
    for (f0, b0), (f1, b1) in zip(CURVE, CURVE[1:]):
        if f <= f1:
            return b0 + (b1 - b0) * (f - f0) / (f1 - f0)
    return 0.0


def draw(h):
    s = h.site(226)
    part = h.part

    def ring(pts):
        r = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in pts]
        return r + [r[0]]

    p = [part(ring(SPINE), 0, ROOF), part(ring(HALL), 0, ROOF)]
    o = [ring(SPINE), ring(HALL)]
    for i, (e, n, size) in enumerate(CASES):
        r, top, ribs, step, end, room = SIZE[size]
        back = 130 + 10 * i / 9          # the bearing a case turns its back to: the spine curves by about 10 degrees

        def at(deg, rad):
            """A point `rad` from the middle, `deg` round from the back."""
            b = math.radians(back + deg)
            return (e + rad * math.sin(b), n + rad * math.cos(b))

        def shell(half, r0, r1):
            k = max(4, round(half / 7))
            t = [half * (2 * j / k - 1) for j in range(k + 1)]
            return ring([at(d, r1) for d in t] + [at(d, r0) for d in reversed(t)])

        last = (ribs - 1) / 2

        def height(j):                     # of rib j, counted from the back
            return top * (1 - (1 - end) * abs(j) / last)

        # The room: a round wall, cut straight where it opens to the spine, under a roof that falls to the spine.
        q = part(ring([at(d, r) for d in range(-139, 140, 278 // 20)] + [at(139, r)]), 0, room, room - ROOF, 'skillion')
        q[5] = round(back + 180) % 360
        p.append(q)
        # The slatted skin on the ribs, in bands that reach less far round as they rise.
        free = 0.1 * top                   # the ribs' bare ends
        low = height(last) - free
        cuts = [0, low / 2, low] + [low + (top - free - low) * j / 4 for j in range(1, 5)]
        for j, (z0, z1) in enumerate(zip(cuts, cuts[1:])):
            half = last * step if j < 2 else last * step * (top - free - (z0 + z1) / 2) / (top - free - low)
            mid = r + bulge((z0 + z1) / 2 / top)
            p.append(part(shell(half, mid - 0.35, mid + 0.35), round(z0, 1), round(z1, 1)))
            if j == 1:
                o.append(ring([at(d, mid + 0.35) for d in range(0, 360, 15)]))
        # The bare ends of the ribs above it.
        for j in range(-int(last // 2 * 2), int(last) + 1, 2):
            z1 = height(j)
            z0 = max(low, z1 - 1.8 * free)
            mid, d = r + bulge((z0 + z1) / 2 / top), j * step
            w = math.degrees(0.15 / mid)
            p.append(part(ring([at(d - w, mid - 0.3), at(d - w, mid + 0.3), at(d + w, mid + 0.3), at(d + w, mid - 0.3)]),
                          round(z0, 1), round(z1, 1)))
    # Its mark: the row of shells seen from the sea, large and small, over the spine.
    mark = ['....#......',
            '...##...#..',
            '..###..##..',
            '..##..###.#',
            '#.##.####.#',
            '#.##.###.##',
            '###########',
            '###########']
    # Seen from the sea side, as in the photographs: the camera looks north-west across the row of cases.
    return {'o': o, 'p': p, 'v': 316, 'g': mark}
