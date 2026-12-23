"""Firstsite, Lewis Gardens, Colchester (Rafael Viñoly Architects, 2008-2011).

A single-storey crescent clad in gold copper-aluminium, wrapped round the D-shaped garden of East Hill House to its
north. Its convex south wall leans out as it rises; its roof falls from the cantilevered glazed portico at the west end
to the low east end. Sources: the OpenStreetMap outline (way 1493514787, "Firstsite Gallery Colchester", taken from
aerial imagery, so it is the roof's edge); New Steel Construction, "Gallery showcases bespoke portals" (published: the
south elevation 162 m long, the north 90 m; 5 m high at the east end rising to a 12 m cantilevered entrance at the
west; south columns at 9 m centres leaning 11 to 27 degrees); Dezeen and Viñoly's project page (roof sloping up to the
portico, a clerestory step in the middle, not drawn); photographs on Wikimedia Commons ("Firstsite art gallery in
Colchester.jpg", "Firstsite, Colchester.jpg"), which show the glazed portico at the west tip and the leaning gold wall.
Estimated: the straight fall of the roof from west to east, and how far the south wall's foot is set in under the roof
edge (lean taken from 27 degrees at the west to 11 at the east). The crescent is drawn as slices of the mapped
outline cut about the centre of its south arc (a circle of about 75 m radius, 28 m east and 42 m north of the pin),
each slice in three bands, the lower ones cut back on the south side so the wall leans out. `along` runs east from
the pin, `out` runs south.
"""
import math

# The OpenStreetMap outline, in metres east and north of the pin, from the east tip round the south arc to the west.
OUTLINE = [(72.0, -18.6), (75.2, -15.9), (80.5, -11.0), (83.9, -7.3), (89.8, -0.9), (92.1, 2.5), (86.1, 6.5),
           (89.4, 11.6), (92.2, 17.0), (96.2, 29.8), (81.8, 33.4), (79.9, 26.1), (72.0, 28.8), (70.4, 25.2),
           (67.8, 19.1), (65.2, 16.0), (61.7, 11.7), (58.9, 9.4), (52.0, 4.4), (45.5, 1.7), (39.9, 0.4),
           (36.7, -0.3), (32.4, 0.4), (28.5, 1.1), (25.4, 1.6), (24.0, 2.1), (18.2, 3.9), (13.0, 6.1), (8.3, 8.9),
           (4.1, 12.3), (2.0, 15.6), (-2.9, 10.5), (-9.6, 20.0), (-12.2, 26.0), (-27.5, 26.7), (-46.1, 28.2),
           (-45.1, 22.8), (-40.8, 11.2), (-35.6, 1.5), (-29.7, -6.2), (-25.0, -11.4), (-20.0, -16.0),
           (-14.8, -20.3), (-10.8, -23.0), (-4.3, -26.1), (3.5, -29.1), (7.5, -30.6), (16.7, -32.2), (21.8, -32.6),
           (28.0, -33.1), (34.7, -32.8), (39.9, -32.5), (48.8, -30.3), (57.1, -27.4), (61.3, -25.5), (62.4, -25.0),
           (67.6, -22.9)]
CX, CY, R = 27.6, 42.0, 75.0      # the south arc's centre and radius


def clip(poly, edges):
    """Sutherland-Hodgman: the polygon cut by a convex region given as half-planes (point, inward normal)."""
    for (px, py), (nx, ny) in edges:
        out = []
        for i in range(len(poly)):
            a, b = poly[i - 1], poly[i]
            da, db = (a[0] - px) * nx + (a[1] - py) * ny, (b[0] - px) * nx + (b[1] - py) * ny
            if db >= 0:
                if da < 0:
                    t = da / (da - db)
                    out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
                out.append(b)
            elif da >= 0:
                t = da / (da - db)
                out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
        poly = out
        if not poly:
            break
    return poly


def sector(t0, t1, radius):
    """Half-planes of the sector about the arc's centre between angles t0 < t1 (radians), cut at a radius."""
    edges = []
    # the two radial sides, inward
    edges.append(((CX, CY), (-math.sin(t0), math.cos(t0))))
    edges.append(((CX, CY), (math.sin(t1), -math.cos(t1))))
    n = 4
    for i in range(n):
        t = t0 + (t1 - t0) * (i + 0.5) / n
        px, py = CX + radius * math.cos(t), CY + radius * math.sin(t)
        edges.append(((px, py), (-math.cos(t), -math.sin(t))))
    return edges


def draw(h):
    s = h.site(90)
    k = s.k

    def ring(pts):
        r = [[round(s.lon + e / k, 6), round(s.lat + n / 111320, 6)] for e, n in pts]
        return r + [r[0]]

    p = []
    t_west, t_east = math.radians(-172), math.radians(-6)
    n = 16
    for i in range(n):
        t0 = t_west + (t_east - t_west) * i / n
        t1 = t_west + (t_east - t_west) * (i + 1) / n
        f = (i + 0.5) / n                      # 0 at the west portico, 1 at the east end
        top = round(12.0 - 7.0 * f, 2)
        lean = math.tan(math.radians(27 - 16 * f))
        for b in range(3):
            lo, hi = top * b / 3, top * (b + 1) / 3
            cut = lean * (top - hi + (hi - lo) * 0.5) if b < 2 else 0.0
            # the open ends of the sector are pushed far out at the tips so nothing of the outline is lost
            if i == 0:
                t0e = t0 - 0.5
            else:
                t0e = t0
            t1e = t1 + 0.5 if i == n - 1 else t1
            poly = clip(OUTLINE, sector(t0e, t1e, R - cut if cut else 400))
            if len(poly) >= 3:
                p.append(h.part(ring(poly), round(lo, 2), round(hi, 2)))
    o = [ring(OUTLINE)]
    # Its mark: the tall glazed portico at the left, the gold wall falling away to the right.
    mark = ['#######....',
            '#.....###..',
            '#.....#..##',
            '.#....#...#',
            '.#....#...#',
            '..#....#.#.',
            '..#.....##.',
            '..########.']
    # Seen from the west, as in the photographs: the portico and the leaning south wall to its right.
    return {'o': o, 'p': p, 'v': 110, 'g': mark}
