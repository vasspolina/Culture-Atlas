"""The Kreeger Museum, 2401 Foxhall Road NW, Washington DC: the Kreegers' house by Philip Johnson with Richard Foster,
designed 1963, lived in 1967-1990, a museum since 1994.

The house is a grid of travertine cubes 22 ft (6.7 m) square, each covered by a shallow vault that shows on every face
as a round arch over the wall. The Great Hall, two storeys, has three vaults set higher than the rest; seen from the
entrance court on the west it is the one tall bay in the row. A narrow travertine pier stands at the south end of that
front.

Sources: the English Wikipedia article (22 ft module, 25 ft Great Hall, the three domes over the hall); Wikimedia
Commons photographs of the west front from the entrance court and of the east (garden) front over the pool; Esri
World Imagery of the roof (a grid of square vaults, the pool south-east of the north block). The outline is the DC GIS
footprint OpenStreetMap maps (way 91622933). Its edges come out in steps of about 6.8 m, the 22 ft module, so the
modules here are cut on that grid.
Published: the 6.7 m module. Estimated from the photographs: walls of the ordinary bays 6.0 m to the spring of the
vault, crown 8.0 m; Great Hall bays 8.5 m to the spring, crown 10.7 m; the pier 10 m. The lower garden storey on the
east, where the ground falls away, is left out: the model stands on the street level.

Frame: `along` runs NNW (bearing 349) with the long west front; `out` runs ENE (79), from that front (out -14) towards
the garden. Foxhall Road lies to the west, so the camera looks ENE at the entrance front.
"""

M = 6.8                 # the module, as the mapped footprint steps (22 ft is 6.7 m)
A0, O0 = -32.5, -13.9   # the grid's corner in the frame
LOW = (6.0, 8.0)        # spring, crown
HALL = (8.5, 10.7)

OUTLINE = [(15.3, 6.8), (8.5, 6.8), (8.5, 13.5), (-5.8, 13.4), (-5.7, -0.2), (-32.6, -0.4), (-32.5, -7.6),
           (-18.5, -7.4), (-18.5, -6.8), (-12.3, -6.8), (-12.2, -14.1), (4.9, -14.0), (28.7, -13.8), (28.6, 6.9)]


def inside(pt, poly):
    x, y = pt
    c = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[i - 1]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            c = not c
    return c


def draw(h):
    s = h.site(349)
    parts = []
    for i in range(9):
        for j in range(4):
            a0, o0 = A0 + i * M, O0 + j * M
            if not inside((a0 + M / 2, o0 + M / 2), OUTLINE):
                continue
            spring, crown = HALL if i == 6 and j <= 2 else LOW     # the Great Hall: along 8.3..15.1, three bays deep
            ring = s.box(a0, a0 + M, o0, o0 + M)
            parts.append(h.part(ring, 0, crown, crown - spring, 'dome'))
    parts.append(h.part(s.box(-6.6, -4.0, -15.2, -12.4), 0, 10.0))  # the pier at the south end of the west front
    return {
        'o': [s.ring(OUTLINE)],
        'p': parts,
        'v': 79,
        'g': ['....###....',
              '...#####...',
              '.#.#####.#.',
              '###########',
              '###########',
              '###########'],
    }
