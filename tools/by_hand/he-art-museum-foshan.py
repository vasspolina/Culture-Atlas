"""He Art Museum (HEM), 6 Meihe Road, Beijiao, Shunde, Foshan (Tadao Ando Architect & Associates, designed from 2014,
opened March 2020).

A drum of four shallow concrete-and-glass cylinders stacked one on another, each wider than the one below, so the upper
floors cantilever out and their deep eaves shade the floors beneath; a flat circular roof slab caps it. The gallery
floors are set off-centre from one another by a few metres rather than stacked concentrically. A lower rectilinear
wing, with 29 ft (about 9 m) galleries, is attached on the north-east; reflecting pools and freestanding concrete walls
surround the drum at ground level. Inside, a cast double-helix stair rises through a skylit atrium.

Sources: Architectural Record (diameters, offsets, wing), Icon (four stacked circles, flat crowning plane),
Architizer (floor height 5.4 m), and four HEM press photographs of the exterior and interior (published by Icon):
two from the south-west and west over the garden walls show four glazed bands behind vertical louvres, each band
wider than the one below, with a thin projecting slab under each and a deep roof disc. OpenStreetMap maps the drum as
a circle of about 49.6 m across (way 854362073) and the wing as a wedge to its north-east (way 984716481); both are
used for position.

Published: floor diameters 42, 45, 48 and 51 m from the ground up; four gallery floors; floor height 5.4 m; the wing's
29 ft ceilings. Estimated: the roof slab 54 m across and 1.4 m thick (overall about 23 m); the wing's roof at 11 m;
the side the floors step out to. The offsets are drawn so that all four circles touch on the north-east, where the
wing abuts, and step out towards the garden on the south-west: an assumption, since no plan was seen. The fifth,
mechanical level the Architectural Record mentions is not visible in any photograph and is left out.

`along` runs north-east (bearing 45), from the drum's centre towards the wing; `out` runs south-east. The origin is the
centre of the mapped circle, which is taken as the centre of the top (51 m) floor. The pin stands inside the drum.
"""

FLOOR = 5.4
DIAMS = [42, 45, 48, 51]


def draw(h):
    circle = [(113.21482, 22.9357481), (113.2148584, 22.9356672), (113.2148604, 22.9355789), (113.2148254, 22.9354966),
              (113.214759, 22.935433), (113.2147355, 22.9354235), (113.2146712, 22.9353976), (113.2145753, 22.9353958),
              (113.2145041, 22.9354215), (113.214486, 22.935428), (113.2144169, 22.9354892), (113.2143784, 22.9355701),
              (113.2143765, 22.9356583), (113.2144115, 22.9357406), (113.2144779, 22.9358042), (113.2145657, 22.9358396),
              (113.2146616, 22.9358414), (113.2147509, 22.9358092)]
    clon = sum(p[0] for p in circle) / len(circle)
    clat = sum(p[1] for p in circle) / len(circle)
    s = h.site(45, clat, clon)
    top_r = DIAMS[-1] / 2
    parts = []
    for i, d in enumerate(DIAMS):
        r = d / 2
        a = top_r - r            # every circle touches the top one on the north-east
        base = i * FLOOR
        # glazed band, set back a little inside its slab edge
        parts.append(h.part(s.circle(a, 0, r - 0.6, 48), base, base + FLOOR - 0.5))
        # the projecting floor slab / eave at the top of each band
        parts.append(h.part(s.circle(a, 0, r, 48), base + FLOOR - 0.5, base + FLOOR))
    # the roof disc, deeper than the top floor
    roof_base = len(DIAMS) * FLOOR
    parts.append(h.part(s.circle(0, 0, 27, 48), roof_base, roof_base + 1.4))
    # the rectilinear wing on the north-east, as OpenStreetMap outlines it
    wing = [[113.21482, 22.9357481], [113.2149902, 22.935914], [113.2150555, 22.9359816], [113.2151907, 22.9358672],
            [113.2152452, 22.935821], [113.2147839, 22.9353665], [113.2147355, 22.9354235], [113.214759, 22.935433],
            [113.2148254, 22.9354966], [113.2148604, 22.9355789], [113.2148584, 22.9356672], [113.21482, 22.9357481]]
    parts.append(h.part(wing, 0, 11))
    outline = [s.circle(0, 0, top_r, 48), wing]
    g = ['###########',
         '.#.#.#.#.#.',
         '.#########.',
         '..#.#.#.#..',
         '..#######..',
         '..#.#.#.#..',
         '...#####...',
         '...#.#.#...',
         '...#####...']
    return {'o': outline, 'p': parts, 'v': 30, 'g': g}
