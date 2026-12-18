"""Oslo Opera House (Operahuset), Kirsten Flagstads plass 1, Bjørvika (Snøhetta, competition 2000, built 2003 to 2008).

The house is known for its roof: one white marble plane that rises from the fjord at the west end up to a flat top
over the foyer, so that people walk up onto it. On that top stand the glass foyer, whose west wall faces the water,
and the white aluminium fly tower; behind it, to the east, the production wing with its offices (four and five storeys)
around a court, and a second, lower stage tower on the north side.
Sources: OpenStreetMap (way 810259696, "Operahuset i Oslo", and its building:parts: foyer, main stage 35 m, small
stage 25 m, production areas 15 to 20 m); the Wikipedia article (foyer windows 15 m high); Structurae (207 m long,
110 m wide); budowle.pl (35.1 m high); Tek.no (the grid 26 m above the stage floor); and Wikimedia Commons
photographs: "Oslo Opera House seen from Langkaia.JPG" (the roof slope and the foyer from the west),
"Oslo Opera house From the Sea 3.jpg" (the south side, the ramp rising east), and the aerial views "Air operaen.jpg"
(from the north-west), "Operahuset.jpg", "Bjorvika Aerial.jpg" and "Air opera barcode.jpg" (from the south-west).
Plan: OpenStreetMap's outline and parts agree with the aerial photographs, so the outline is theirs, as are the fly
tower, the small stage tower and the production wing with their mapped heights. What is drawn by hand is the roof:
OpenStreetMap gives the west part as an 8 m block. It is drawn here as one plane falling toward the fjord (bearing
296), from the flat top at 23 m about 150 m from the west edge down to half a metre at the water, cut into strips
square to the slope, each a part with a one-way (skillion) roof so that the page draws one plane (the --check picture
shows each strip at its top, as steps). The slope is estimated so that the foyer's west wall stands about 14 m above
the roof where it meets it (published 15 m); the flat top at 23 m follows OpenStreetMap's foyer height and the
photographs (level with the top of the foyer glass); the fly tower at 35 m is published.
Frame: `along` runs east-south-east down the south facade, from the south-west corner at the water (bearing 115.8);
`out` runs square to it toward the fjord, so the building lies at negative `out` (0 at the south edge, about -120 at
the north edge by the road). The pin stands on the building, on the roof by the foyer.
"""

BEARING = 115.8
ORIGIN = (59.907426, 10.750549)     # the south-west corner, where the roof meets the water
TOP = 23.0                          # the flat top over the foyer
FOOT = 150.0                        # how far east of the west edge the slope reaches the top

# The outline, as OpenStreetMap maps it, in metres (along, out).
OUTLINE = [(-17.5, -101.3), (-5.1, -29.7), (-7.3, -29.1), (-4.2, -24.1), (0.0, 0.0), (149.0, 0.1), (148.3, -12.6),
           (223.5, -12.7), (212.7, -76.4), (209.1, -76.2), (209.0, -87.9), (210.8, -88.0), (204.8, -123.2),
           (151.1, -123.3), (151.1, -121.0)]
# The production wing and the stage towers, as OpenStreetMap maps them: (ring, base, top).
MAPPED = [
    ([(151.1, -121.0), (94.0, -114.5), (118.1, -88.0), (173.3, -12.7), (197.0, -12.8), (189.4, -30.8), (164.4, -30.9),
      (164.3, -57.9), (178.1, -57.9), (151.9, -121.1)], 0, 20.0),                       # production, north and middle
    ([(209.0, -87.9), (210.8, -88.0), (204.8, -123.2), (151.1, -123.3), (151.1, -121.0), (151.9, -121.1),
      (165.5, -88.2)], 0, 15.0),                                                        # production, north-east
    ([(178.1, -57.9), (193.2, -58.0), (193.2, -30.8), (189.4, -30.8), (197.0, -12.8), (223.5, -12.7), (212.7, -76.4),
      (170.7, -75.8)], 0, 18.0),                                                        # offices round the court
    ([(170.7, -75.8), (165.5, -88.2), (204.6, -87.9), (204.5, -76.3)], 0, 15.0),
    ([(193.2, -58.0), (219.2, -58.0), (223.8, -30.8), (193.2, -30.8)], 18.0, 23.0),      # the top office floor
    ([(189.0, -44.5), (189.0, -51.4), (193.2, -51.4), (193.2, -31.3), (164.8, -31.2), (164.8, -44.4)], 0, 3.0),
    ([(128.7, -102.3), (128.6, -79.6), (149.1, -79.6), (149.1, -102.1)], 0, 25.0),       # the small stage's tower
    ([(106.6, -62.9), (106.7, -32.8), (130.7, -32.9), (130.6, -63.0)], 0, 35.0),         # the fly tower
]
# The glass foyer under the flat top: its west wall faces the fjord, its long south wall looks over the ramp.
FOYER = [(65.4, -24.7), (60.1, -54.0), (118.1, -88.0), (165.1, -23.8)]


def clip(poly, keep):
    """The part of a polygon where keep(p) >= 0 (keep is linear)."""
    out = []
    for i in range(len(poly)):
        a, b = poly[i], poly[(i + 1) % len(poly)]
        ka, kb = keep(a), keep(b)
        if ka >= 0:
            out.append(a)
        if (ka >= 0) != (kb >= 0):
            t = ka / (ka - kb)
            out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return out


def z(a):
    return max(0.5, min(TOP, 0.5 + (TOP - 0.5) * a / FOOT))


def draw(h):
    s = h.site(BEARING, *ORIGIN)
    part = h.part
    p = []
    # The roof slope: strips across the house, rising east from the water to the flat top. East of the diagonal line
    # from the north edge to the foyer's east corner the production wing takes over, so the strips stop there.
    (x0, y0), (x1, y1) = (94.0, -114.5), (173.3, -12.7)
    west_of_wing = lambda q: (x1 - x0) * (q[1] - y0) - (y1 - y0) * (q[0] - x0)
    edges = [-17.5 + (FOOT + 17.5) * i / 8 for i in range(9)]
    for a0, a1 in zip(edges, edges[1:]):
        r = clip(clip(clip(OUTLINE, lambda q: q[0] - a0), lambda q: a1 - q[0]), west_of_wing)
        if len(r) < 3:
            continue
        lo, hi = max(a0, min(q[0] for q in r)), min(a1, max(q[0] for q in r))
        top, eave = round(z(hi), 2), round(z(lo), 2)
        if top - eave < 0.05:
            p.append(part(s.ring(r), 0, top))
        else:
            p.append([[s.ring(r)], 0, top, round(top - eave, 2), 'skillion', round((BEARING + 180) % 360), 0])
    # The foyer and the flat top over it, at 23 m; the glass stands about 14 m above the slope at its west wall.
    p.append(part(s.ring(FOYER), 0, TOP))
    # The production wing, the offices and the two stage towers, as mapped.
    for ring, base, top in MAPPED:
        p.append(part(s.ring(ring), base, top))
    o = [s.ring(OUTLINE)]
    # Its mark: the house from the fjord, the roof rising from the water to the foyer, the fly tower above.
    mark = ['......##...',
            '......##...',
            '......##...',
            '...########',
            '..#.......#',
            '.###....###',
            '#######.###',
            '###########']
    # Seen from the south-west, from Langkaia and the fjord: the camera looks north-east up the slope at the foyer.
    return {'o': o, 'p': p, 'v': 55, 'g': mark}
