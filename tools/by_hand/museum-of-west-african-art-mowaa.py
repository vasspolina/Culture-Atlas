"""MOWAA Institute, Museum of West African Art campus, Benin City (Adjaye Associates, opened November 2024).

Of the campus Adjaye Associates designed on the old Central Hospital grounds south of King's Square, only the Institute
stands: a single-storey building of rammed laterite walls under one pigmented in-situ concrete roof slab that overhangs
them, with a row of south-facing sawtooth skylights over the archive core (4,450 m2 published by Adjaye Associates;
MOWAA gives 4,500 m2). The museum building in the campus renderings is not built (construction paused, MOWAA,
September 2026), so it is not drawn.
Sources: Adjaye Associates' project text and the drawings and photographs published with it on Metalocus (site plan;
north, south, east and west elevations; two sections; Marco Cappelletti's photographs of the south front with its low
lens-shaped window and the deep overhang, and of the clerestory hall inside); MOWAA's own pages; Esri satellite imagery,
which shows the finished roof at the corner of the two roads south of King's Square. OpenStreetMap does not map the
building (only the old Central Hospital grounds around it).
Plan: traced from the satellite imagery, in metres east and north of the pin: about 68 m east to west and 95 m north to
south, the north edge scooped, the east side gently bowed, the south-west corner cut back on a slant; the six sawtooth
rows, the two long clerestory strips and two panel strips on the roof are traced from the same image. The pin stands on
the building, on the sawtooth rows.
Heights (none published; estimated from the elevations and sections against their own proportions and the people
drawn in them, and from the photographs): walls to the slab's soffit about 4.6 m, set back about 2.5 m under the
overhang; the slab's top and parapet 6.4 m; the sawtooth skylights to 9.8 m, their glazed faces to the south; the
clerestory strips 1.4 m and the panel strips 0.6 m above the roof.
Frame: `along` runs north, `out` runs east, from the pin.
"""

# The roof slab's edge, as (east, north) metres from the pin, traced clockwise from the north-west corner.
EDGE = [(-42.7, 54.6), (-36.5, 52.4), (-29.7, 51.3), (-20.5, 54.8), (-11.9, 58.8), (13.4, 58.5), (14.6, 44.0),
        (16.0, 27.6), (17.6, 13.0), (18.5, -0.6), (19.4, -16.0), (20.8, -33.2), (-35.6, -36.2), (-47.2, -11.7),
        (-38.6, 6.8)]


def inset(pts, d):
    """The polygon moved inward by d metres (corners mitred); pts run clockwise in (east, north)."""
    out = []
    n = len(pts)
    for i in range(n):
        a, b, c = pts[i - 1], pts[i], pts[(i + 1) % n]
        def normal(p, q):
            dx, dy = q[0] - p[0], q[1] - p[1]
            ln = (dx * dx + dy * dy) ** 0.5
            return (-dy / ln, dx / ln)          # to the left of p->q: outward, for a clockwise ring
        n1, n2 = normal(a, b), normal(b, c)
        mx, my = n1[0] + n2[0], n1[1] + n2[1]
        ml = (mx * mx + my * my) ** 0.5
        mx, my = mx / ml, my / ml
        cos = mx * n1[0] + my * n1[1]
        k = d / max(cos, 0.3)
        out.append((b[0] - mx * k, b[1] - my * k))
    return out


def draw(h):
    s = h.site(0)
    part = h.part
    ring = lambda pts: s.ring([(n, e) for e, n in pts])
    box = lambda e0, e1, n0, n1: s.box(n0, n1, e0, e1)
    ROOF = 6.4
    p = []
    # The rammed-earth walls under the overhang, and the slab over them.
    p.append(part(ring(inset(EDGE, 2.5)), 0, 4.6))
    p.append(part(ring(EDGE), 4.6, ROOF))
    # Six sawtooth skylights over the archive core: each rises to its glazed south face and falls toward the north.
    top = 9.8
    for i in range(6):
        n1 = 10.7 - i * 6.43
        p.append([[box(-28.9, -3.0, n1 - 6.43, n1)], ROOF, top, round(top - ROOF, 2), 'skillion', 0, 0])
    # The long clerestory strips on the west and east sides of the roof.
    p.append(part(box(-36.5, -30.6, 0.9, 33.5), ROOF, ROOF + 1.4))
    p.append(part(box(8.9, 14.8, -18.4, 27.6), ROOF, ROOF + 1.4))
    # Two strips of panels north of the sawtooth rows.
    p.append(part(box(-30.0, 4.0, 23.1, 28.5), ROOF, ROOF + 0.6))
    p.append(part(box(-30.0, 4.0, 14.2, 19.6), ROOF, ROOF + 0.6))
    # Its mark: the long low block seen from the west, the sawtooth row on its roof, the arch of the porch at the south end.
    mark = ['....#..#..#',
            '...##.##.##',
            '###########',
            '###########',
            '.#########.',
            '.######.##.',
            '.#####...#.']
    # The camera looks north-north-east, at the south front with its lens window and the porch on the west side.
    return {'o': [ring(EDGE)], 'p': p, 'v': 15, 'g': mark}
