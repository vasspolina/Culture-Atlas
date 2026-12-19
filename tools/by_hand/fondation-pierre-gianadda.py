"""Fondation Pierre Gianadda, Rue du Forum 59, Martigny (Leonard Gianadda, engineer, who drew the plans himself with
architects; built 1977 to 1978 over the Gallo-Roman temple found on the site in 1976, opened 19 November 1978).

One flat-roofed hall of board-marked concrete, square in feel, round the temple ruins, which lie sunk in the middle of
the floor under a gallery and roof lights. Its walls are what people know: all round, pointed prisms stand out from the
wall, each a triangle that rises from a sharp break line about 2.7 m up to a point at the roof edge, with an inverted
pyramid hanging below the break, so the walls read as a band of facets; on the street front two flat concrete canopies
with chamfered ends shelter the two doors at the top of a flight of steps, and two more stand on the park side.
Sources: OpenStreetMap (way 86750645, "La Fondation Pierre Gianadda", no height, and its main-entrance nodes, which
fall under the two street canopies); the swisstopo SWISSIMAGE orthophoto of the site, which shows the flat roof with
its small roof lights, the zigzag of prisms on all four sides, the canopies on the street and park fronts, the sunken
fountain court along the street and the water basin along the north-east side; Wikimedia Commons photographs
"Fondation Gianadda.jpg" and "20170810 103 martigny.jpg" (the street front, the steps and the canopies),
"Fondation Pierre-Gianadda - Martigny.jpg" and "20170810 106 martigny.jpg" (the west corner from the street, its big
corner prism and the south-west face), and "Martigny-p1030709.jpg" (along the street front); the record (Gard stone and
concrete, the temple in the central space).
Published: nothing on size or height. Estimated: the roof 30.0 by 26.3 m, measured on the orthophoto (OpenStreetMap's
outline is about 3 m longer and 1.4 m off to the north-west); the walls 10 m above the street, from people and the
steps in the photographs; the break line of the prisms at 2.7 m and their lower points at 1.0 m; the prisms about
2.5 m deep (3 m at the corners), set evenly along each side (the orthophoto shows them about 6 m apart); the canopies
6.7 m wide and 3.5 m deep with their tops at 7.2 m; the two glazed roof lights 0.8 m. Each prism is drawn as a
diamond centred on the wall line with a pyramid roof, so the part outside the wall rises from the break line to a point
on the roof edge as the real facets do. The basement car museum, the sculpture park, the Pavillon Szafran and the Vieil
Arsenal are not part of this building and are not drawn.
`along` runs north-east along the street front on the Rue du Forum (bearing 47.3), from the west corner at along = -15
to the north corner at along = 15; `out` runs south-east, away from the street, from the street front at out = -13.15
to the park front at 13.15. The origin is the middle of the roof. The record's pin stands in the park about 45 m to the
south-west of the building.
"""

HALF_A, HALF_O = 15.0, 13.15   # half the roof, along and out
TOP = 10.0                     # the roof edge above the street
BREAK = 2.7                    # where the prisms stand out furthest
LOW = 1.0                      # the lower points of the prisms


def draw(h):
    s = h.site(47.3, 46.09514, 7.070829)
    part = h.part
    p = []

    # The hall: one box, flat roofed.
    p.append(part(s.box(-HALF_A, HALF_A, -HALF_O, HALF_O), 0, TOP))

    def prism(c, t, n, w, d):
        """A prism centred at c on the wall line: t runs along the wall, n out of it; w wide, d deep."""
        def ring(k):
            return s.ring([(c[0] - k * w / 2 * t[0], c[1] - k * w / 2 * t[1]),
                           (c[0] + k * d * n[0], c[1] + k * d * n[1]),
                           (c[0] + k * w / 2 * t[0], c[1] + k * w / 2 * t[1]),
                           (c[0] - k * d * n[0], c[1] - k * d * n[1])])
        p.append(part(ring(0.5), LOW, (LOW + BREAK) / 2))         # the hanging point, in two steps
        p.append(part(ring(1.0), (LOW + BREAK) / 2, BREAK))
        p.append(part(ring(1.0), BREAK, TOP, TOP - BREAK, 'pyramidal'))   # the facets rising to the roof edge

    # Street front (out = -HALF_O, facing north-west) and park front (out = +HALF_O): a prism near each end and a narrow
    # one between the two canopies.
    for side in (-1, 1):
        o = side * HALF_O
        for a, w in ((-9.5, 4.2), (0.0, 2.6), (9.5, 4.2)):
            prism((a, o), (1, 0), (0, side), w, 2.5 if w > 3 else 2.0)
    # The two short sides (along = -HALF_A, south-west; along = +HALF_A, north-east): three prisms each.
    for side in (-1, 1):
        a = side * HALF_A
        for o in (-5.85, 0.0, 5.85):
            prism((a, o), (0, 1), (side, 0), 5.6, 2.5)
    # The corners: one prism on each, standing out along the diagonal.
    r = 0.7071
    for sa in (-1, 1):
        for so in (-1, 1):
            prism((sa * HALF_A, so * HALF_O), (-so * r, sa * r), (sa * r, so * r), 5.0, 3.0)

    # The canopies over the doors, two on the street and two on the park side: flat slabs with chamfered ends.
    for side, depth, width in ((-1, 3.5, 6.7), (1, 2.9, 6.2)):
        o0 = side * HALF_O
        for a in (-4.0, 4.0):
            hw = width / 2
            pts = [(a - hw, o0), (a - hw, o0 + side * depth * 0.6), (a - hw + 1.2, o0 + side * depth),
                   (a + hw - 1.2, o0 + side * depth), (a + hw, o0 + side * depth * 0.6), (a + hw, o0)]
            p.append(part(s.ring(pts), 6.2, 7.2))

    # The two glazed roof lights over the temple, in the middle of the roof.
    for a in (-2.4, 2.4):
        p.append(part(s.box(a - 1.6, a + 1.6, -1.4, 1.4), TOP, TOP + 0.8))

    outline = s.box(-HALF_A, HALF_A, -HALF_O, HALF_O)
    # Its mark: the street front, a band of facets, triangles rising to the roof edge over points hanging below.
    mark = ['###########',
            '#.###.###.#',
            '.#.#.#.#.#.',
            '###.###.###',
            '###########',
            '###.###.###',
            '.#...#...#.']
    # Seen from the Rue du Forum near the west corner, as in the photographs: the camera looks east-south-east at the
    # street front and the steps.
    return {'o': [outline], 'p': p, 'v': 120, 'g': mark}
