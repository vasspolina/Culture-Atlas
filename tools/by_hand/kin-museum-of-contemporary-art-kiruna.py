"""Kin, Konstmuseet i Norr, Kiruna: floors 2 to 5 of Kristallen, Kiruna's town hall, Stadshustorget 1 (Henning Larsen
Architects, competition won 2013, built 2015 to 2018 with LKAB as client, opened 22 November 2018).

Kin is an organisation with no building of its own: its galleries are the gold-clad, cube-shaped rooms of the town
hall's core, rising from the entrance floor to the fifth floor (Kiruna municipality's Kristallen brochure, 2019). So
the town hall is drawn whole. The 1958 bell tower that stands beside it, 40 m to the south-west, is a separate
structure (mapped by OpenStreetMap on its own) and is not drawn here. No other drawing in tools/by_hand covers this
building.

The building is a drum: a glazed entrance floor set back under three storeys of white granite bands with ribbon
windows. Above the drum's flat roof rise the gold cubes of the core, a cluster of rectangular blocks turned about 45
degrees to the compass, their roofs at several heights. Sources: the brochure, ARQA's project page, OpenStreetMap way
1074379657 ("Kiruna Stadshus - Kristallen": a circle 60 m across, with a small entrance porch on the south side and
another bump on the north-west), the Commons photograph "Kiruna Stadshus - Kristallen 2026-01-07 01.jpg" (from
Stadshustorget, looking north-west: the drum, the porch, two gold cubes above the roof), and Esri World Imagery at zoom
18, which shows the roof from above: the drum's rim and, inside it, the turned blocks of the core, about 44 m long
(along) and 40 m wide, their corners reaching the rim.

Published: building height 34 m; entrance floor 53 m across; the drum has the entrance floor plus three storeys and the
core reaches the fifth floor; a 46 m truss carries the hanging core (the brochure). The outline (OpenStreetMap; a
circle of radius 30.0 m by a fitted centre). Estimated: the entrance floor to 5.5 m, the stone bands stepping out from
29 m to 30 m radius, the drum's roof at 21 m (four storeys and a parapet, judged on the photograph); the core's blocks,
their places from the aerial view and their heights from the photograph (the tallest cube, left of middle as seen from
the square, to the published 34 m; the others to 27, 26, 25.5 and 23.5 m); the porch's depth and its height of 5 m.

`along` runs north-east (bearing 45), with the long sides of the core's blocks; `out` runs south-east. The origin is
the middle of the drum, 4.7 m north of the pin, which stands inside the building.
"""

LAT, LON = 67.849044, 20.302770     # the middle of the drum (circle fitted to OpenStreetMap way 1074379657)

OUTLINE = [[20.302613, 67.8493047], [20.3025954, 67.8493199], [20.3024722, 67.8493056], [20.3024881, 67.8492896],
           [20.3024358, 67.8492833], [20.3022388, 67.8492258], [20.302106, 67.8491462], [20.3020531, 67.8490544],
           [20.3020796, 67.8489704], [20.3021738, 67.8488935], [20.3023262, 67.8488313], [20.3025222, 67.84879],
           [20.3027212, 67.8487752], [20.3028088, 67.8487235], [20.3029143, 67.8487489], [20.3028633, 67.848779],
           [20.3029654, 67.8487835], [20.3031693, 67.848819], [20.303334, 67.8488766], [20.3034437, 67.8489505],
           [20.3034873, 67.8490335], [20.3034534, 67.8491266], [20.3033372, 67.8492097], [20.3031527, 67.8492729],
           [20.302922, 67.8493084], [20.302673, 67.849312], [20.302613, 67.8493047]]

DRUM = 21.0


def draw(h):
    s = h.site(45, LAT, LON)
    P = h.part
    parts = [
        P(s.circle(0, 0, 26.5, 48), 0, 5.5),            # glazed entrance floor, 53 m across
        P(s.circle(0, 0, 29.0, 48), 5.5, 10.0),         # first stone band and ribbon window
        P(s.circle(0, 0, 29.5, 48), 10.0, 15.0),
        P(s.circle(0, 0, 30.0, 48), 15.0, DRUM),        # top band and parapet
    ]
    # the core: blocks turned with the frame, low ones just above the drum's roof, the cubes higher
    for a0, a1, o0, o1, top in [
        (-20, -6, -16, 12, 23.5),      # south-west blocks
        (-6, 10, -18, 20, 23.5),       # middle band
        (10, 22, -15, 16, 23.5),       # north-east blocks
        (-13, -1, 3, 15, 34.0),        # the tallest gold cube, seen left of middle from the square
        (1, 11, 0, 12, 27.0),          # the lower cube to its right
        (12, 20, -8, 3, 25.5),         # the edge of a third, at the right
        (-6, 6, -16, -4, 26.0),        # a block on the north-west side of the cluster (shadow on the aerial)
    ]:
        parts.append(P(s.box(a0, a1, o0, o1), DRUM, top))
    # the gold entrance porch on the square (south), from OpenStreetMap's bump, run back to the glass wall
    porch = [[20.3028088, 67.8487235], [20.3029143, 67.8487489], [20.3028633, 67.848790], [20.3027050, 67.848835],
             [20.3026600, 67.848815]]
    parts.append(P([porch[0], porch[1], porch[2], porch[3], porch[4], porch[0]], 0, 5.0))
    return {
        'o': [OUTLINE],
        'p': parts,
        'v': 330,
        'g': [
            "....##.....",
            "...####....",
            "..#######..",
            ".#########.",
            "#.........#",
            "###########",
            "#.........#",
            "###########",
            "#.........#",
            "###########",
            ".#.#.#.#.#.",
        ],
    }
