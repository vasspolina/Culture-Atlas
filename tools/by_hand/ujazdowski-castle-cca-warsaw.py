"""Ujazdowski Castle (Zamek Ujazdowski), Warsaw: the Centre for Contemporary Art, Jazdów 2.

The castle of King Sigismund III Vasa, built c. 1620-1637 (Matteo Castelli and others), remodelled under Augustus II and
by Stanisław Zawadzki, burnt in 1939, its ruin pulled down in 1953 and rebuilt in 1975-1993 to the 17th-century form.
Four two-storey wings round a courtyard (now roofed at eave height), hexagonal corner towers of three storeys under
bell-shaped copper helmets with open lanterns, a tall hipped copper roof all round, and on the east, over the Agrykola
escarpment, a central projection whose roof rises above the rest.

Sources: OpenStreetMap, building relation 19884819 (outline way 28363553, 'Zamek Ujazdowski', and its parts: the wing
body relation 19884821, the skillion roof faces of each wing, the east projection, the courtyard roof, the four towers
and lanterns), whose plan is taken here as it is; Wikimedia Commons photographs: a drone view of the west entrance
front (2023) and the east front from the Agrykola stairs (2017). The plan is mapped (about 52 m by 53 m over the wings,
62 m over the towers). No heights are published; OSM's (eaves 8.75 m, ridge 15 m, tower helmets to 17.5 m, lanterns
to 20.5 m) are low against the photographs, where two tall palace storeys stand under a roof about as high again.
Estimated from the photographs, scaled by the 53 m between the tower centres: wing eaves 10.5 m, ridge 17 m, the east
projection's ridge 19 m, tower walls 14.5 m, helmets to 21 m, lanterns to 23 m with caps to 24.2 m. Heights are above
the forecourt on the west; the east front stands on a lower terrace above the escarpment.

The frame is at the courtyard, bearing 90: `along` runs east (x), `out` runs south; the rings below are kept as
(x east, y north) in metres and turned with xy(). The camera looks east (v = 90) at the west entrance front.
"""

LAT, LON = 52.2195, 21.0307

BODY = [(-24.6, -23.4), (-21.6, -23.5), (-19.3, -23.6), (-11.1, -23.9), (-7.7, -24.1), (5.8, -24.6), (13.3, -24.9),
        (20.1, -25.2), (23.1, -25.3), (26.5, -25.4), (26.5, -22.7), (26.9, -11.9), (32.5, -12.1), (32.8, -3.1),
        (33.0, 0.3), (33.1, 3.9), (33.5, 12.7), (27.7, 12.8), (28.1, 23.6), (28.2, 26.4), (24.8, 26.5), (10.6, 27.1),
        (-2.5, 27.6), (-19.9, 28.2), (-22.7, 28.4), (-22.8, 25.5), (-23.1, 17.3), (-23.3, 13.0), (-23.7, 2.6),
        (-24.0, -7.5), (-24.5, -20.3)]

OUTLINE = [(-24.5, -20.3), (-27.6, -21.1), (-28.6, -24.6), (-26.0, -27.3), (-22.4, -26.4), (-21.6, -23.5),
           (-19.3, -23.6), (-11.1, -23.9), (-7.7, -24.1), (5.8, -24.6), (13.3, -24.9), (20.1, -25.2), (23.1, -25.3),
           (23.8, -28.6), (27.3, -29.6), (30.0, -27.0), (29.0, -23.4), (26.5, -22.7), (26.9, -11.9), (32.5, -12.1),
           (32.8, -3.1), (33.0, 0.3), (33.1, 3.9), (33.5, 12.7), (27.7, 12.8), (28.1, 23.6), (31.1, 24.4),
           (32.1, 27.9), (29.5, 30.6), (25.9, 29.7), (24.8, 26.5), (10.6, 27.1), (-2.5, 27.6), (-19.9, 28.2),
           (-20.6, 31.2), (-23.9, 32.3), (-26.6, 29.8), (-25.8, 26.4), (-22.8, 25.5), (-23.1, 17.3), (-23.3, 13.0),
           (-23.7, 2.6), (-24.0, -7.5)]

# roof faces of the wings, as OSM maps them: ring, compass bearing the face falls toward
ROOF = [
    ([(-22.7, 28.4), (-14.9, 19.4), (-16.5, -15.5), (-24.6, -23.4), (-24.5, -20.3), (-24.0, -7.5), (-23.7, 2.6),
      (-23.3, 13.0), (-23.1, 17.3), (-22.8, 25.5)], 272),                                   # west wing, outer
    ([(-14.9, 19.4), (-16.5, -15.5), (-8.6, -7.8), (-7.8, -7.0), (-7.4, 1.9), (-7.0, 10.4)], 92),   # west, inner
    ([(21.2, -17.2), (-16.5, -15.5), (-24.6, -23.4), (-19.3, -23.6), (-7.7, -24.1), (5.8, -24.6), (13.3, -24.9),
      (20.1, -25.2), (23.1, -25.3), (26.5, -25.4)], 182),                                   # south wing, outer
    ([(15.5, -8.0), (21.2, -17.2), (-16.5, -15.5), (-8.6, -7.8), (-7.8, -7.0)], 2),        # south, inner
    ([(-14.9, 19.4), (22.2, 17.9), (28.2, 26.4), (24.8, 26.5), (10.6, 27.1), (-2.5, 27.6), (-19.9, 28.2),
      (-22.7, 28.4)], 2),                                                                     # north wing, outer
    ([(22.2, 17.9), (16.2, 9.3), (-7.0, 10.4), (-14.9, 19.4)], 182),                        # north, inner
    ([(28.2, 26.4), (28.1, 23.6), (27.7, 12.8), (26.9, -11.9), (26.5, -22.7), (26.5, -25.4), (21.2, -17.2),
      (21.5, -7.5), (22.0, 8.6), (22.2, 17.9)], 92),                                         # east wing, outer
    ([(22.2, 17.9), (16.2, 9.3), (15.8, 1.0), (15.5, -8.0), (21.2, -17.2), (21.5, -7.5), (22.0, 8.6)], 272),  # east, inner
]
# the east projection's higher hipped roof
PROJ = [
    ([(33.5, 12.7), (33.1, 3.9), (33.0, 0.3), (32.8, -3.1), (32.5, -12.1), (22.9, -6.5), (23.4, 7.5)], 92, 8.5),
    ([(32.5, -12.1), (26.9, -11.9), (21.5, -7.5), (22.9, -6.5)], 181, 8.5),
    ([(23.4, 7.5), (22.0, 8.6), (27.7, 12.8), (33.5, 12.7)], 1, 8.5),
    ([(23.4, 7.5), (22.0, 8.6), (21.5, -7.5), (22.9, -6.5)], 272, 2.0),
]
COURT = [(-7.8, -7.0), (-7.4, 1.9), (-7.0, 10.4), (16.2, 9.3), (15.8, 1.0), (15.5, -8.0)]
TOWERS = [
    [(-21.4, -22.9), (-24.0, -20.2), (-27.6, -21.1), (-28.6, -24.6), (-26.0, -27.3), (-22.4, -26.4), (-21.6, -23.5)],
    [(23.0, -24.9), (25.5, -22.4), (29.0, -23.4), (30.0, -27.0), (27.3, -29.6), (23.8, -28.6), (23.1, -25.3)],
    [(27.4, 23.5), (31.1, 24.4), (32.1, 27.9), (29.5, 30.6), (25.9, 29.7), (24.8, 26.5), (24.7, 26.3)],
    [(-22.4, 25.3), (-19.8, 27.8), (-20.6, 31.2), (-23.9, 32.3), (-26.6, 29.8), (-25.8, 26.4), (-22.8, 25.5)],
]
LANTERNS = [
    [(-23.8, -23.4), (-24.1, -24.7), (-25.4, -25.0), (-26.3, -24.1), (-25.9, -22.8), (-24.6, -22.5)],
    [(27.3, -25.1), (27.7, -26.3), (26.7, -27.2), (25.5, -26.9), (25.2, -25.6), (26.1, -24.8)],
    [(27.1, 26.8), (27.6, 28.0), (28.8, 28.3), (29.7, 27.4), (29.4, 26.1), (28.1, 25.8)],
    [(-22.3, 29.6), (-22.0, 28.5), (-22.9, 27.6), (-24.1, 28.0), (-24.3, 29.2), (-23.4, 30.0)],
]

EAVE, RIDGE, PROJ_RIDGE = 10.5, 17.0, 19.0
TOWER, HELMET, LANTERN, CAP = 14.5, 21.0, 23.0, 24.2


def draw(h):
    s = h.site(90, LAT, LON)

    def xy(pts):
        return s.ring([(x, -y) for x, y in pts])

    p = [h.part(xy(BODY), 0, EAVE)]
    for ring, falls in ROOF:
        p.append([[xy(ring)], EAVE, RIDGE, RIDGE - EAVE, 'skillion', falls, 0])
    for ring, falls, rise in PROJ:
        p.append([[xy(ring)], EAVE, PROJ_RIDGE, rise, 'skillion', falls, 0])
    p.append(h.part(xy(COURT), EAVE, EAVE + 0.8, 0.8, 'gabled'))          # the courtyard roof, glass and membrane
    for ring in TOWERS:
        p.append(h.part(xy(ring), 0, HELMET, HELMET - TOWER, 'dome'))      # tower under its bell helmet
    for ring in LANTERNS:
        p.append(h.part(xy(ring), HELMET - 0.6, LANTERN))                  # open lantern
        p.append(h.part(xy(ring), LANTERN, CAP, CAP - LANTERN, 'dome'))    # its cap
    return {
        'o': [xy(OUTLINE)],
        'p': p,
        'v': 90,
        'g': [
            '.#.......#.',
            '###.....###',
            '###.###.###',
            '.#.#####.#.',
            '.#########.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
        ],
    }
