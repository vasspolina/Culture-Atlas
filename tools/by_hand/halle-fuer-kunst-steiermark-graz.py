"""HALLE FÜR KUNST Steiermark, Graz: the Künstlerhaus in the Stadtpark, Burgring 2.

Robert Haueisen, built 1951, opened 1952 as a free-standing exhibition pavilion; renovated 2010 to 2013 by Bramberger
Architects with the Bundesdenkmalamt. A tall top-lit hall runs north-west from a lower foyer on the Burgring side to a
lower semicircular apse; a lower top-lit graphics room (Grafikraum) runs along the hall's north-east side. The foyer's
glazed front, with its gently curved parapet, faces south-east over a broad flight of steps.

Sources: the OpenStreetMap outline (way 29714953, named Halle für Kunst Steiermark, old name Künstlerhaus); the
basemap.at orthophoto, which shows the hall roof with its long glass lantern, the apse with its own skylight, the
narrow skylit wing to the north-east, and the paved foyer roof; Bramberger Architects' ground plan, longitudinal section
(foyer, hall, apse) and section along the Grafikraum, as published on baunetzwissen.de; Wikimedia Commons photographs
of the front (2005, 2010).
Published: the hall is 6.30 m high inside (baunetzwissen). Plan sizes come from the mapped outline (hall 23.8 by
15.3 m, foyer 6 by 10.6 m, apse 11.9 m across, wing 4.9 m wide), which the orthophoto and the plan's proportions
confirm. Heights are scaled from the sections against the 6.30 m hall: parapet about 9.5 m, lantern 11 m, foyer 7.7 m
at the crown of its curved front, apse 7.7 m, wing 6.4 m; these and the depth of the front steps are estimates.

`along` runs north-west (bearing 322) up the hall from the foyer to the apse, 0 near the hall's middle; `out` runs
square to it, to the north-east (positive, the Grafikraum side).
"""
import math


def draw(h):
    s = h.site(322)
    P = h.part
    parts = []

    # The hall, flat-roofed behind a parapet, with the long glass lantern on top.
    parts.append(P(s.box(-9, 14.8, -10, 5.3), 0, 9.5))
    parts.append(P(s.box(-2.8, 12.0, -7.2, 2.5), 9.5, 11.0))

    # The foyer, lower, its glazed front crowned by a shallow segmental parapet (five strips across).
    o0, o1, mid = -8.3, 2.3, -3.0
    R, crown = 28.3, 7.7
    w = (o1 - o0) / 5
    for i in range(5):
        a, b = o0 + i * w, o0 + (i + 1) * w
        x = (a + b) / 2 - mid
        parts.append(P(s.box(-15, -9, a, b), 0, round(crown - (R - math.sqrt(R * R - x * x)), 2)))

    # The broad flight of steps up to the foyer, between low cheek walls.
    parts.append(P(s.box(-19, -15, -7.4, 1.4), 0, 0.9))

    # The apse at the north-west end: a short neck and a half circle, with its own fan-shaped skylight.
    c_a, c_o, r = 16.3, -2.35, 5.95
    half = [(c_a + r * math.cos(math.radians(t)), c_o + r * math.sin(math.radians(t))) for t in range(-90, 91, 10)]
    parts.append(P(s.ring([(14.6, c_o - r)] + half + [(14.6, c_o + r)]), 0, 7.7))
    sky = [(c_a + 4.2 * math.cos(math.radians(t)), c_o + 4.2 * math.sin(math.radians(t))) for t in range(-90, 91, 15)]
    parts.append(P(s.ring([(14.8, c_o - 4.2)] + sky + [(14.8, c_o + 4.2)]), 7.7, 8.4))

    # The Grafikraum along the north-east side, lower, with its long skylight.
    parts.append(P(s.box(-7.8, 11.5, 5.3, 10.2), 0, 6.4))
    parts.append(P(s.box(-6.2, 10.0, 6.0, 9.5), 6.4, 7.4))

    ring = [(-15, -8.3), (-9, -8.3), (-9, -10), (14.8, -10), (14.8, c_o - r), (c_a, c_o - r)] + half[1:-1] + [
        (c_a, c_o + r), (14.8, c_o + r), (14.8, 5.3), (11.5, 5.3), (11.5, 10.2), (-7.8, 10.2), (-7.8, 5.3),
        (-9, 5.3), (-9, 2.3), (-15, 2.3)]

    return {
        'o': [s.ring(ring)],
        'p': parts,
        'v': 322,
        'g': [
            '...#####...',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.##',
            '.#.#...#.##',
            '.#.#...#.##',
            '###########',
            '###########',
        ],
    }
