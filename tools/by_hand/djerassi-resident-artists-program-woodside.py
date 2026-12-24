"""Djerassi Resident Artists Program, 2325 Bear Gulch Road, Woodside: the Artists' Barn, the head building of the
ranch (a 12-sided cattle barn of about 1965, converted to studios, a common room and kitchen when the program
expanded in 1983).

Sources: djerassi.org (facilities page: "remodeled 12-sided cattle barn", c.1965; history page: converted 1983) and
its photograph of the barn by Anthony Lindsey: one storey of floor-to-ceiling glass and dark wood under a broad,
low-pitched dark roof of twelve faces with a wide eave, a flat top and a small box on it; an aerial view from the
ridge shows it as a pale disc among the trees. The footprint is OpenStreetMap's way 370517707 ("Artists' Barn"),
about 33 m east-west by 38 m north-south, which fits the photographs; it is kept as it is. No height is published:
estimates from the photograph are glass walls to 3.0 m, eave fascia to 3.4 m, roof rising to a flat top at 5.0 m,
the box on top to about 5.9 m. The roof is drawn as a regular twelve-sided ring fitted to the outline, stepped
in toward its centre.
The record's pin (37.375, -122.25) is a rounded figure about 4.6 km east-north-east of the barn, which stands at
37.36401, -122.30061, so `--check` reports every corner as over 1500 m from the pin until the pin is moved.
`along` runs east from the barn's centre, `out` runs south.
"""

import math

LAT, LON = 37.36401, -122.30061

# OpenStreetMap way 370517707, [lon, lat]
RING = [
    [-122.3007635, 37.3641169], [-122.3008141, 37.3640547], [-122.3008187, 37.3639687], [-122.3007773, 37.3638973],
    [-122.3006852, 37.3638497], [-122.3005861, 37.3638424], [-122.3004848, 37.3638808], [-122.3004318, 37.363954],
    [-122.3004318, 37.3640327], [-122.3004088, 37.3640456], [-122.3004572, 37.3641261], [-122.3005516, 37.3641755],
    [-122.3006713, 37.364181], [-122.3007635, 37.3641426], [-122.3007635, 37.3641169],
]


def draw(h):
    s = h.site(90, LAT, LON)
    part = h.part
    pts = [s.of(p) for p in RING[:-1]]
    ca = sum(a for a, o in pts) / len(pts)
    co = sum(o for a, o in pts) / len(pts)

    def scaled(f):
        # a regular twelve-sided ring fitted to the mapped one (mean radius 18.4 m, a corner at 52 degrees)
        r = 18.4 * f
        return s.ring([(ca + r * math.cos(math.radians(52 + 30 * i)), co + r * math.sin(math.radians(52 + 30 * i)))
                       for i in range(12)])

    p = [
        part(s.ring(pts), 0, 3.0),             # glass and timber walls, on the mapped outline
        part(scaled(1.10), 3.0, 3.4),          # eave and fascia, overhanging
        part(scaled(0.92), 3.4, 3.9),          # the twelve roof faces, in steps
        part(scaled(0.78), 3.9, 4.4),
        part(scaled(0.63), 4.4, 5.0),          # flat top
        part(s.box(ca - 2.5, ca + 2.5, co - 2.0, co + 2.0), 5.0, 5.9),   # box on the roof
    ]
    return {
        'o': [RING],
        'p': p,
        'v': 45,
        'g': [
            '...........',
            '...........',
            '...........',
            '....###....',
            '..#######..',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '...........',
        ],
    }
