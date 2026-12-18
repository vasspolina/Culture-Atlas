"""Heydar Aliyev Center, 1 Heydar Aliyev Avenue, Baku (Zaha Hadid Architects, Zaha Hadid and Patrik Schumacher;
built 2007 to 2012).

OpenStreetMap outlines the building well (relation 19380164, "Heydar Aliyev Center", with a small inner ring where
the skin dips to the ground) but stands it at one height of 15 m. The roof is one continuous white skin in three
folds, drawn here as stacked slices: the peak over the library at the north corner, published as 74 m high (the
Wikipedia infobox, Skyscraper Center), with a long glazed wall falling south-east from it; the rounded block of the
exhibition halls and museum to the south-east, about 30 m (estimated from a person beside it in the view from the
east); and to the west the auditorium wing, about 20 m, rising to the glazed arch, about 42 m, that faces the plaza
over the main entrance (estimated from the views from the west and south). The other heights are estimates read from
the four views on the Russian Wikipedia article (from the west, south, east and north), two views from the park to
the south-west (Wikimedia Commons) and the shadows on Esri satellite imagery. The footprint is OpenStreetMap's.
The record's pin (and the Wikipedia coordinate) lies on the plaza about 130 m south of the building's middle.
Positions are in metres from the pin: `along` runs east, `out` runs south; below they are written as (east, north).
"""
import math


def clip(poly, window):
    """The part of poly (any polygon) inside window (a convex polygon, counter-clockwise), Sutherland-Hodgman."""
    out = poly
    for i in range(len(window)):
        a, b = window[i], window[(i + 1) % len(window)]
        inside = lambda p: (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) >= 0
        def cut(p, q):
            dx, dy = q[0] - p[0], q[1] - p[1]
            den = (b[0] - a[0]) * dy - (b[1] - a[1]) * dx
            t = ((b[1] - a[1]) * (p[0] - a[0]) - (b[0] - a[0]) * (p[1] - a[1])) / den
            return (p[0] + t * dx, p[1] + t * dy)
        src, out = out, []
        for j in range(len(src)):
            p, q = src[j - 1], src[j]
            if inside(q):
                if not inside(p):
                    out.append(cut(p, q))
                out.append(q)
            elif inside(p):
                out.append(cut(p, q))
        if not out:
            return []
    return out


def circle(c, r, n=28):
    return [(c[0] + r * math.cos(2 * math.pi * i / n), c[1] + r * math.sin(2 * math.pi * i / n)) for i in range(n)]


def draw(h):
    s = h.site(90, 40.395, 49.867)
    part = h.part

    def ring(pts):
        return s.ring([(e, -n) for e, n in pts])

    # OpenStreetMap's outline, in metres east and north of the pin (counter-clockwise), and the dip in the skin.
    foot = [(-61.2, 80.0), (-37.3, 64.9), (-32.4, 62.1), (-28.9, 58.9), (-26.4, 55.6), (-23.7, 51.8), (-21.0, 47.0),
            (-18.2, 42.4), (-15.3, 39.4), (-12.1, 37.6), (-8.7, 36.6), (-5.0, 36.6), (-1.4, 37.8), (2.2, 40.0),
            (5.9, 44.0), (9.2, 48.6), (13.6, 57.6), (30.9, 101.4), (49.6, 84.0), (52.7, 80.2), (54.7, 75.7),
            (55.7, 70.4), (53.3, 64.1), (48.1, 58.3), (41.2, 52.4), (34.2, 46.9), (31.9, 44.4), (30.6, 41.9),
            (30.3, 38.5), (92.0, 63.0), (134.5, 80.6), (142.5, 85.4), (147.4, 89.2), (150.0, 94.2), (150.9, 101.8),
            (150.0, 108.8), (138.0, 135.5), (134.8, 140.8), (131.7, 145.5), (129.5, 148.3), (105.0, 171.0),
            (57.2, 214.6), (54.3, 216.9), (49.0, 211.0), (38.0, 199.0), (26.0, 186.0), (15.0, 174.0), (9.0, 167.0),
            (-62.0, 88.0), (-62.9, 86.8), (-63.0, 82.0)]
    dip = [(3.0, 120.0), (6.6, 122.6), (8.0, 122.0), (15.4, 114.8), (-2.0, 95.0), (-4.2, 94.3), (-6.0, 96.5)]

    # The three folds, as convex windows cut from the outline; they meet at the head of the plaza's notch (31, 101).
    west = clip(foot, [(31, 101), (-81, 157), (-90, 20), (20, 20)])            # the auditorium wing
    lib = clip(foot, [(31, 101), (229, 199), (100, 330), (-81, 157)])          # under the peak
    east = clip(foot, [(31, 101), (25, 25), (170, 80), (170, 170)])            # the exhibition halls and museum
    p = []

    def slab(poly, base, top):
        if len(poly) >= 3:
            p.append(part(ring(poly), base, top))

    # The auditorium wing: about 20 m, rising in steps to the glazed arch over the entrance, about 42 m.
    slab(west, 0, 20)
    arch = (10, 60)
    for r, base, top in ((48, 20, 27), (35, 27, 33), (24, 33, 38), (13, 38, 42)):
        slab(clip(west, circle(arch, r)), base, top)

    # The peak: low (16 m) where it meets the auditorium wing, rising to the north corner, 74 m. Each slice is a circle
    # set down the north-east edge, so the glazed wall on that edge falls slowly and the north-west side falls steeply.
    slab(lib, 0, 16)
    apex = (54.0, 211.5)
    u = (0.609, -0.793)                     # down the north-east edge, from the corner
    for t, r, base, top in ((80, 84, 16, 24), (58, 62, 24, 32), (42, 46, 32, 40), (29, 33, 40, 48), (19, 23, 48, 56),
                            (11, 15, 56, 63), (5, 9, 63, 69), (2, 4.5, 69, 74.1)):
        slab(clip(lib, circle((apex[0] + t * u[0], apex[1] + t * u[1]), r)), base, top)

    # The exhibition block: a rounded loaf, its walls nearly upright to 18 m and its top at about 30 m.
    slab(east, 0, 18)
    cx = sum(e for e, n in east) / len(east)
    cy = sum(n for e, n in east) / len(east)
    for f, base, top in ((0.9, 18, 24), (0.74, 24, 28), (0.5, 28, 30.5)):
        slab([(cx + (e - cx) * f, cy + (n - cy) * f) for e, n in east], base, top)

    # Its mark: the peak and the long glazed wall falling from it, as seen from the north.
    mark = ['......#....',
            '......##...',
            '.....###...',
            '.....###...',
            '....####...',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########']
    # Seen from the plaza to the south: the arch over the entrance in front, the exhibition block to the right and the
    # peak behind.
    return {'o': [ring(foot), ring(dip)], 'p': p, 'v': 10, 'g': mark}
