"""Museum MMK fuer Moderne Kunst, Domstrasse 10, Frankfurt am Main (Hans Hollein; competition won 1983, built 1987 to
1991, opened 6 June 1991), the triangular "Tortenstueck" (piece of cake) between Domstrasse, Braubachstrasse and
Berliner Strasse. Only this building, MMK's first house; the Zollamt and TOWER MMK venues are drawn apart, if at all.

Sources: OpenStreetMap way 35216115 ("Museum MMK", wikidata Q456994), whose outline is kept as it is, and the
pin sits inside it; the German Wikipedia article (triangular plan, three exhibition storeys over a mezzanine above
the entrance and cafe, height kept to that of the surrounding blocks); Wikimedia Commons photographs
"Museum fuer Moderne Kunst Portalseite.jpg" (the entrance prow at Domstrasse and Braubachstrasse, the curved
colonnade on Domstrasse to its left), "Museum fuer Moderne Kunst NO.jpg" (the long Berliner Strasse wall: a low
flush wall, an upper wall set back above it, the stepped red sandstone bow at the east end),
"Museum fuer Moderne Kunst Bug.jpg" and "Braubachstrasse-MMK-Berliner-Strasse-2014-Ffm-515.jpg" (the east bow: a
low plinth at the point, a red block, a red tower behind it with the fan sculpture, white flanks stepping up),
"MMK-1-Dom-MMK-III-01-2016-Ffm-579.jpg" (the north-west corner from Berliner Strasse) and
"MMK-I-2017-Ffm-Altstadt-651.jpg" (from the cathedral tower: the Braubachstrasse wall with its half-round window,
a row of hipped glass roofs behind each long wall and a tall glazed lantern between them).

No height is published. All heights are estimates from the photographs, scaled by people at the doors: the walls
about 20 m, the entrance prow about 25 m, the set-back line on Berliner Strasse at about 12 m, the glass roofs
about 3 m over the walls, the lantern about 6 m; at the east bow the plinth about 4.5 m, the red block 11 m, the
flanks 16 m and the red tower 21 m. The places of the glass roofs and lantern are read off the cathedral-tower view.

`along` runs up Braubachstrasse from the entrance prow (the outline's south-west corner) to the east bow, 96 m;
`inn` runs square to it into the block, to the north-west (the frame's `out` is -inn). Berliner Strasse is the
line from the bow (along 96, inn 0) to the north-west corner (along 24.6, inn 41.7); Domstrasse is the curved side.
"""

OUTLINE = [[8.684566, 50.1117093], [8.6845627, 50.1117291], [8.6845374, 50.1118234], [8.6845155, 50.1118206],
           [8.684503, 50.1118344], [8.6844913, 50.1118504], [8.684479, 50.1118704], [8.6844682, 50.1118903],
           [8.6844599, 50.1119099], [8.6844511, 50.1119308], [8.6844447, 50.1119533], [8.6844389, 50.111974],
           [8.6844362, 50.111989], [8.6844336, 50.1120124], [8.6844321, 50.1120358], [8.6844332, 50.1120594],
           [8.6844361, 50.1120887], [8.6844697, 50.1120943], [8.6844599, 50.1121388], [8.684981, 50.1121939],
           [8.6849931, 50.1122021], [8.6850055, 50.112209], [8.685023, 50.1122159], [8.6850386, 50.1122191],
           [8.6850513, 50.1122203], [8.6850702, 50.11222], [8.685087, 50.1122176], [8.6851024, 50.1122139],
           [8.6851185, 50.1122086], [8.685603, 50.1122597], [8.6849451, 50.1119112], [8.6849053, 50.1118839],
           [8.6848749, 50.1118741], [8.6848857, 50.1118668], [8.68486, 50.1118525], [8.6848501, 50.1118601],
           [8.6848292, 50.1118435], [8.684801, 50.1118347], [8.6847796, 50.1118179], [8.6847487, 50.1118059],
           [8.6847293, 50.1117909], [8.6846136, 50.111729], [8.6846079, 50.1117331], [8.684566, 50.1117093]]

BOW = (96.1, 0.0)        # the east point
NW = (24.6, 41.7)        # the corner of Domstrasse and Berliner Strasse


def clip(poly, f):
    """The part of a polygon (list of (along, inn)) where f >= 0; f is linear."""
    out = []
    for i in range(len(poly)):
        p, q = poly[i], poly[(i + 1) % len(poly)]
        fp, fq = f(*p), f(*q)
        if fp >= 0:
            out.append(p)
        if (fp >= 0) != (fq >= 0):
            t = fp / (fp - fq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    clean = []
    for p in out:
        if not clean or abs(p[0] - clean[-1][0]) + abs(p[1] - clean[-1][1]) > 0.05:
            clean.append(p)
    if len(clean) > 1 and abs(clean[0][0] - clean[-1][0]) + abs(clean[0][1] - clean[-1][1]) <= 0.05:
        clean.pop()
    return clean


def draw(h):
    s = h.site(50.4, OUTLINE[0][1], OUTLINE[0][0])
    part = h.part
    base = [(a, -o) for a, o in (s.of(p) for p in OUTLINE[:-1])]

    # Distance in from Berliner Strasse, and the block's width there.
    dx, dy = NW[0] - BOW[0], NW[1] - BOW[1]
    ln = (dx * dx + dy * dy) ** 0.5
    def north(a, i):          # metres inside the Berliner Strasse line
        return ((a - BOW[0]) * dy - (i - BOW[1]) * dx) / -ln
    def width(a):
        return (BOW[0] - a) * NW[1] / (BOW[0] - NW[0])

    def region(*fs):
        poly = base
        for f in fs:
            poly = clip(poly, f)
            if len(poly) < 3:
                return None
        return poly

    def ring(poly):
        return s.ring([(a, -i) for a, i in poly])

    def box(a0, a1, i0, i1):
        return s.box(a0, a1, -i0, -i1)

    p = []
    def add(poly, lo, hi, roof=0, shape=''):
        if poly:
            p.append(part(ring(poly), lo, hi, roof, shape))

    # The body, from the prow to where the bow begins: walls of about 20 m, the Berliner Strasse wall set back
    # 2.5 m above a lower flush wall (with the round glass bay) of about 12 m.
    add(region(lambda a, i: 72 - a, lambda a, i: north(a, i) - 2.5), 0, 20.0)
    add(region(lambda a, i: 72 - a, lambda a, i: 2.5 - north(a, i), lambda a, i: a - 12), 0, 12.0)
    # The entrance prow at Domstrasse and Braubachstrasse, a narrow white wedge standing above the walls.
    add(region(lambda a, i: 11 - a, lambda a, i: 12 - i), 0, 25.0)
    # The east bow: white flanks, the red block, the low plinth at the point, the red tower behind the block.
    add(region(lambda a, i: a - 72, lambda a, i: 79 - a), 0, 16.0)
    add(region(lambda a, i: a - 79, lambda a, i: 86 - a), 0, 11.0)
    add(region(lambda a, i: a - 86), 0, 4.5)
    w = width(75)
    p.append(part(box(70, 79, 0.3 * w, 0.7 * w), 0, 21.0))
    # The roofs: hipped glass roofs behind each long wall, and the tall glazed lantern between them.
    for a0, a1, i0, i1 in ((12, 32, 2.5, 12), (33, 58, 2.5, 12), (14, 25, 16, 27), (26, 39, 15, 25), (58, 70, 5, 13)):
        p.append(part(box(a0, a1, i0, i1), 20.0, 23.0, 3.0, 'hipped'))
    p.append(part(box(40, 55, 14, 21.5), 20.0, 26.0))

    # Its mark: the entrance prow from the corner, the colonnade to its left, the arcade along the foot.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#.#.#####.',
            '.#.#.######',
            '.#.#.####.#',
            '.#.#.######',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the corner of Domstrasse and Braubachstrasse, as in the photographs: the camera looks north-north-east.
    return {'o': [OUTLINE], 'p': p, 'v': 20, 'g': mark}
