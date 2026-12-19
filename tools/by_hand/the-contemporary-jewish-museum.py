"""The Contemporary Jewish Museum, 736 Mission Street, San Francisco (Jessie Street Substation, Willis Polk, 1907;
gutted and extended by Daniel Libeskind, opened 2008).

From the photographs on Wikimedia Commons (an aerial view straight down on the roof, "AerialCJM.jpg"; the brick front
along Jessie Square, "Contemporary Jewish Museum, San Francisco (2013).JPG" and "2017 ... Jessie Street Substation.jpg";
the Yud from Yerba Buena Lane, "(16870725773).jpg" and "(5686827073).jpg"), Esri satellite imagery, and OpenStreetMap's
outline (way 118106934, height 14 m), which is right and is kept. The substation is one long brick block on the
north-west side of Jessie Square, its long front to the square; at its south-west end Libeskind's Yud, a tilted blue
steel box, stands on the ground and leans out over the square and back over the old roof; the Chet, a slanting blue
slab, runs diagonally along the roof and comes down to the ground beside the Yud at the entrance.
Published: the Yud gallery rises to 65 ft (19.8 m) above its second-floor floor; the entry hall is 200 ft long and
50 ft high. Estimated: the substation's cornice at 15.5 m (OSM says 14 m, but the 50 ft hall stands inside it); the
Yud's peak at 26.5 m and its shape, taken from the photographs; the Chet 3 m above the roof.
`along` runs south-west to north-east along the substation's back wall (bearing 45.3), from the Yud end (along = 0,
the outline's west corner) to the north-east end at 82 m; `out` runs south-east towards Jessie Square and Mission
Street; the brick front is at out = 24.2. The substation proper runs from along = 10.4 to 82.
"""


def _hull(pts):
    pts = sorted(set((round(x, 3), round(y, 3)) for x, y in pts))
    if len(pts) < 3:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for q in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], q) <= 0:
            lo.pop()
        lo.append(q)
    for q in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], q) <= 0:
            up.pop()
        up.append(q)
    return lo[:-1] + up[:-1]


def _section(verts, z):
    """The plan of a convex solid (the hull of `verts`, (along, out, height)) cut at height z."""
    pts = [(a, o) for a, o, h in verts if abs(h - z) < 1e-9]
    for i, (a1, o1, h1) in enumerate(verts):
        for a2, o2, h2 in verts[i + 1:]:
            if (h1 - z) * (h2 - z) < 0:
                t = (z - h1) / (h2 - h1)
                pts.append((a1 + t * (a2 - a1), o1 + t * (o2 - o1)))
    return _hull(pts)


def draw(h):
    s = h.site(45.3, 37.785845, -122.404111)
    part = h.part
    p = []
    # The substation: the long brick block to its cornice.
    p.append(part(s.box(10.4, 81.9, 0, 24.2), 0, 15.5))
    # The Chet on the roof: a dark slab laid diagonally, from the north-west side by the Yud to the square side further on.
    p.append(part(s.ring([(12.7, 3.0), (60.0, 10.4), (60.0, 24.2), (26.0, 17.0)]), 15.5, 18.5))
    # The Chet's foot: it slants down to the ground beside the Yud, over the glazed entrance.
    for a0, top in ((-2.0, 6.0), (2.0, 9.5), (6.0, 13.0), (10.0, 16.5)):
        p.append(part(s.box(a0, a0 + 4.0 if a0 < 10 else 14.0, 0.5, 10.5), 0, top))
    # The Yud: a tilted box standing on the ground at the end, leaning out over Jessie Square and back over the roof,
    # its top sloping down to the north-west; cut into slices.
    yud = [(-2.6, 10.1, 0), (-3.7, 20.8, 0), (0.3, 28.3, 0), (11.0, 24.2, 0), (9.0, 11.0, 0),
           (12.0, 30.0, 5.0), (0.0, 29.0, 21.0), (15.0, 25.0, 26.5), (21.0, 12.0, 21.0), (-1.0, 10.0, 17.0)]
    levels = [0, 4, 8, 12, 16, 19, 21.5, 23.5, 25, 26.5]
    for z0, z1 in zip(levels, levels[1:]):
        cut = _section(yud, (z0 + z1) / 2)
        if len(cut) >= 3:
            p.append(part(s.ring(cut), z0, z1))
    # The ground the building covers, as OpenStreetMap outlines it.
    outline = [(0, 0), (81.8, 0), (81.8, 18.5), (81.9, 24.2), (31.0, 24.2), (10.4, 24.2), (0.3, 28.3), (-3.7, 20.8),
               (-2.6, 10.1), (-1.2, 9.3)]
    # Its mark: the tilted Yud rising at the end of the long low brick block.
    mark = ['...#.......',
            '..###......',
            '.#####.....',
            '#######....',
            '.#######...',
            '.##########',
            '..#########',
            '..#.#.#.#.#',
            '..#########',
            '..#########']
    # Seen from the south across Jessie Square and Mission Street: the Yud on the left, the brick front to the right.
    return {'o': [s.ring(outline)], 'p': p, 'v': 350, 'g': mark}
