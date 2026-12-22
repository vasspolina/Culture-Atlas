"""Papua New Guinea National Museum and Art Gallery, Waigani, Port Moresby.

Designed by the Australian architect Martin Fowler; built from 1975, opened 27 June 1977 (Wikipedia). Galleries of
off-form concrete and blockwork under one broad roof hung on draped steel cables (Architectus, who refurbished part of
it for the 2017 reopening). Sources: the OpenStreetMap way 'PNG National Museum and Art Gallery' (an irregular
hexagon about 70 m by 50 m), Esri World Imagery of the site (the hexagonal roof with a round court about 17 m across
at its middle, and a long narrow gabled entry structure beside the south-west side), Architectus's published floor
plan and section of the refurbished galleries, and the 2015 Wikimedia Commons photograph (the entry's tall pointed
gable, painted, behind a round stone wall).

The section shows the roof low at the outer wall (about 3 m over the gallery floor) and curving up to about 6 m over
the upper floor at the thick wall round the central court, so the roof is drawn as a tent of stepped hexagons rising
towards a concrete drum round the court. Every height is estimated from that section and the photograph: perimeter
3.5 m, drum 9.5 m, entry ridge 7 m, its pointed gable 12 m. Plan positions come from the mapped outline and the
imagery. The round court is drawn covered by the drum top (the imagery does not show whether it is open).

`along` runs south-south-east (bearing 152.7), parallel to the south-west side and the entry structure; `out` runs
to its right, towards the south-west, from the centre of the round court.
"""

OUTLINE = [[147.1898528, -9.4255167], [147.1900244, -9.4258469], [147.1903248, -9.4259569],
           [147.1904021, -9.4257283], [147.1902304, -9.4253388], [147.18993, -9.4252288]]


def draw(h):
    s = h.site(152.7, -9.425612, 147.190084)
    hexa = [s.of(p) for p in OUTLINE]
    parts = []

    # the roof: stepped hexagons, each scaled towards the court, rising in a concave curve
    s0 = 0.33
    steps = [1.0, 0.88, 0.77, 0.67, 0.58, 0.50, 0.43]
    for i, k in enumerate(steps):
        mid = (k + (steps[i + 1] if i + 1 < len(steps) else s0)) / 2
        t = (1 - mid) / (1 - s0)
        top = round(3.5 + 5.0 * t ** 1.6, 2)
        parts.append(h.part(s.ring([(a * k, o * k) for a, o in hexa]), 0, top))
    # the concrete drum round the central court
    parts.append(h.part(s.circle(0, 0, 8.4, 32), 0, 9.5))

    # the entry structure beside the south-west side: long, narrow, gabled, rising to a tall pointed gable at its
    # south-east end
    a0, o_ = s.of([147.189787, -9.4257091])
    a1, _ = s.of([147.1899301, -9.4259737])
    oc = o_ + 1.0
    parts.append(h.part(s.box(a0, a1 - 10, oc - 3.5, oc + 3.5), 0, 7, 4, 'gabled'))
    parts.append(h.part(s.box(a1 - 10, a1, oc - 4, oc + 4), 0, 12, 8.5, 'gabled'))

    entry = s.box(a0, a1, oc - 4, oc + 4)
    return {
        'o': [OUTLINE + [OUTLINE[0]], entry],
        'p': parts,
        'v': 62,
        'g': [
            '.#.........',
            '.##........',
            '.###.......',
            '.###.......',
            '.###...###.',
            '.###.#####.',
            '.##########',
            '###########',
        ],
    }
