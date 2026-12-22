"""The Polygon Gallery, 101 Carrie Cates Court, North Vancouver (Patkau Architects, 2017).

A gallery box lifted over a glazed ground floor at the Lonsdale Quay waterfront, its roof six north-facing saw teeth.
Sources: OpenStreetMap's outline (way 641420422, named and tagged with the gallery's Wikidata item), which matches the
dashed upper-floor outline of Patkau's ground-floor plan (an irregular quadrilateral about 39 by 32 to 37 m); Patkau's
building section and floor plans as published on ArchDaily; photographs from the water and from the pier (ArchDaily).
Heights are scaled from the section by its figures (a person taken as 1.75 m), so they are estimates: the soffit of
the upper floor at 3.6 m, the gallery floor at 5.1 m, the eaves of the saw teeth at 9.9 m, the flat south strip at
10.4 m, the tops of the teeth at 13.9 m. The section shows six teeth, each 4.8 m wide, with their glazed upright faces
to the north and their slopes falling south, and a flat strip about 9 m deep along the south (water) side. Published:
the floor area (about 2,100 m2) and the two floors. The ground-floor enclosure is taken from the plan; the rest of the
ground under the box is open and covered.

`along` runs with the southwest (water) facade, from its west corner to its south corner (bearing 124); `out` runs
square to it towards the water, so the building lies at out < 0, its north edge slanting from out = -31.6 at
along = 0 to about -36.9 at along = 38.2.
"""


def draw(h):
    W = [(-123.0809189, 49.310516), (-123.0811613, 49.3102801), (-123.0807174, 49.310086),
         (-123.0804403, 49.3103626), (-123.0807801, 49.3104715)]
    s = h.site(124.0, W[1][1], W[1][0])
    part = h.part
    L = [s.of(list(c)) for c in W]          # (along, out) of each corner; L[1] is the origin
    ring = [list(c) for c in W] + [list(W[0])]

    def clip(poly, keep):
        """Cut a polygon in (along, out) with a half-plane keep(pt) >= 0 (linear)."""
        res = []
        for i in range(len(poly)):
            a, b = poly[i], poly[(i + 1) % len(poly)]
            fa, fb = keep(a), keep(b)
            if fa >= 0:
                res.append(a)
            if (fa >= 0) != (fb >= 0):
                t = fa / (fa - fb)
                res.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
        return res

    def side(p0, p1):
        # >= 0 on the building's side of the edge p0 -> p1 (the ring runs clockwise in along/out)
        def f(q):
            return -((p1[0] - p0[0]) * (q[1] - p0[1]) - (p1[1] - p0[1]) * (q[0] - p0[0]))
        return f

    inside = [L[i] for i in (1, 2, 3, 4, 0)]
    sign = 1 if sum(inside[i][0] * inside[(i + 1) % 5][1] - inside[(i + 1) % 5][0] * inside[i][1] for i in range(5)) > 0 else -1

    def strip(d0, d1):
        """The part of the box between d0 and d1 metres in from the water facade."""
        poly = [(-5, -d0), (50, -d0), (50, -d1), (-5, -d1)]
        for i in range(5):
            p0, p1 = inside[i], inside[(i + 1) % 5]
            g = side(p0, p1)
            poly = clip(poly, (lambda q, g=g: sign * -g(q)))
            if len(poly) < 3:
                return None
        return poly

    p = []
    # Ground floor: the glazed lobby, café and shop (the plan's enclosure); the rest of the ground is open under the box.
    p.append(part(s.ring([(0.4, -0.6), (33.0, -9.6), (29.6, -32.6), (0.4, -31.2)]), 0, 3.6))
    # The lifted box: structure and gallery floor, walls up to the eaves of the teeth.
    p.append(part(ring, 3.6, 9.9))
    # The flat strip along the water side, a little higher than the eaves.
    st = strip(0, 9.0)
    p.append(part(s.ring(st), 9.9, 10.4))
    # Six saw teeth: upright glazed face to the north, slope falling south over 4.8 m, from 9.9 to 13.9 m.
    for k in range(6):
        hi = 9.0 + 4.8 * (k + 1)    # the upright face, metres in from the water facade
        n = 4
        for j in range(n):
            d0 = hi - 4.8 * (j + 1) / n
            z = 9.9 + 4.0 * (n - j) / n
            sp = strip(d0, hi)
            if sp:
                p.append(part(s.ring(sp), 9.9 + 4.0 * (n - j - 1) / n, round(z, 2)))
    return {
        'o': [ring],
        'p': p,
        'v': 0,
        'g': [
            "...........",
            "#..#..#..#.",
            "##.##.##.##",
            "###########",
            "###########",
            "###########",
            "###########",
            ".#...#...#.",
            ".#...#...#.",
            "...........",
            "...........",
        ],
    }
