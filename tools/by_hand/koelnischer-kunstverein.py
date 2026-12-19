"""Kölnischer Kunstverein in "Die Brücke", Hahnenstraße 6, Cologne (Wilhelm Riphahn, 1949-1950, built for the British
Council; the Kunstverein's home since 1967), with the long two-storey exhibition wing west of it.

Sources: OpenStreetMap, which maps the block as way 50546864 ("Die Brücke", old name British Council, Wikidata
Q105714313) and the wing behind the lawn as way 50546861 ("Kölnischer Kunstverein / Filmclub 813"); both outlines are
kept as mapped. Photographs on Wikimedia Commons (category "Die Brücke (Köln)"): the street front straight on, the
corner seen from the south-east (the east side with its row of tall bay windows) and from the south-west (the west side
with three upper windows), and the exhibition wing straight on from Hahnenstraße. The building is a closed stone box
whose upper part rests on slender columns over a recessed, glazed ground floor at the street front, under a thin flat
roof slab that oversails every side. No heights are published; all are estimates scaled from the straight-on
photograph with the mapped 18.4 m street front as ruler, checked against the cars: the soffit over the ground floor
3.6 m, the walls 10.8 m, the roof slab's edge 11.5 m, its overhang about 1.4 m; the exhibition wing about 7 m. The
ground floor's set-back (2.5 m) and the four columns' places are read from the photographs.
Positions are in metres from the pin, east and north (the street front runs at a bearing of about 86 degrees and faces
Hahnenstraße to the south).
"""
import math


def draw(h):
    s = h.site(0)           # along = north, out = east
    part = h.part

    def ring(pts):          # pts as (east, north)
        return s.ring([(n, e) for e, n in pts])

    def offset(poly, d):    # a convex ring (anticlockwise, as (east, north)) pushed outwards by d
        n = len(poly)
        lines = []
        for i in range(n):
            (x0, y0), (x1, y1) = poly[i], poly[(i + 1) % n]
            L = math.hypot(x1 - x0, y1 - y0)
            nx, ny = (y1 - y0) / L, -(x1 - x0) / L          # outward normal of an anticlockwise ring
            lines.append(((x0 + nx * d, y0 + ny * d), (x1 - x0, y1 - y0)))
        out = []
        for i in range(n):
            (p, r), (q, t) = lines[i - 1], lines[i]
            den = r[0] * t[1] - r[1] * t[0]
            k = ((q[0] - p[0]) * t[1] - (q[1] - p[1]) * t[0]) / den
            out.append((p[0] + r[0] * k, p[1] + r[1] * k))
        return out

    p = []
    # Die Brücke, as OpenStreetMap outlines it: the stone box of the upper floors over the whole plan.
    block = [(-9.1, -10.0), (-6.3, -9.8), (9.2, -8.7), (9.0, -5.8), (7.2, 12.8), (7.1, 14.2), (-9.9, 13.5),
             (-9.8, 12.9), (-9.6, 2.3)]
    p.append(part(ring(block), 3.6, 10.8))
    # The ground floor, its street front set 2.5 m back under the cantilevered box (glazed entrance, display wall).
    ground = [(-9.2, -7.5), (9.0, -6.2), (9.0, -5.8), (7.2, 12.8), (7.1, 14.2), (-9.9, 13.5), (-9.8, 12.9), (-9.6, 2.3)]
    p.append(part(ring(ground), 0, 3.6))
    # The four slender columns carrying the street front, read from the straight-on photograph.
    fw, fe = (-9.1, -10.0), (9.2, -8.7)
    L = math.hypot(fe[0] - fw[0], fe[1] - fw[1])
    ux, uy = (fe[0] - fw[0]) / L, (fe[1] - fw[1]) / L
    for t in (0.5, 6.8, 12.5, 17.7):
        cx, cy = fw[0] + ux * t - uy * 0.45, fw[1] + uy * t + ux * 0.45
        c = [(cx + ux * a - uy * b, cy + uy * a + ux * b) for a, b in ((-0.2, -0.2), (0.2, -0.2), (0.2, 0.2), (-0.2, 0.2))]
        p.append(part(ring(c), 0, 3.6))
    # The thin roof slab, oversailing the box by about 1.4 m on every side.
    slab = offset([(-9.1, -10.0), (9.2, -8.7), (7.1, 14.2), (-9.9, 13.5)], 1.4)
    p.append(part(ring(slab), 10.8, 11.5))
    # The exhibition wing west of the block, two storeys behind its lawn, as OpenStreetMap outlines it.
    wing = [(-9.8, 12.9), (-51.2, 11.2), (-51.2, 11.8), (-60.4, 11.4), (-59.2, -0.8), (-58.0, -0.8), (-56.7, -0.8),
            (-50.7, -0.5), (-50.7, 0.8), (-9.6, 2.3)]
    p.append(part(ring(wing), 0, 7.0))
    # Its mark: the street front, the oversailing slab over the blank box on four columns.
    mark = ['###########',
            '.#########.',
            '.#########.',
            '.#########.',
            '.#########.',
            '.#########.',
            '.#########.',
            '.#..#..#.#.',
            '.#..#..#.#.']
    # Seen from Hahnenstraße, a little east of square to the front, so the east side's bay windows show too.
    return {'o': [ring(block), ring(wing)], 'p': p, 'v': 345, 'g': mark}
