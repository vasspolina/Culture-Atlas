"""Eye Filmmuseum, IJpromenade 1, Amsterdam-Noord (Delugan Meissl Associated Architects, 2009-2012; opened April 2012).

A white, faceted building on the north bank of the IJ, across the water from Centraal Station. From the river it reads as
one long crystal: low at the west end, where a steep white face leans back from the ground, its roof rising east in
folded planes to a flat top at about 24 m, which runs on as a cantilever some 28 m past the glazed east wall, its
underside climbing to a sharp prow beside the A'DAM Toren. Along the south front a glazed ground floor, its roof a
terrace at about 4 m; above it, west of the middle, the long dark glazed opening of the foyer under the white lid.
Sources: OpenStreetMap (relation 20772608 of three ways sharing the building's BAG number 0363100012237838: the ground
floor 1206726812, the upper floor 127505497 with the east cantilever, and a low level-0 wedge 1207014127 reaching
south-east to the water; the museum itself is node 12662916563 with the Wikidata item Q1538389); the 3D BAG model of
that BAG building (LoD 2.2, from airborne laser heights: ground 1.1 m NAP, roof 3.3 to 25.7 m NAP); and Wikimedia
Commons photographs "EYE Film Institute Netherlands.jpg" (the south front at night, from the water), "EYE Film
Institute Netherlands and A'DAM Tower.jpg" (the prow from the south-east), "EYE museum building Amsterdam 2019.jpg"
(the south front by day) and "Eye Amsterdam 2014.JPG" (from the south-west, with the tower). Abt, the structural
engineers, give trusses of over 70 m and 10 m deep; no overall height is published.
Heights: the roof is drawn from the 3D BAG roof faces (planes fitted to their corners, less the 1.1 m ground), each cut
into strips square to its slope with a one-way roof, so the page draws the folded planes; the flat top 23.0 to 23.4 m,
the terrace roof 2.9 m, the west face from 1.6 m at its foot. Estimated from the photographs (scaled to the 24 m top):
the cantilever's underside, from 11 m at the glazed east wall to about 17 m at the prow; the lid over the foyer opening
from 8.5 m; the low terrace wedge under the prow, 1.2 m. The BAG model is drawn from above, so it cannot see under
overhangs: the north-west and north-east edges of the upper floor, which overhang the ground floor plan, are drawn down
to the ground.
Plan: the 3D BAG and OpenStreetMap outlines agree; the outline is the BAG one with the terrace wedge. The pin stands
on the building, near the middle of the ground floor.
Frame: `along` runs east, a little south, with the river front (bearing 95); `out` runs south-south-west, toward the
water (bearing 185). Data below are in metres east and north of the pin, converted into the frame.
"""
import math

GROUND = 1.1        # m NAP, the ground in the 3D BAG model

# The 3D BAG roof faces: corners (east, north, height m NAP).
FACES = {
    'west': [(-43.8, 45.5, 13.0), (-46.1, 46.2, 8.0), (-40.5, 14.0, 2.7), (-38.5, 6.2, 2.7), (-37.7, 2.9, 2.7),
             (-36.1, -3.6, 2.7), (-35.4, -4.2, 4.0), (-33.8, -5.7, 7.0), (-32.8, -3.9, 10.2), (-31.8, -4.8, 12.2),
             (-38.0, 24.9, 14.8), (-38.4, 26.9, 15.0)],
    'north': [(3.5, 2.6, 19.0), (4.9, 2.5, 19.0), (5.2, 4.3, 18.9), (8.2, 20.9, 17.4), (6.6, 21.3, 17.3),
              (-14.1, 47.3, 14.0), (-43.8, 45.5, 13.0), (-38.4, 26.9, 15.0), (-38.0, 24.9, 15.2)],
    'middle': [(-30.5, -10.9, 11.6), (-25.9, -13.0, 12.1), (-23.8, -12.1, 12.6), (3.5, 0.4, 18.5), (3.5, 2.6, 18.8),
               (-38.0, 24.9, 14.8), (-31.8, -4.8, 12.2), (-30.9, -9.3, 11.8)],
    'south': [(4.9, 2.5, 19.1), (3.5, 2.6, 18.9), (3.5, 0.4, 18.8), (-23.8, -12.1, 12.8), (19.8, -19.7, 21.5),
              (20.6, -20.7, 21.6), (24.3, -21.0, 22.3), (6.3, -0.2, 19.3)],
    'lid': [(-5.1, -18.5, 14.4), (20.6, -20.7, 21.1), (19.8, -19.7, 21.5), (-23.8, -12.1, 12.8), (-25.9, -13.0, 11.5),
            (-14.8, -18.6, 11.2), (-12.2, -17.9, 12.5), (-7.0, -20.3, 12.6)],
    'steps': [(-15.2, -17.6, 7.1), (-14.8, -18.6, 6.3), (-13.9, -20.6, 4.8), (-7.8, -21.1, 4.8), (-7.0, -20.3, 5.5),
              (-12.2, -17.9, 7.1)],
    'east-rise': [(4.9, 2.5, 19.2), (6.3, -0.2, 19.3), (24.3, -21.0, 22.0), (29.5, -21.4, 23.4), (33.5, -22.2, 24.4),
                  (32.0, -17.8, 24.5), (29.4, -15.5, 24.0), (15.5, -2.8, 21.6), (24.4, -3.9, 23.8), (5.2, 4.3, 19.5)],
    'north-east': [(24.8, -4.5, 24.2), (25.4, -2.8, 24.1), (33.1, 9.8, 24.1), (8.2, 20.9, 17.7), (5.2, 4.3, 19.2),
                   (23.3, -1.3, 23.5), (24.4, -3.9, 24.1)],
    'ridge': [(29.4, -15.5, 24.5), (24.7, -4.6, 24.5), (16.0, -1.9, 22.3), (15.5, -2.3, 22.0)],
}
# The flat top (24.4 m NAP), which runs on east as the cantilever.
TOP = [(24.7, -4.6), (29.4, -15.5), (32.0, -17.8), (33.6, -22.2), (35.8, -22.0), (64.3, -24.4), (64.4, -7.5),
       (34.4, 9.2), (33.1, 9.8), (25.4, -2.8)]
TOP_Z = 24.4
# The ground floor (OpenStreetMap way 1206726812), its roof the terrace at 4.0 m NAP.
FLOOR = [(29.4, -24.9), (-2.6, -21.9), (-17.4, -20.4), (-18.8, -18.9), (-34.1, -0.8), (-35.2, 3.5), (-36.2, 18.3),
         (-37.2, 33.6), (-19.3, 34.6), (-10.0, 22.2), (-8.1, 22.0), (-8.2, 24.2), (-0.8, 24.7), (8.0, 13.2), (25.8, 3.5),
         (32.5, -0.2), (30.2, -14.8), (28.1, -15.0), (27.9, -16.6), (35.2, -18.8), (37.4, -23.5), (35.0, -25.2)]
# The low wedge under the prow, toward the water (OpenStreetMap way 1207014127).
WEDGE = [(35.2, -18.8), (42.8, -21.1), (58.6, -53.9), (57.0, -55.1), (50.3, -46.1), (49.4, -52.1), (31.7, -28.0),
         (29.4, -24.9), (35.0, -25.2), (37.4, -23.5)]
# The 3D BAG outline.
OUTLINE = [(64.4, -7.5), (34.4, 9.2), (6.3, 21.8), (-15.3, 49.0), (-46.2, 46.5), (-40.5, 14.0), (-32.3, -18.9),
           (-17.1, -20.3), (30.6, -24.8), (31.7, -28.0), (49.4, -52.1), (50.3, -46.1), (57.0, -55.1), (58.6, -53.9),
           (45.6, -26.3), (58.7, -27.6), (64.3, -26.4)]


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


def plane(pts):
    """z = a*x + b*y + c, least squares through the corners."""
    n = len(pts)
    sx = sum(p[0] for p in pts); sy = sum(p[1] for p in pts); sz = sum(p[2] for p in pts)
    sxx = sum(p[0] * p[0] for p in pts); syy = sum(p[1] * p[1] for p in pts); sxy = sum(p[0] * p[1] for p in pts)
    sxz = sum(p[0] * p[2] for p in pts); syz = sum(p[1] * p[2] for p in pts)
    m = [[sxx, sxy, sx], [sxy, syy, sy], [sx, sy, n]]
    r = [sxz, syz, sz]
    def det(q):
        return (q[0][0] * (q[1][1] * q[2][2] - q[1][2] * q[2][1]) - q[0][1] * (q[1][0] * q[2][2] - q[1][2] * q[2][0])
                + q[0][2] * (q[1][0] * q[2][1] - q[1][1] * q[2][0]))
    d = det(m)
    sol = []
    for j in range(3):
        q = [row[:] for row in m]
        for i in range(3):
            q[i][j] = r[i]
        sol.append(det(q) / d)
    return sol


def draw(h):
    s = h.site(95)
    k = math.cos(math.radians(h.pin[0])) * 111320
    def ring(pts):
        return s.ring([s.of([h.pin[1] + e / k, h.pin[0] + n / 111320]) for e, n in pts])
    p = []
    def strips(name, base=0.0, poly=None, most=6):
        """A roof face as strips square to its slope, each with a one-way roof falling down the slope."""
        pts = FACES[name]
        a, b, c = plane(pts)
        g = math.hypot(a, b)
        xy = poly or [(x, y) for x, y, _ in pts]
        ux, uy = a / g, b / g                               # uphill
        down = round(math.degrees(math.atan2(-ux, -uy)) % 360)
        ts = [x * ux + y * uy for x, y in xy]
        t0, t1 = min(ts), max(ts)
        rise = g * (t1 - t0)
        n = max(1, min(most, round(rise / 1.6)))
        for i in range(n):
            lo, hi = t0 + (t1 - t0) * i / n, t0 + (t1 - t0) * (i + 1) / n
            r = clip(clip(xy, ux, uy, hi), -ux, -uy, -lo)
            if len(r) < 3:
                continue
            z = [a * x + b * y + c - GROUND for x, y in r]
            top, eave = round(max(z), 2), round(min(z), 2)
            if top - eave < 0.3:
                p.append(h.part(ring(r), base, top))
            else:
                p.append([[ring(r)], base, top, round(min(top - eave, top - base), 2), 'skillion', down, 0])
    # The glazed ground floor, its roof the terrace along the river front; the low wedge under the prow.
    p.append(h.part(ring(FLOOR), 0, 4.0 - GROUND))
    p.append(h.part(ring(WEDGE), 0, 1.2))
    # The steep west face, leaning back from its foot.
    strips('west')
    # The folded roof, rising east: the long north face, the middle and south faces, and the planes up to the top.
    strips('north', most=4)
    strips('middle', most=4)
    strips('south', most=5)
    strips('east-rise', most=3)
    strips('north-east', most=4)
    strips('ridge', most=1)
    strips('steps', most=1)
    # The white lid over the foyer's long glazed opening (west of the middle, from 8.5 m), then solid to the ground.
    lid = [(x, y) for x, y, _ in FACES['lid']]
    strips('lid', base=8.5, poly=clip(lid, 1, 0, 3.0), most=4)
    strips('lid', base=0.0, poly=clip(lid, -1, 0, -3.0), most=4)
    # The flat top: over the building to the glazed east wall, then the cantilever in four pieces, its underside
    # climbing from 11 m to about 17 m at the prow.
    z = TOP_Z - GROUND
    p.append(h.part(ring(clip(TOP, 1, 0, 36.0)), 0, z))
    cuts = [36.0, 44.0, 52.0, 60.0, 64.5]
    for x0, x1 in zip(cuts, cuts[1:]):
        r = clip(clip(TOP, 1, 0, x1), -1, 0, -x0)
        under = 11.0 + 6.5 * ((x0 + x1) / 2 - 36.0) / 28.5
        p.append(h.part(ring(r), round(under, 1), z))
    # Its mark: the river front, low at the west, the roof rising to the prow, the foyer's dark opening.
    mark = ['......#####',
            '...########',
            '.##########',
            '#######....',
            '#.....##...',
            '#.....##...',
            '#########..']
    # Seen from the IJ, as in the photographs: the camera looks north across the water.
    return {'o': [ring(OUTLINE)], 'p': p, 'v': 10, 'g': mark}
