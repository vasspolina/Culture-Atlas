"""Western Front, 303 East 8th Avenue, Vancouver (built 1922 as a lodge hall for the Knights of Pythias; architect not
found; an artist-run centre since 1973).

A wood-frame hall clad in grey-green clapboard on the north-east corner of East 8th Avenue and Scotia Street. Its
front on 8th Avenue is a flat false front, the "pioneer-style" facade the centre is named for: three rows of windows
under a boarded band and a bracketed cornice, rising above the roof behind. Behind the front block a long gabled hall
wing runs north along Scotia Street, two tall storeys to the eaves, with roof vents on its ridge.

Sources: OpenStreetMap way 292460590 "The Western Front" (building:levels 3, start_date 1922, no heights), whose outline
is kept as `o` and matches the Esri World Imagery aerial once the aerial's lean to the north-west is allowed for.
Photograph seen: Wikimedia Commons "Western Front Building.JPG" (2008, from the south-west corner, showing the false
front and the Scotia Street side). The aerial shows the roof plan: a front block about 9 m deep under an east-west
gable, the hall wing about 9.5 m wide under a north-south gable, a flat roof between the wing and the east wall, and a
lower annex at the back half hidden by a tree.
Published: only the footprint (OpenStreetMap) and the three levels. Estimated from the photograph, by window rows and
the cornice: the false front 11 m, the eaves 8 m, the ridges 10 m, the flat roof 8 m, the rear annex 4 m (not seen in
any photograph).

Frame: h.site(90.8) at the outline's south-west corner (8th Avenue and Scotia Street): `along` runs east along the 8th
Avenue front, `out` runs south, so the building lies at negative `out`, in metres.
"""

SW = (49.2637465, -123.0987918)
RING = [(49.2640468, -123.0987851), (49.2637465, -123.0987918), (49.2637445, -123.0985825),
        (49.2639763, -123.0985773), (49.2639766, -123.0986075), (49.2640305, -123.0986063),
        (49.2640309, -123.0986493), (49.2640455, -123.098649), (49.2640468, -123.0987851)]


def draw(h):
    s = h.site(90.8, *SW)
    P = h.part
    o = [[[lon, lat] for lat, lon in RING]]
    W = 15.2       # front width along 8th Avenue (outline)
    D = 25.6       # depth of the full-width body, to the notch in the outline's north-east corner
    FRONT = 9.0    # depth of the front block (aerial)
    WING = 9.5     # width of the hall wing on the Scotia Street side (aerial)
    parts = [
        # false front: a thin wall across the whole 8th Avenue face, up to the cornice
        P(s.box(0, W, 0, -0.5), 0, 11.0),
        P(s.box(-0.2, W + 0.2, 0.3, -0.6), 10.6, 11.0),                  # cornice
        # front block behind it, gable ridge east-west, hidden from the street
        P(s.box(0, W, -0.5, -FRONT), 0, 10.0, 2.0, 'gabled'),
        # hall wing along Scotia Street, gable ridge north-south
        P(s.box(0, WING, -FRONT, -D), 0, 10.0, 2.0, 'gabled'),
        P(s.box(WING / 2 - 0.4, WING / 2 + 0.4, -12.6, -13.4), 9.8, 11.0),  # roof vents on the ridge
        P(s.box(WING / 2 - 0.4, WING / 2 + 0.4, -19.6, -20.4), 9.8, 11.0),
        # flat-roofed east part between the wing and the east wall
        P(s.box(WING, W, -FRONT, -D), 0, 8.0),
        # lower rear annex, stepped as the outline is
        P(s.box(0, 13.1, -D, -31.6), 0, 4.0),
        P(s.box(0, 9.9, -31.6, -33.3), 0, 3.0),
    ]
    g = [
        '###########',
        '.#########.',
        '.#########.',
        '.#.#.#.#.#.',
        '.#########.',
        '.#.#.#.#.#.',
        '.#########.',
        '.#.#.#.#.#.',
        '.#########.',
        '.#########.',
    ]
    return {'o': o, 'p': parts, 'v': 25, 'g': g}
