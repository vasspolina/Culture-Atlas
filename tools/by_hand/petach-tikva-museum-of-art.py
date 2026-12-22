"""Petach Tikva Museum of Art, 30 Arlozorov Street, Petah Tikva (the Petah Tikva Museums Complex, Yad Labanim).

By the organisation rule the record is drawn as the building it occupies: the Yad Labanim memorial complex, one
low modernist building of linked flat-roofed wings around a planted court. Yad Labanim house by Andre Leitersdorf and
Iliya Belzitsman, opened 1953 (Israel Prize 1980); in its first decade it grew by the Krol wing, the historical museum
and the art museum (core opened 1964); renovated in the 1990s (top-floor hall made an auditorium) and the early 2000s
(raised terrace, main gate moved in front of the art museum; museum reopened 2004). The museum's own galleries and the
rest of the complex (memorial house, archive, auditorium, children's museum) share the one outline, so it is drawn whole.

Sources: OpenStreetMap ways 195073016 (the complex outline), 195073014 and 195073015 (the white gallery box and the
skylit strip beside it), 209734670 (west end of the north wing); OSM node 1912262153 (the museum, wikidata Q6607590)
lies inside the outline. Esri World Imagery at zoom 19: the split into wings, the court with trees, the two pyramidal
skylights, the tall east wing (its shadow falls on the lower roof to its west). Commons photographs
'Petah_Tikva_Museum_of_Art.jpg' (2007: low wings with deep cantilevered roof slabs and a clerestory band, on the lawn)
and 'Beit_Ha-Banim_IMG_4632.JPG' (the two-storey Yad Labanim house on its paved terrace); museum exhibition text
'Seen from Here' (architects, dates, renovations). Published: architects and dates, the outline (OSM). Estimated from
the photographs: the two-storey east wing 10 m, the south hall 7 m, the white gallery box 7.5 m, the lower wings
4.5 to 5 m, the skylight pyramids rising 3 m above a 4.5 m roof.

The wings are cut out of the OSM outline by straight lines read off the aerial picture (`clip` below), so the parts
keep the mapped edges. `site` (bearing 96, along the skylit strip's long side, eastwards; out to its right, south) only
places the two skylights. The record's pin (32.085, 34.873) is in the trees about 55 m east of the building.
"""

E = [[34.872838, 32.085747], [34.8730534, 32.085747], [34.8730534, 32.08541], [34.8727781, 32.08541]]
S = [[34.8722041, 32.0853456], [34.872669, 32.0853456], [34.872669, 32.0850653], [34.8722041, 32.0850653]]
M1 = [[34.8722041, 32.085747], [34.872669, 32.085747], [34.872669, 32.0853456], [34.8722041, 32.0853456]]
M2 = [[34.872669, 32.085747], [34.872838, 32.085747], [34.8727781, 32.08541], [34.872669, 32.08541]]
M3 = [[34.872669, 32.08541], [34.8730534, 32.08541], [34.8730534, 32.0850653], [34.872669, 32.0850653]]

COMPLEX = [[34.8722348, 32.0851974], [34.8724917, 32.0851731], [34.8724863, 32.0851322], [34.8726271, 32.0851189],
           [34.8726325, 32.0851782], [34.8728097, 32.085138], [34.8729736, 32.0856564], [34.8727071, 32.0857169],
           [34.8726607, 32.0855712], [34.8724821, 32.0856589], [34.8724227, 32.0855753], [34.8726288, 32.0854712],
           [34.8725766, 32.0853039], [34.8722525, 32.0853321], [34.8722348, 32.0851974]]
BOX = [[34.8722769, 32.0853733], [34.8723563, 32.0853627], [34.8723685, 32.0854283], [34.8722891, 32.0854389],
       [34.8722769, 32.0853733]]
STRIP = [[34.8723859, 32.0854061], [34.8723796, 32.0853562], [34.8725367, 32.0853421], [34.872543, 32.085392],
         [34.8723859, 32.0854061]]
NWEST = [[34.8724227, 32.0855753], [34.8724821, 32.0856589], [34.8723869, 32.0857074], [34.8723276, 32.0856238],
         [34.8724227, 32.0855753]]


def clip(ring, region):
    """The part of a ring inside a convex region (Sutherland-Hodgman), closed."""
    pts = ring[:-1]
    reg = region if _area(region) > 0 else region[::-1]
    for i in range(len(reg)):
        a, b = reg[i], reg[(i + 1) % len(reg)]
        inside = lambda p: (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) >= 0
        def cut(p, q):
            d1 = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
            d2 = (b[0] - a[0]) * (q[1] - a[1]) - (b[1] - a[1]) * (q[0] - a[0])
            t = d1 / (d1 - d2)
            return [round(p[0] + (q[0] - p[0]) * t, 7), round(p[1] + (q[1] - p[1]) * t, 7)]
        out = []
        for j in range(len(pts)):
            p, q = pts[j - 1], pts[j]
            if inside(q):
                if not inside(p):
                    out.append(cut(p, q))
                out.append(q)
            elif inside(p):
                out.append(cut(p, q))
        pts = out
        if not pts:
            return None
    return pts + [pts[0]]


def _area(r):
    return sum(r[i - 1][0] * r[i][1] - r[i][0] * r[i - 1][1] for i in range(len(r)))


def draw(h):
    P = h.part
    parts = []
    for region, top in ((E, 10.0), (S, 7.0), (M1, 5.0), (M2, 4.5), (M3, 4.5)):
        r = clip(COMPLEX, region)
        if r:
            parts.append(P(r, 0, top))
    parts.append(P(NWEST, 0, 5.0))                 # west end of the north wing
    parts.append(P(BOX, 0, 7.5))                   # white gallery box
    parts.append(P(STRIP, 0, 4.5))                 # skylit gallery strip
    s = h.site(96, 32.0853562, 34.8723796)         # at the strip's south-west corner
    for a0 in (0.6, 7.2):
        parts.append(P(s.box(a0, a0 + 6.2, -6.8, -0.6), 4.5, 7.5, 3.0, 'pyramidal'))
    return {
        'o': [COMPLEX, BOX, STRIP, NWEST],
        'p': parts,
        'v': 20,
        'g': ['...........',
              '...........',
              '.....######',
              '.....#....#',
              '######....#',
              '#....#....#',
              '#.#.##....#',
              '#....#....#',
              '###########',
              '...........',
              '...........'],
    }
