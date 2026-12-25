"""Perez Art Museum Miami, 1103 Biscayne Boulevard, in Maurice A. Ferre (Museum) Park on Biscayne Bay (Herzog &
de Meuron, built 2010 to 2013, opened December 2013).

A platform on columns over open parking; on it a glazed ground floor; over that the galleries, closed concrete boxes
that jut out on every side; then a glazed office floor set back behind terraces. Slender columns run past all of it to
a canopy of timber slats round the museum's flat roof. The canopy is at two levels: the four corners stand 1.3 m higher
than the strips between them, and carry their beams on top. Planted tubes hang from it. A wide stair runs down from the
platform to the bay.

Sources: the architects' plans of levels 0 to 3, roof plan, sections and four elevations (scale 1:500, on ArchEyes); the
USGS laser survey of 2019 (FL_TopobathyFLKeysNOAA_Hydroflattened_2019), which gives every height and the plan positions
below, and agrees with the elevations to about 0.2 m; Esri aerial imagery; and photographs from the bay, the park side
and under the canopy. The canopy's place and bearing were first taken from OpenStreetMap (way 316749780), and the survey
confirms them.

Measured, above the paving on the bay side: platform 3.7 m, its north-west corner 5.4; gallery boxes 15.8; canopy 19.3
between the corners and 20.6 at the corners, beams 21.4; museum roof 21.1. Read off the elevations: the underside of the
gallery boxes (8.1 m) and of the platform (3.0 m). The columns stand where the plans put them. Estimated: the thickness of the columns and
planted tubes, and how low the tubes hang; only some of the tubes on the plans are drawn. Left out: the smaller stairs and
the ramp on the park side (the park is about 2 m higher there), the planting beds, and the open plant yard in the roof.

`along` runs with the canopy's long side, bearing 65 degrees, from its west-south-west end (0) to the bay end (about
116); `out` runs square to it towards the park on the south-south-east (0 to 73). The camera looks south-west from over
the water, as in the photographs from the causeway: the bay front and the north side.
"""


def A(x):
    """A plan's pixel column to metres along."""
    return 8.2 + (x - 113) / 9.11


def O(y):
    """A plan's pixel row to metres out."""
    return 4.3 + (y - 81) / 9.05


# Columns that reach the canopy, on the published plans of levels 1 and 3 (pixels).
COLUMNS = [(82, 82), (82, 165), (82, 248), (85, 343), (168, 343), (85, 415), (141, 415), (224, 415), (85, 498), (168, 498),
           (252, 498), (85, 554), (168, 581), (85, 665), (168, 665), (391, 672), (502, 672), (613, 658), (724, 658), (502, 75),
           (613, 75), (1058, 82), (1058, 165), (893, 248), (1003, 248), (1086, 248), (1044, 332), (893, 415), (1003, 415),
           (1072, 415), (1003, 498), (1072, 498), (948, 581), (1058, 581), (948, 665), (1058, 679)]
# Planted tubes, a few of each group on the same plans.
TUBES = [(1006, 180), (964, 207), (1040, 222), (1017, 233), (867, 346), (920, 377), (893, 400), (989, 525), (1018, 513),
         (964, 581), (1034, 554), (602, 644), (679, 671), (717, 644), (748, 657), (116, 580), (180, 596), (145, 623),
         (109, 622), (168, 377), (224, 364), (266, 398), (450, 88), (546, 75), (568, 92)]


def draw(h):
    s = h.site(65.1, 25.786101, -80.186929)   # the canopy's north-west corner (OSM)
    part = h.part
    under, deck, box, gal, office, roof = 3.0, 3.7, 8.1, 15.8, 19.3, 21.1
    p = []

    def plan(x0, x1, y0, y1):
        return s.box(A(x0), A(x1), O(y0), O(y1))

    # The platform, its raised north-west corner, and the stair to the bay.
    p.append(part(s.box(1.3, 109.8, 0.6, 72.6), under, deck))
    p.append(part(s.ring([(1.3, 0.6), (34.5, 0.6), (34.5, 8.2), (15.1, 8.2), (15.1, 24), (1.3, 24)]), deck, 5.4))
    for i in range(5):
        p.append(part(s.box(109.8 + 1.64 * i, 109.8 + 1.64 * (i + 1), 23.8, 65.0), 0, deck * (5 - i) / 6))
    # Below and on the platform: the workshop block, which stands on the ground, and the glazed ground floor.
    p.append(part(plan(176, 474, 116, 298), 0, box))
    p.append(part(plan(330, 786, 216, 587), deck, box))
    # The gallery floor: six concrete boxes, and the glazed floor they jut from.
    for b in ((113, 419, 81, 344), (419, 615, 109, 344), (668, 950, 81, 207), (196, 336, 538, 665), (444, 583, 483, 654),
              (780, 894, 438, 665)):
        p.append(part(plan(*b), box, gal))
    p.append(part(plan(288, 842, 125, 624), box, gal - 0.3))
    # The office floor, set back; the raised roof in its middle; the workshop's top storey at the north-west.
    p.append(part(plan(334, 810, 140, 590), gal, office))
    p.append(part(s.ring([(41.3, 13.5), (78.4, 13.5), (78.4, 55.5), (33.8, 55.5), (33.8, 44.7), (41.3, 44.7)]), office, roof))
    p.append(part(s.ring([(26.5, 10.6), (41.3, 10.6), (41.3, 28.3), (15.2, 28.3), (15.2, 20.0), (26.5, 20.0)]), gal, roof))
    # The canopy: four lower strips, then the four corners above them, round the museum's roof.
    for a0, a1, o0, o1 in ((32.0, 82.0, -0.5, 10.6), (32.0, 82.0, 60.6, 74.0), (84.8, 116.4, 20.5, 52.5), (-0.7, 32.4, 31.5, 53.5)):
        p.append(part(s.box(a0, a1, o0, o1), 18.5, 19.3))
    p.append(part(s.box(81.3, 116.4, 0.2, 23.5), 19.8, 20.6))
    p.append(part(s.box(81.3, 116.4, 49.5, 73.5), 19.8, 20.6))
    p.append(part(s.ring([(-0.7, 0.4), (33.5, 0.4), (33.5, 10.6), (15.2, 10.6), (15.2, 34.3), (-0.7, 34.3)]), 19.8, 20.6))
    p.append(part(s.box(-0.7, 33.5, 50.0, 73.5), 19.8, 20.6))
    # The beams on top of the corners.
    for a, o0, o1 in ((4.8, 0.4, 34.3), (14.9, 0.4, 34.3), (27.3, 0.4, 10.6), (4.8, 50, 73.5), (14.6, 50, 73.5), (26.8, 50, 73.5),
                      (87.8, 0.2, 23.5), (99.8, 0.2, 23.5), (112, 0.2, 23.5), (87.8, 49.5, 73.5), (99.8, 49.5, 73.5), (112, 49.5, 73.5)):
        p.append(part(s.box(a - 0.4, a + 0.4, o0, o1), 20.6, 21.4))
    # The columns, from the ground to the canopy, and the planted tubes.
    for x, y in COLUMNS:
        a, o = A(x), O(y)
        corner = (a > 81.3 or a < 33.5) and (o < 23.5 or o > 49.5)
        p.append(part(s.box(a - 0.4, a + 0.4, o - 0.25, o + 0.25), 0, 19.8 if corner else 18.5))
    for i, (x, y) in enumerate(TUBES):
        p.append(part(s.circle(A(x), O(y), 0.45, 8), (7.0, 8.5, 10.0)[i % 3], 18.5))
    return {
        'o': [s.ring([(1.3, 0.6), (109.8, 0.6), (109.8, 23.8), (118, 23.8), (118, 65), (109.8, 65), (109.8, 72.6), (1.3, 72.6)])],
        'p': p,
        'v': 225,
        'g': [
            '###.....###',
            '.#########.',
            '.#.#...#.#.',
            '.#.#####.#.',
            '.#.#####.#.',
            '.#.#####.#.',
            '.#..###..#.',
            '###########',
            '.#.#####.#.',
            '..#######..',
        ],
    }
