"""Bibliotheca Alexandrina, El Shatby, Alexandria (Snøhetta, competition 1989, opened 2002).

The library is one great tilted cylinder: a disc about 160 m across (published, Wikipedia and Snøhetta) whose glazed
roof is one inclined plane, low at the north edge over the reflecting pool by the Corniche and rising to the curved
granite wall on the south, 32 m above grade (published; Snøhetta adds about 12 m below ground). On the west the disc is
cut by a straight glazed face along the footbridge that crosses the plaza from the Corniche to the university; the
bridge goes on through the high south part of the building and out over the street.
Sources: the Wikipedia article and Snøhetta's project page (the dimensions); OpenStreetMap, which outlines the library
as two ways (97409601 and 1245270052, both tagged with the library's Wikidata item, eleven levels, no height);
Esri satellite imagery of the site; and Wikimedia Commons photographs: "BA outside view.jpg" (the low north edge from
the Corniche), "BibAlex from the sea (2715600208).jpg" (from the Eastern Harbour, the roof rising inland),
"مجسم لمكنبة الأسكندرية.jpg" (the architect's site model, from over the sea), "Bibliotheca Alexandrina Wall.jpg" (the
south wall, its top falling toward the sea), "BA planetarium and plaza.jpg" and "BA plaza entrance.jpg" (the bridge on
its columns and the glazed west face, from the plaza).
Plan: OpenStreetMap's two ways are right against the imagery, so the outline is theirs: the arc is the circle that
their 33 arc corners fit (radius 78 m, centre 34 m east and 18 m north of the pin), the straight west face and the
small wedge south of it are their corners as mapped. The pin stands on the building, inside the west face.
Heights: the south edge at 32 m is published; the north edge at 2.5 m above the street is estimated from the Corniche
photograph (against a car); the roof is taken as a plane between them, falling toward bearing 345, square to the
Corniche (estimated from the imagery and the photographs; no tilt angle is published). The roof is drawn as eight
strips square to the slope, each a part with a one-way (skillion) roof, so the page draws one continuous plane; the
--check picture shows each strip at its top, as steps. The bridge deck along the west face, about 8 m wide at 4 to 5 m,
is estimated from the satellite and the plaza photographs. The planetarium sphere and the conference centre beside the
library are separate buildings, mapped on their own, and are not drawn here.
Frame: `along` runs east-north-east, with the Corniche (bearing 75); `out` runs south-south-east, inland and uphill
(bearing 165); the origin is the centre of the disc.
"""
import math

CX, CY = 34.0, 17.7         # the disc's centre, metres east and north of the pin
RADIUS = 78.0
LOW, HIGH = 2.5, 32.0       # the roof at the north and south edges
DOWN = 345                  # the bearing the roof falls toward

# The straight west face and the wedge south of it, as OpenStreetMap maps them (metres east, north of the pin),
# from the north end of the face round to where the wedge meets the arc on the south.
WEST = [(-43.6, 32.4), (20.9, -24.2), (27.1, -29.5), (25.3, -31.7), (20.9, -37.2), (7.6, -53.4)]


def clip(poly, nx, ny, lim):
    """The part of a polygon (list of (x, y)) where x*nx + y*ny <= lim."""
    out = []
    for i in range(len(poly)):
        a, b = poly[i], poly[(i + 1) % len(poly)]
        da, db = a[0] * nx + a[1] * ny - lim, b[0] * nx + b[1] * ny - lim
        if da <= 0:
            out.append(a)
        if (da < 0 < db) or (da > 0 > db):
            f = da / (da - db)
            out.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f))
    return out


def draw(h):
    k = math.cos(math.radians(h.pin[0])) * 111320
    lat0, lon0 = h.pin[0] + CY / 111320, h.pin[1] + CX / k
    s = h.site(75, lat0, lon0)
    # The footprint in the frame: the arc from where the wedge meets it (south) round by the east and north to the
    # north end of the west face, then the west face and the wedge back down.
    west = [s.of([h.pin[1] + e / k, h.pin[0] + n / 111320]) for e, n in WEST]
    t0 = math.degrees(math.atan2(west[-1][1], west[-1][0]))   # the wedge's end, as an angle in the frame
    t1 = math.degrees(math.atan2(west[0][1], west[0][0]))     # the face's north end
    if t1 > t0:
        t1 -= 360
    n = 60
    arc = [(RADIUS * math.cos(math.radians(t0 + (t1 - t0) * i / n)), RADIUS * math.sin(math.radians(t0 + (t1 - t0) * i / n)))
           for i in range(1, n)]
    foot = arc + west
    o = s.ring(foot)
    # The roof: eight strips across the slope, out = -78 (north, low) to +78 (south, high).
    p = []
    strips = 8
    o_lo, o_hi = -RADIUS, RADIUS
    z = lambda q: LOW + (HIGH - LOW) * (q - o_lo) / (o_hi - o_lo)
    for i in range(strips):
        b0 = o_lo + (o_hi - o_lo) * i / strips
        b1 = o_lo + (o_hi - o_lo) * (i + 1) / strips
        r = clip(clip(foot, 0, 1, b1), 0, -1, -b0)
        if len(r) < 3:
            continue
        lo = max(b0, min(q[1] for q in r))
        hi = min(b1, max(q[1] for q in r))
        top, eave = round(z(hi), 2), round(z(lo), 2)
        p.append([[s.ring(r)], 0, top, round(top - eave, 2), 'skillion', DOWN, 0])
    # The footbridge on its columns along the west face, from the plaza's north end to where it enters the building.
    (a0, u0), (a1, u1) = west[0], west[2]
    da, du = a1 - a0, u1 - u0
    ln = math.hypot(da, du)
    ea, eu = da / ln, du / ln                 # along the face
    na, nu = -eu, ea                          # square to it; pick the side away from the disc's centre
    if na * a0 + nu * u0 < 0:
        na, nu = -na, -nu
    ends = [(a0 - ea * 22, u0 - eu * 22), (a1, u1)]
    deck = [(ends[0][0], ends[0][1]), (ends[1][0], ends[1][1]),
            (ends[1][0] + na * 8, ends[1][1] + nu * 8), (ends[0][0] + na * 8, ends[0][1] + nu * 8)]
    p.append(h.part(s.ring(deck), 4.0, 5.0))
    # Its mark: the disc seen from the side, the roof rising from the pool to the high wall on the south.
    mark = ['.........##',
            '.......####',
            '.....######',
            '...########',
            '.##########',
            '###########']
    # Seen from the Corniche and the harbour, as in the photographs: the camera looks inland, south-south-east.
    return {'o': [o], 'p': p, 'v': 165, 'g': mark}
