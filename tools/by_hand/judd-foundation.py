"""Judd Foundation, the Print Building, 104 South Highland Avenue, Marfa, Texas (early 20th-century commercial block,
once a bank, a post office and the Crews Hotel; bought by Donald Judd in 1991; now the foundation's offices, conservation
studio and archives).

The record is the foundation, which keeps many buildings in Marfa (La Mansana de Chinati / The Block, the Architecture
Office, the Ranch Office and others). Its pin and address are the Print Building, and the pin falls inside it:
OpenStreetMap way 294564816, named "Judd Foundation", 104 South Highland Street. That building is drawn here.

Sources: OpenStreetMap way 294564816 (outline, no height), about 37 m along Highland by 31 m deep; the foundation's
photograph "PrintBuilding_00178" (juddfoundation.org), seen from the north-east: two storeys of white stucco, a rounded
north-east corner at Highland and El Paso Street, a bracketed cornice, and the parapet raised over the corner bay; the
Esri World Imagery aerial: a flat roof, the rounded corner in its shadow, and an inner court open to the sky on the west
half at first-floor roof level. Published: two storeys, the uses above. Estimated: every height (4.5 m a storey, cornice
at 9.5 m, corner parapet 1 m above it), the corner radius (5 m) and the court's size and place, from the aerial.

Frame: h.site(344) at the south-east corner of the mapped outline: `along` runs north up Highland Avenue, `out` runs
east into the street, so the building lies at out -30.7..0, along 0..36.9, in metres.
"""

import math

SE = (30.3099107, -104.0209869)
L, W, R = 36.9, 30.7, 5.0


def draw(h):
    s = h.site(344, *SE)
    def arc(r, t0, t1, step):   # the rounded corner, centre (L - R, -R); t = 0 on Highland, 90 on El Paso Street
        return [(L - R + r * math.sin(math.radians(t)), -R + r * math.cos(math.radians(t))) for t in range(t0, t1 + step, step)]
    ring = s.ring([(0, 0)] + arc(R, 0, 90, 10) + [(L, -W), (0, -W)])
    court = (12.0, 24.0, -28.0, -14.0)    # along0, along1, out0, out1
    parts = [
        h.part(s.box(court[0], court[1], court[2], court[3]), 0, 4.5),   # the open court, roofed at first-floor level
        h.part(s.box(0, court[0], -W, 0), 0, 9.5),           # two storeys, south range
        h.part(s.box(court[1], L - R, -W, 0), 0, 9.5),       # two storeys, north range
        h.part(s.ring(arc(R, 0, 90, 10) + [(L, -W), (L - R, -W)]), 0, 9.5),   # two storeys, rounded corner
        h.part(s.box(court[0], court[1], court[3], 0), 0, 9.5),      # two storeys, street range east of the court
        h.part(s.box(court[0], court[1], -W, court[2]), 0, 9.5),     # two storeys, thin west range closing the court
        # raised parapet over the rounded corner bay
        h.part(s.ring([(L - 8, 0)] + arc(R, 0, 90, 10) + [(L, -8), (L - 0.6, -8)] + arc(R - 0.6, 0, 90, 10)[::-1] + [(L - 8, -0.6)]), 9.5, 10.5),
    ]
    return {
        'o': [ring],
        'p': parts,
        'v': 210,
        'g': [
            '...........',
            '.....###...',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '...........',
        ],
    }
