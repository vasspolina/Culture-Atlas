"""Nordnorsk Kunstmuseum, Sjoegata 1, Tromsoe: the former Telegrafbygningen (post and telegraph office), architect
Soeren Wiese Opsahl, built 1915; police station from 1967; the museum moved in on 3 April 2002. The record is a
regional museum organisation with three venues (Tromsoe, Bodoe since 2025, Nordover in Longyearbyen); by the
organisation rule it is drawn as the building of its main venue and seat, which it occupies alone: a free-standing
block on Prostneset facing Roald Amundsens plass.

Sources: Norwegian Wikipedia "Nordnorsk Kunstmuseum" (address, architect, 1915, police use, 2002 move, coordinates
69.6481 N 18.9600 E, which fall on the building); OpenStreetMap outline (assets/buildings/<id>.json: one part, 16 m,
gambrel roof), kept as the plan with its two cut-off street corners and the slightly skewed east wall. Wikimedia
Commons photographs seen: "Nordnorsk Kunstmuseum januar 2018.jpg" (from the south-west at dusk),
"Nordnorsk Kunstmuseum Tromsoe.jpg" and "NordnorskKunstmuseum-Tromsoe.jpg" (from the south-east): a rendered block of
a tall ground floor and two upper floors under a mansard roof, steep lower slopes with a row of dormers and a low
hipped upper roof, two small square ventilator cupolas on the ridge, chamfered south-east and south-west corners,
nine bays on the long south front with the entrance under an arched gable near its east end, reached by granite
steps, about seven bays on the short sides.

Published: the plan (OSM outline, about 31 m by 20 m). Estimated from the photographs (storeys of 4 to 4.5 m):
walls to the cornice 13.5 m, the steep mansard slopes (drawn as two steps drawn in by 0.5 and 1.1 m) to
about 17 m, the low hipped upper roof to a ridge of 19.5 m, cupolas to 21.3 m, the granite stair block
1.1 m high.

`along` runs east-south-east (bearing 104.2) with the south front, from the record's pin; `out` runs square to it,
to the south-south-west, so the south front lies at out 7.1 and the back wall near out -13.
"""

PLAN = [(-21.1, -12.3), (-20.6, 4.6), (-18.2, 7.1), (8.2, 7.1), (10.6, 4.6), (8.1, -13.4)]

MID = (-5.25, -3.15)    # middle of the plan, along and out


def inset(d):
    """The plan drawn in by about d metres on every side (it is nearly a rectangle of 31 m by 20 m)."""
    return [(MID[0] + (a - MID[0]) * (1 - 2 * d / 31.7), MID[1] + (o - MID[1]) * (1 - 2 * d / 20.5)) for a, o in PLAN]


def draw(h):
    s = h.site(104.2)
    part = h.part
    body = s.ring(PLAN)
    p = [
        part(body, 0, 13.5),
        part(s.ring(inset(0.5)), 13.5, 15.3),                           # the steep lower slopes, in two steps
        part(s.ring(inset(1.1)), 15.3, 17.0),
        part(s.ring(inset(1.5)), 17.0, 19.5, 2.5, 'hipped'),            # the low upper roof
        part(s.box(-4.5, 2.5, 7.1, 9.6), 0, 1.1),                      # granite steps to the entrance
    ]
    for a in (-10.5, 0.0):                                              # the two ventilator cupolas on the ridge
        p.append(part(s.box(a - 0.6, a + 0.6, -3.6, -2.4), 19.2, 21.3, 0.8, 'pyramidal'))
    g = [
        '.....#.....',
        '..#######..',
        '.#.#.#.#.#.',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#.#.#.##.##',
        '###########',
    ]
    return {'o': [body], 'p': p, 'v': 20, 'g': g}
