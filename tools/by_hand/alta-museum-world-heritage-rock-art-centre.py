"""World Heritage Rock Art Centre, Alta Museum, Hjemmeluft, Alta (Atelier 2, Alta; opened 17 June 1991, European
Museum of the Year 1993; east-end extension by Borealis arkitekter, Tromso, 2013).

The museum building only: the rock-carving trails down the slope to the shore are not a building. Two storeys of
rendered white walls under slate, built into the slope above the bay. The entrance is on the upper floor from the
south, and the north side stands a full storey taller over the lawn toward the fjord. The plan is a gentle crescent
of four linked wings. The west wing runs north-east, the entrance wing turns the corner, and the tallest east wing
runs east. Each wing has the same section: a long slate slope rising from a low eave over the entrance side, a band
of clerestory windows where the roof steps down, and a shorter, flatter slate slope falling to the two-storey north
facade. At the east end a newer, lower piece with its own stepped end wall stands against the tall wing.

Sources: OpenStreetMap way 199120158 (building=civic, the museum node 8273593828 inside it), whose outline matches
the Esri World Imagery aerial to about 1 m; its corners give every wing here. Photographs seen: Wikimedia Commons
"Alta Museum - panoramio (9)" (from the hill to the east, the east end walls), "Alta Museum" (an older view from the
north-east), "Alta, museo, esterno 01" to "03 ingresso" (the entrance side); the UiT Arkitekturguide's seven photos
of the building (the north facade with its deck and clerestory bands, the entrance porch, the east end wall). The
aerial shows each wing's roof as a light south slope over a little more than half its width, a dark line where it
steps, and a darker north slope. Published: two storeys, the crescent plan, the materials (Arkitekturguide).
Estimated: every height, from storey counts, the doors and the photographs. The model stands on one ground level, so
the eaves are a compromise: about 4 m on the entrance side (3.3 m over the plaza in the photographs), 6 to 7 m on the
north side (two storeys over the lower lawn). Ridges rise from about 9 m in the west wing to 11.5 m in the east wing.
The east-end piece is about 9.5 m. The low glass entrance porch is about 4 m.

Frame: h.site(0) at the pin, `along` runs north and `out` runs east, in metres. Corners below are written
(east, north).
"""
import math

LAT, LON = 69.947393, 23.186298

# Wings: (south edge, west to east), (north edge, west to east), south eave, ridge, top of the north slope under the
# clerestory, north eave, share of the width from the south edge to the ridge. Corners from OpenStreetMap.
WINGS = [
    # West wing, toward the west end.
    ([(-22.9, -34.4), (-5.2, -15.5)], [(-34.8, -22.6), (-15.4, -3.1)], 4.0, 9.0, 7.8, 6.0, 0.55),
    # West wing, the wider bay next to it.
    ([(-3.8, -17.3), (10.5, -5.6)], [(-16.4, -1.9), (-2.1, 9.8)], 4.0, 9.5, 8.3, 6.3, 0.55),
    # The entrance wing, in two pieces as it turns the corner.
    ([(8.9, -3.7), (14.0, -0.4)], [(-2.0, 12.9), (3.5, 16.8), (4.3, 18.8), (11.8, 22.6)], 4.0, 10.0, 8.8, 6.5, 0.55),
    ([(14.0, -0.4), (18.1, 1.2), (24.2, 3.1), (24.6, 0.8)], [(11.8, 22.6), (14.1, 21.3), (19.6, 22.7), (21.1, 21.7)],
     4.0, 10.0, 8.8, 6.5, 0.55),
    # The east wing, tallest.
    ([(24.6, 0.8), (50.0, 5.0)], [(21.1, 21.7), (46.4, 25.9)], 4.2, 11.5, 10.0, 7.0, 0.5),
]
# The newer piece on the east end: a low south slope, a step with the corten strip, a taller part falling north.
# Here the taller side is the north one: ridge 9.5 m on the north part, the south slope stops at 7.5 m.
ANNEX = ([(49.6, 7.5), (54.4, 8.0)], [(48.1, 16.7), (53.6, 17.6)], 4.5, 9.5, 7.5, 8.5, 0.45)
PORCH = [(14.3, -0.6), (16.7, -5.7), (20.5, -3.8), (18.1, 1.2)]

OUTLINE = [(49.6, 7.5), (54.4, 8.0), (53.6, 17.6), (48.1, 16.7), (47.9, 16.9), (46.4, 25.9), (21.1, 21.7),
           (19.6, 22.7), (14.1, 21.3), (11.8, 22.6), (4.3, 18.8), (3.7, 18.9), (2.5, 18.4), (3.0, 17.6), (3.5, 16.8),
           (-2.0, 12.9), (-2.1, 9.8), (-16.4, -1.9), (-15.4, -3.1), (-19.6, -7.1), (-19.8, -6.9), (-34.8, -22.6),
           (-22.9, -34.4), (-7.7, -18.4), (-7.9, -18.1), (-5.2, -15.5), (-3.8, -17.3), (10.5, -5.6), (8.9, -3.7),
           (13.9, -0.4), (14.1, -0.7), (14.3, -0.6), (16.7, -5.7), (18.8, -4.7), (20.5, -3.8), (18.1, 1.2),
           (18.6, 1.4), (18.4, 1.7), (24.2, 3.1), (24.6, 0.8), (50.0, 5.0)]


def lerp(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def bearing(a, b):
    return math.degrees(math.atan2(b[0] - a[0], b[1] - a[1])) % 360


def draw(h):
    s = h.site(0, LAT, LON)
    def ring(pts):
        return s.ring([(n, e) for e, n in pts])
    p = []

    def wing(south, north, eave_s, ridge, step, eave_n, f, south_high=True):
        rw, re = lerp(south[0], north[0], f), lerp(south[-1], north[-1], f)
        axis = bearing(rw, re)
        if south_high:
            hi_s, hi_n = ridge, step
        else:
            hi_s, hi_n = step, ridge
        # South slope: rises from the entrance-side eave to the ridge, falls toward the south side.
        p.append([[ring(south + [re, rw])], 0, hi_s, round(hi_s - eave_s, 2), 'skillion', round((axis + 90) % 360), 0])
        # North slope: from below the clerestory down to the north eave.
        p.append([[ring([rw, re] + north[::-1])], 0, hi_n, round(hi_n - eave_n, 2), 'skillion', round((axis + 270) % 360), 0])

    for w in WINGS:
        wing(*w)
    wing(*ANNEX, south_high=False)
    # The glass entrance porch, its gable running out from the door.
    p.append(h.part(ring(PORCH), 0, 4.0, 1.1, 'gabled'))

    o = ring(OUTLINE)
    # Its mark: the north side, the wings' roofs stepping up over their clerestory bands to the tall east wing.
    mark = ['........##.',
            '.....#.####',
            '..#.#######',
            '.##########',
            '###########',
            '#.#.#.#.###',
            '###########']
    # Seen from the north-east, from the fjord side, looking south-west at the north facade and the east end.
    return {'o': [o], 'p': p, 'v': 215, 'g': mark}
