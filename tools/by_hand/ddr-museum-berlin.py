"""DDR Museum, Karl-Liebknecht-Strasse 1, Berlin-Mitte: a tenant at quay level in the hotel block of the CityQuartier
DomAquaree (nps tchoban voss, opened 2004; four blocks of hotel, flats, offices and shops between the Spree and the
Spandauer Strasse). The museum (opened 2006) fills the river front of the hotel block (Radisson Collection,
Karl-Liebknecht-Strasse 3, the block with the central atrium that held the AquaDom), under the hotel's riverside
terrace, facing the Berliner Dom across the Spree. Drawn: that whole hotel block, with the museum's stone plinth in
front of it. The other DomAquaree blocks to the north and east are separate buildings and are not drawn.

Sources: OpenStreetMap relation 12706358 (the hotel block, building=hotel, 7 levels plus 2 roof levels in glass,
wikidata Q115730941), its outer way 202156992 and the atrium way 942602863; way 175149971 ("DDR-Museum", level -1,
addr Karl-Liebknecht-Strasse 1, wikidata Q573322), the museum's own floor under the terrace. Kardorff and
architectura.nl project pages (architect, 2003/2004, ensemble of four blocks). Wikimedia Commons photographs:
"DDR-Museum und Schiff, 2017.jpg" (the river front from the south-west: seven stone storeys with balconies, a blue
glass roof curving back over the eaves on all sides with rounded corners, the stone plinth with the museum's doors
at quay level and the terrace on top), "Berlin DDR-Museum an der Spree 01.jpg" (the same front, square on),
"20240815 DDR Museum.jpg" (from the Dom tower: the plinth, terrace and steps down to the quay),
"Berlin-Mitte DomAquaree 05-2014.jpg" (the hotel from the Karl-Liebknecht-Strasse with the same curved glass roof,
beside the corner block on the Spandauer Strasse).

Published: the plan (OpenStreetMap; the block is close to a square of about 67 by 67 m) and the storey counts.
Estimated from the photographs (storeys about 3.2 m, a taller ground floor): stone walls to 23.5 m, the glass roof
curving in by about 6 m to a flat top at 30.5 m; the atrium roof at 24 m; the museum's plinth 3 m above the street
plane (it stands at quay level, which is lower than the streets behind; the model stands on one level).

Positions are taken in metres east and north of the pin; `along` runs north and `out` east (h.site(0)). The river
front is the block's south-west side, from its west corner at about (28, -8) to its south corner at (-30, 26) in
(along, out); the museum's plinth stands out from it between along -20 and 16. The camera looks north-east at it.
"""
import math

# The hotel block's four corners, from OpenStreetMap way 202156992 (east, north of the pin, in metres); the extra
# mapped nodes on its sides lie on these straight lines.
BLOCK = [(43.3, 71.6), (77.0, 13.7), (25.6, -30.0), (-8.4, 28.1)]

# The museum under the terrace (way 175149971), from where it leaves the hotel's river wall to where it rejoins it.
MUSEUM = [(15.8, -13.3), (7.2, -18.4), (4.0, -20.3), (-2.7, -9.0), (-13.4, 9.0), (-1.4, 16.1)]

# The atrium (way 942602863), as mapped.
ATRIUM = [
    [13.4024861, 52.5196933], [13.4025009, 52.5196721], [13.4025049, 52.5196517], [13.4024928, 52.5196296],
    [13.402462, 52.51961], [13.4026377, 52.5194346], [13.4026672, 52.5194403], [13.4026927, 52.5194407],
    [13.4027249, 52.5194326], [13.4027463, 52.5194199], [13.4029998, 52.5195554], [13.4029891, 52.5195725],
    [13.4029824, 52.5195921], [13.4029864, 52.5196133], [13.4030011, 52.5196296], [13.403028, 52.5196419],
    [13.4028563, 52.5198132], [13.4028268, 52.5198083], [13.4028, 52.5198075], [13.4027745, 52.5198092],
    [13.402741, 52.5198222], [13.4024861, 52.5196933]]

EAVE, TOP, INSET = 23.5, 30.5, 6.0


def inset(poly, d):
    """The convex polygon `poly` (counter-clockwise or clockwise) moved in by d metres on every side."""
    n = len(poly)
    area = sum(poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1] for i in range(n))
    sgn = 1 if area > 0 else -1
    lines = []
    for i in range(n):
        (x0, y0), (x1, y1) = poly[i], poly[(i + 1) % n]
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy)
        nx, ny = -dy / L * sgn, dx / L * sgn          # inward normal
        lines.append(((x0 + nx * d, y0 + ny * d), (dx, dy)))
    out = []
    for i in range(n):
        (p, r), (q, s) = lines[i - 1], lines[i]
        den = r[0] * s[1] - r[1] * s[0]
        t = ((q[0] - p[0]) * s[1] - (q[1] - p[1]) * s[0]) / den
        out.append((p[0] + r[0] * t, p[1] + r[1] * t))
    return out


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):                       # (east, north) -> lon/lat ring
        return s.ring([(n, e) for e, n in pts])

    p = [part(ring(BLOCK), 0, EAVE)]
    # The curved glass roof: steep at the eaves, rounding over to the flat top, in five steps round the atrium.
    steps = 5
    for i in range(steps):
        t0, t1 = i / steps, (i + 1) / steps
        tm = (t0 + t1) / 2
        d = INSET * (1 - math.sqrt(1 - tm * tm))
        z0, z1 = EAVE + (TOP - EAVE) * t0, EAVE + (TOP - EAVE) * t1
        p.append([[ring(inset(BLOCK, d)), ATRIUM], z0, z1, 0, '', None, 0])
    p.append(part(ATRIUM, EAVE, 24.0))   # the atrium's glass roof, a little above the eaves
    p.append(part(ring(MUSEUM), 0, 3.0))  # the museum's plinth under the terrace

    outline = [BLOCK[0], BLOCK[1], BLOCK[2]] + MUSEUM + [BLOCK[3]]
    return {
        'o': [ring(outline)],
        'p': p,
        'v': 55,
        'g': [
            '...........',
            '..#######..',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '###########',
            '###.#.#####',
        ],
    }
