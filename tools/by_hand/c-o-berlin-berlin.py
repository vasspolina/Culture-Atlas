"""C/O Berlin in the Amerika Haus, Hardenbergstrasse 22-24, Berlin-Charlottenburg (Bruno Grimmek, 1956-57; renovated
2012-14 by Holger Sack for C/O Berlin, which fills the building).

A two-storey, cubic main block along Hardenbergstrasse with glazed street fronts, and a wing behind it holding the
lecture hall and reading room (Berlin Denkmaldatenbank 09096192). The one closed wall on the street front is the
mosaic slab over the entrance: the upper floor's skylit exhibition hall, cantilevered over a recessed, glazed ground
floor, in blue and grey mosaic with red stripes (a modified US flag). Glazed wings flank it, a little lower.

Sources: OpenStreetMap way 32493294 "Amerika-Haus" (outline, 2 levels, flat roof, no heights), used as the outline and
for every position; the Denkmaldatenbank entry and de.wikipedia for the massing; photograph seen: Wikimedia Commons
"Amerika-Haus, Berlin-4514.jpg" (the street front, square on). Published: two storeys, flat roof, the plan from OSM.
Estimated: every height (from the photograph: mosaic block about 10.5 m, side wings about 9 m, ground floor 3.6 m),
the mosaic slab's 1.5 m overhang, and the rear wing's heights (no view of it seen; 7 to 7.5 m guessed).

Frame: h.site(126) at the pin: `along` runs south-east along Hardenbergstrasse, `out` runs south-west, away from the
street (the street front is at out -9; the street itself is at out -40). Camera looks south-west at the front.
"""

OUTLINE = [
    (13.3304056, 52.506592), (13.3303661, 52.5065614), (13.3300246, 52.5067151), (13.3299207, 52.5066278),
    (13.3302156, 52.5064931), (13.330267, 52.5065361), (13.3303022, 52.5065206), (13.3301345, 52.5063836),
    (13.3303249, 52.5062934), (13.3305827, 52.5065111), (13.3307065, 52.5064549), (13.3308441, 52.5065715),
    (13.3307169, 52.5066303), (13.3307405, 52.5066474), (13.3306544, 52.5066857), (13.3305586, 52.5067283),
    (13.3305412, 52.5067138), (13.3303434, 52.5068017), (13.3302525, 52.5068426), (13.3301985, 52.5067987),
    (13.3301567, 52.5068173), (13.3300712, 52.5067483), (13.3301137, 52.5067287), (13.3301101, 52.5067254),
]


def draw(h):
    s = h.site(126)
    P = h.part
    parts = [
        # main block along the street, out -9..9
        P(s.box(2.7, 13.5, -6.7, 9.4), 0, 9.0),           # south-east glazed wing (left in the street view)
        P(s.box(-12.5, 2.8, -7.8, 9.2), 0, 3.6),          # recessed glazed entrance floor under the mosaic slab
        P(s.box(-12.5, 2.8, -9.3, 9.2), 3.6, 10.5),       # the mosaic slab: upper exhibition hall, cantilevered
        P(s.box(-8.5, -1.0, 0.0, 6.5), 10.5, 11.2),       # its skylight
        P(s.box(-36.8, -12.5, -7.3, 9.0), 0, 9.0),        # north-west glazed wing
        P(s.box(-40.4, -36.8, -1.3, 8.4), 0, 9.0),        # north-west end
        # behind the main block
        P(s.box(-13.0, 3.2, 9.0, 39.0), 0, 7.5),          # rear wing: lecture hall and reading room
        P(s.box(-40.9, -12.5, 9.0, 25.4), 0, 7.0),        # western rear part (annex of 2016 for the Landeszentrale)
    ]
    return {
        'o': [[list(p) for p in OUTLINE + [OUTLINE[0]]]],
        'p': parts,
        'v': 216,
        'g': [
            '...........',
            '..#######..',
            '..#######..',
            '###########',
            '#.#######.#',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
