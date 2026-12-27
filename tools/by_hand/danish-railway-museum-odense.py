"""Danmarks Jernbanemuseum (Danish Railway Museum), beside Odense station: the locomotive roundhouse of 1954, with its
21 tracks round a turntable, which the museum has used since 1975, and the halls built against its outer wall. The long
platform hall to the north-west ("Dronning Louis..." on OpenStreetMap), the sheds in the yard, the building south of the
turntable and the station are separate buildings and are not drawn.

Sources: OpenStreetMap way 37135323 ("Danmarks Jernbanemuseum"), whose plan is kept; Wikipedia and lex.dk for the dates
and the number of tracks; Esri World Imagery (from above: a dark curved roof with a row of gabled roof lights near its
inner edge, a big roof light on the east hall, the round brick chimney at the outer wall in the north-west).
Photographs: waymarking.com, three views north across the turntable (green doors between concrete posts, the roof
lights showing over the eaves, the chimney behind) and jernbanemuseet.dk, from the playground on the east side (the
outer wall, taller than the inner one, with a strip of windows at the top, and a low brick building beside it).

Measured: the plan only. No height is published or was found; the heights are estimates from the photographs, scaled by the
doors, the turntable (about 20 m across) and the low building's windows: 6.4 m at the doors, 8.3 m at the outer
wall, the chimney about 26 m, the east hall 8.5 m, the north blocks 5 and 6.5 m, the south-east building 4.8 m. The roof
of the ring is drawn as one even slope down to the turntable. The turntable is flat ground and is not drawn.

`along` runs north (bearing 0) and `out` east, from the turntable's centre (55.402609, 10.385778). The ring runs from
compass angle 264 (west) by north to 116 (south-east), between about 24 and 53 m from the centre.
"""
import math

# (compass angle from the centre, +360 past north; radius), read from the mapped outline.
OUTER = [(264, 54.0), (290, 53.8), (324, 53.7), (343, 53.3), (387, 52.4), (411, 52.0), (450, 51.7), (476.5, 51.8)]
INNER = [(264, 23.3), (299, 23.3), (331, 24.4), (369, 24.8), (397, 25.4), (441, 26.0), (476.5, 25.5)]
LIGHTS = [272.5, 282, 293, 304.5, 315.5, 325.5, 336, 346.5, 356.5, 367, 377, 387, 397, 407,     # the long row
          427, 436.5, 456.5, 465.5]                                                              # the two pairs in the east


def at(table, x):
    for (a, r), (b, q) in zip(table, table[1:]):
        if a <= x <= b:
            return r + (q - r) * (x - a) / (b - a)


def draw(h):
    s = h.site(0, 55.402609, 10.385778)
    part = h.part

    def pt(az, r):
        return (r * math.cos(math.radians(az)), r * math.sin(math.radians(az)))

    p = []
    # The ring: wedges, each with its roof falling to the turntable.
    n = 20
    edge = [264 + (476.5 - 264) * i / n for i in range(n + 1)]
    for a, b in zip(edge, edge[1:]):
        ring = s.ring([pt(a, at(INNER, a)), pt(b, at(INNER, b)), pt(b, at(OUTER, b)), pt(a, at(OUTER, a))])
        p.append([[ring], 0, 8.3, 1.9, 'skillion', round(((a + b) / 2 + 180) % 360, 1), 0])
    # The gabled roof lights near the inner edge.
    for az in LIGHTS:
        c, d = math.cos(math.radians(az)), math.sin(math.radians(az))
        ring = s.ring([(r * c - w * d, r * d + w * c) for r, w in ((30.3, -1.6), (36.8, -1.6), (36.8, 1.6), (30.3, 1.6))])
        p.append(part(ring, 6.6, 8.3, 1.2, 'gabled'))

    # The buildings against the outer wall, from the mapped outline (metres north and east of the pin, moved here).
    def q(*pts):
        return s.ring([(a + 32.4, e + 33.0) for a, e in pts])

    east = q((-18.4, 16.6), (-7.9, 45.3), (9.8, 38.6), (11.7, 35.1), (0.6, 7.2))
    p.append(part(east, 0, 8.5))
    p.append(part(q((-6.2, 18.5), (0.2, 36.0), (4.2, 34.5), (-2.2, 17.0)), 8.5, 9.7, 1.2, 'gabled'))
    p.append(part(q((14.4, -9.4), (28.1, -1.4), (33.8, -15.6), (26.2, -18.1), (18.5, -19.5)), 0, 6.5))
    p.append(part(q((19.5, -20.0), (26.2, -18.1), (28.6, -32.5), (28.8, -40.5), (27.0, -49.9), (18.7, -48.3), (20.5, -34.0)), 0, 5.0))
    south = q((-50.4, 18.2), (-51.2, 30.4), (-43.7, 30.9), (-32.7, 31.7), (-32.0, 18.7))
    p.append(part(south, 0, 3.6))
    p.append(part(south, 3.6, 4.8, 1.2, 'gabled'))
    # The old boiler-house chimney at the outer wall.
    p.append(part(s.circle(*pt(334.5, 55.3), 1.3, 16), 0, 14.0))
    p.append(part(s.circle(*pt(334.5, 55.3), 1.05, 16), 14.0, 26.0))
    o = [pt(a, at(INNER, a)) for a in edge] + [pt(476.5, 51.8), (-15.4, 49.6), (-15.4, 51.4), (-18.0, 51.2), (-18.8, 63.4), (-0.3, 64.7),
         (0.4, 51.7), (6.9, 51.3), (14.0, 49.6), (24.5, 78.3), (42.2, 71.6), (44.1, 68.1), (33.0, 40.2), (37.6, 35.8), (43.8, 28.9),
         (46.8, 23.6), (60.5, 31.6), (66.2, 17.4), (58.6, 14.9), (60.3, 7.2), (61.2, -7.5), (59.4, -16.9), (51.1, -15.3)]
    o += [pt(a, at(OUTER, a)) for a in (334, 324, 315, 306, 298, 290, 282, 273, 264)]
    return {
        'o': [s.ring(o)],
        'p': p,
        'v': 0,   # looking north across the turntable at the ring of doors, the chimney behind
        'g': [
            '..#........',
            '..#######..',
            '.#########.',
            '###.....###',
            '##..###..##',
            '##.#.#.#.##',
            '##.#####.##',
            '##.#.#.#.##',
            '##..###..##',
            '......##.##',
            '.......####',
        ],
    }
