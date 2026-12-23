"""Perez Art Museum Miami, 1103 Biscayne Boulevard, in Maurice A. Ferre (Museum) Park on Biscayne Bay (Herzog &
de Meuron, built 2010 to 2013, opened December 2013).

A raised platform over open-air parking, lifting the art above storm surge; the slender columns that carry the
platform run on up to one flat canopy of timber slats on concrete beams that covers the whole site and shades a
veranda round the enclosed museum. Patrick Blanc's hanging gardens, tall planted cylinders, hang from the canopy over
the veranda. A wide stair runs down from the platform on the bay side to the waterfront promenade.

Sources: Wikipedia (three storeys, 200,000 sq ft of which 120,000 inside, the stair "nearly the entire 180-foot
width of the platform"), Metalocus project data (117 m long, 73 m wide, 21 m high, four levels: parking, then three
museum levels), ArchEyes and The Architect's Newspaper (canopy over concrete beams, veranda, hanging cylinders), and
OpenStreetMap, whose canopy outline (way 316749780, 114.7 by 72.5 m) matches the published plan and whose enclosed
museum part (way 484587327) is kept as mapped. The mapped site outline also takes in the Frost Museum of Science to
the south-west; that building is left out here.

Published: length, width and overall height 21 m. Estimated: the platform at 4.5 m, the canopy's depth (1.5 m), the
height of the gallery floors, the smaller top storey, and the number and places of the columns and hanging gardens.

`along` runs with the canopy's long side, bearing 65 degrees, from its west-south-west end (0) to the bay end
(114.7); `out` runs square to it towards the park on the south-south-east (0 to 72.5). The bay face is the short
east-south-east side; the camera looks back at it from over the water.
"""


def draw(h):
    s = h.site(65.1, 25.786101, -80.186929)   # the canopy's north-west corner (OSM)
    part = h.part
    L, W = 114.7, 72.5
    deck, under, top = 4.5, 19.5, 21.0
    p = []
    # The platform over the parking, ending on the bay side in the wide stair down to the promenade.
    p.append(part(s.box(0, 98, 0, W), 0, deck))
    for i, a in enumerate((98, 103, 108)):
        p.append(part(s.box(a, a + 5, 4, W - 4), 0, deck * (3 - i) / 4))
    # The enclosed museum (OSM's mapped part): two gallery floors, then the smaller top storey of offices.
    museum = s.ring([(26.4, 10.3), (85.0, 9.9), (85.4, 60.4), (31.9, 60.8), (31.7, 28.2), (15.7, 28.4), (15.5, 10.4)])
    p.append(part(museum, deck, 14.0))
    p.append(part(s.box(32, 78, 16, 56), 14.0, under))
    # The canopy over everything.
    p.append(part(s.box(0, L, 0, W), under, top))
    # Slender columns round the veranda, platform to canopy.
    for a in (4, 40, 75, 108):
        for o in (4, W - 4):
            p.append(part(s.box(a - 0.4, a + 0.4, o - 0.4, o + 0.4), deck, under))
    for o in (24, 48):
        p.append(part(s.box(107.6, 108.4, o - 0.4, o + 0.4), deck, under))
        p.append(part(s.box(3.6, 4.4, o - 0.4, o + 0.4), deck, under))
    # Hanging gardens: planted cylinders hung from the canopy, mostly over the bay veranda and the long sides.
    for a, o in ((92, 14), (96, 30), (91, 44), (97, 58), (20, 4.5), (52, 5), (70, 4.5), (45, 67), (64, 67.5), (8, 50)):
        p.append(part(s.circle(a, o, 1.4, 12), 9.0, under))
    return {
        'o': [s.box(0, L, 0, W)],
        'p': p,
        'v': 295,
        'g': [
            '###########',
            '###########',
            '.#..#.#..#.',
            '.#.##.##.#.',
            '.#.##.##.#.',
            '.#.#####.#.',
            '.#.#####.#.',
            '###########',
            '.#########.',
            '#.........#',
        ],
    }
