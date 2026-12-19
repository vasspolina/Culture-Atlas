"""Museum of the Second World War, plac Wladyslawa Bartoszewskiego 1, Gdansk (Studio Architektoniczne Kwadrat, Gdynia;
competition won 2010, built 2012 to 2016, opened 23 March 2017).

Most of the museum lies underground, below a paved public square. Above ground stand three things: the leaning tower
(library, reading rooms, restaurant, viewing level), the long low wing along ul. Walowa to its east, and a small red
wedge out on the square to the west (the entrance to the underground car park). The tower is a red-clad block that
leans bodily to the south-west: its north-east wall slopes at 56 degrees to the ground and its glass south-west wall
leans with it, overhanging the square by some 20 m at the top; its south-east and north-west end walls stand upright,
and a glass roof rises from the south-east end to an apex where the north-east wall meets the north-west one. The square
itself and the sunken courtyard between the tower and the wing are ground and are not drawn.

Sources: OpenStreetMap relation 6808053 "Muzeum II Wojny Swiatowej" (outer ways 460826213, the wing, and 705097155,
the tower; inner way 556089550, a light well in the wing) and way 765245591, the wedge; no heights mapped. They match
the Esri World Imagery aerial, where the tower's sloping red wall fills way 705097155 and the glass shows beyond it to
the south-west. Photographs seen (Wikimedia Commons): "Museum of the Second World War in Gdansk 2025b" (from the west
across the Radunia canal), "Muzeum II Wojny Swiatowej w Gdansku" (the glass wall from the square), "Gdansk widok z
diabelskiego mlyna 20" and "24" (from the Ferris wheel to the south-east), "2025-04 Gdansk budynek Muzeum II Wojny
Swiatowej (1), (3), (5)" (along the sunken courtyard, from the canal, and the north-west face), "Museum of the Second
World War, Gdansk". Published: the tower is 40.51 m high and one wall leans at 56 degrees (Polish Wikipedia); floor area
about 23,000 m2. Estimated: the height of the tower's south-east end below the glass roof (30 m, from the photographs
along the courtyard), the glass wall leaning at the same 56 degrees (the south-east wall is a parallelogram in the
photographs along the courtyard, and the glass shows about 20 m beyond the foot in the aerial), the wing's 6 m and the
wedge's heights (against people and windows in the photographs). The light well in the wing is not cut out. The tower
is drawn as 2 m slices, each the section at its middle height.

Frame: h.site(0) at the pin, so `along` runs north and `out` runs east, in metres. The tower is laid out in its own
(t, s): t runs north-north-west along its north-east foot from the east corner, s runs south-west, square to it.
"""
import math

# The tower's foot from OpenStreetMap way 705097155, in metres (east, north) of the pin.
E_CORNER = (-29.5, 16.5)
N_CORNER = (-42.7, 63.6)
WIDTH = 26.0                       # s of the south-west wall at the ground (way 705097155: 26.0 to 26.2)
W_T = 25.5                         # t of the west corner
TOP, LOW_END = 40.51, 30.0         # the glass roof: from 30 m at the south-east end up to 40.51 m at the apex
LEAN = 1 / math.tan(math.radians(56))    # both long walls lean south-west: s gained per metre of height
STEP = 2.0

# The wing along ul. Walowa: OpenStreetMap way 460826213, (east, north).
WING = [(-27.9, 28.5), (-20.3, 30.7), (6.6, -63.0), (8.7, -70.3), (29.4, -64.5), (25.4, -32.4), (-22.6, 79.2),
        (-27.7, 83.2), (-32.8, 75.4), (-30.8, 67.9), (-21.1, 33.9), (-28.8, 31.6)]
WING_TOP = 6.0
# The car-park wedge: way 765245591, high at its west-north-west end.
WEDGE = [(-110.6, 18.0), (-106.8, 23.8), (-90.6, 13.3), (-94.4, 7.5)]
WEDGE_STEPS = [6.0, 4.5, 3.0]


def clip(poly, a, b, c):
    """Keep the part of a polygon where a*x + b*y <= c."""
    out = []
    for i in range(len(poly)):
        p, q = poly[i], poly[(i + 1) % len(poly)]
        fp, fq = a * p[0] + b * p[1] - c, a * q[0] + b * q[1] - c
        if fp <= 0:
            out.append(p)
        if (fp < 0 < fq) or (fq < 0 < fp):
            k = fp / (fp - fq)
            out.append((p[0] + k * (q[0] - p[0]), p[1] + k * (q[1] - p[1])))
    return out


def draw(h):
    s = h.site(0)
    part = h.part
    def ring(pts):                 # (east, north) -> ring
        return s.ring([(n, e) for e, n in pts])
    L = math.hypot(N_CORNER[0] - E_CORNER[0], N_CORNER[1] - E_CORNER[1])
    d = ((N_CORNER[0] - E_CORNER[0]) / L, (N_CORNER[1] - E_CORNER[1]) / L)   # t
    n = (d[1], -d[0])                                                         # s, to the south-west
    def en(t, w):
        return (E_CORNER[0] + t * d[0] + w * n[0], E_CORNER[1] + t * d[1] + w * n[1])
    nw = (L - W_T) / WIDTH         # the north-west wall: t + nw * s <= L
    t_apex = L - nw * LEAN * TOP   # the apex: the top of the north-east wall against the north-west wall
    p = []
    z = 0.0
    while z < TOP - 1e-6:
        z1 = min(z + STEP, TOP)
        m = (z + z1) / 2
        poly = [(-1, -1), (L + 1, -1), (L + 1, WIDTH + 40), (-1, WIDTH + 40)]
        poly = clip(poly, 0, -1, -m * LEAN)                   # s >= the sloping north-east wall
        poly = clip(poly, 0, 1, WIDTH + LEAN * m)             # s <= the overhanging glass wall
        poly = clip(poly, -1, 0, -max(0.0, (m - LOW_END) / (TOP - LOW_END) * t_apex))   # t >= south-east wall / glass roof
        poly = clip(poly, 1, nw, L)                           # the north-west wall, upright
        if len(poly) >= 3:
            p.append(part(ring([en(t, w) for t, w in poly]), z, z1))
        z = z1
    p.append(part(ring(WING), 0, WING_TOP))
    # The wedge, stepped down from its high west-north-west end.
    a, b, c, e = WEDGE
    k = len(WEDGE_STEPS)
    for i, top in enumerate(WEDGE_STEPS):
        f0, f1 = i / k, (i + 1) / k
        lerp = lambda u, v, f: (u[0] + (v[0] - u[0]) * f, u[1] + (v[1] - u[1]) * f)
        p.append(part(ring([lerp(a, e, f0), lerp(b, c, f0), lerp(b, c, f1), lerp(a, e, f1)]), 0, top))
    foot = [en(0, 0), en(L, 0), en(W_T, WIDTH), en(0, WIDTH)]
    o = [ring(foot), ring(WING), ring(WEDGE)]
    # Its mark: the tower seen from the south-east, as along the sunken courtyard: a red parallelogram leaning to the
    # left under its glass roof.
    mark = ['......#....',
            '....####...',
            '.########..',
            '#########..',
            '.#########.',
            '.#########.',
            '..########.',
            '..#########',
            '...########',
            '...########',
            '###########']
    # Seen from the square to the west-south-west, looking at the glass wall.
    return {'o': o, 'p': p, 'v': 60, 'g': mark}
