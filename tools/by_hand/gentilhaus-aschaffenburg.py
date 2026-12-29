"""Gentilhaus, Gruenewaldstrasse 20, Aschaffenburg: the house the manufacturer and collector Anton Gentil built for his
collection in 1923-24 and gave to the town in 1949.

One very steep roof with its gable to the street, a half-timbered upper floor under a lean-to roof, an open gallery at
the south corner, a round stone turret with a cone at the north corner, and a gabled wing on the south side.

Measured: Bavaria's open LoD2 building model (DEBY_LOD2_197123), heights above its ground at 139.6 m: ridge 18 m,
turret 14.9 m, south wing 9.4 and 14.2 m, eaves about 8.2 m; the lean-to roof and the gallery edge from the state's 20 cm
surface model. The OpenStreetMap outline lies about 1 m off the model at the turret; the model is followed.
Estimated, from photographs: the level and depth of the gallery, the ground-floor walls set back under the upper floor,
the two long dormers on the north slope (trees hide them from the air) and the low porch at the north-west corner.
Left out: chimneys, reliefs, timber pattern, and the separate L-shaped outbuilding behind the house.
Seen: street gable, street gable with north side, rear gable with either side (museen-in-bayern.de, whichmuseum.com).

Frame: h.site(341, 49.9753, 9.15994): `along` runs north-north-west along the street, `out` east-north-east to the street.
"""


def draw(h):
    s = h.site(341, 49.9753, 9.15994)
    b = s.box
    N, S, E, W = 341, 161, 71, 251

    def slope(ring, base, top, roof, way):
        return [[ring], base, top, roof, 'skillion', way, 0]

    P = [h.part(b(0, 7.8, -9.8, 4.9), 0, 4),                        # ground floor
         h.part(b(-1.8, 0, -9.8, -.6), 0, 4),
         h.part(b(-1.8, 8.2, -9.8, 3.7), 4, 8.2),                   # upper floor
         h.part(b(1.2, 8.2, 3.7, 5.7), 4, 7.6),
         h.part(b(-3.4, 1.2, 3.7, 5.7), 4, 5.2),                    # open gallery at the corner
         h.part(b(-3.4, -1.8, -.6, 3.7), 4, 5.2),
         slope(b(-1.8, 2.9, -9.9, 4.6), 8.2, 18, 9.4, S),           # the great roof
         slope(b(2.9, 8.2, -9.9, 4.6), 8.2, 18, 9.8, N),
         slope(b(-3.7, 7, 4.4, 6.4), 7.1, 8.9, 1.6, E),             # lean-to roofs over gallery and front
         slope(b(-3.7, -1.8, -.6, 4.4), 7.1, 8.7, 1.4, S),
         slope(b(3.9, 5.8, -8.4, 1.8), 12, 15.2, .9, N),            # long dormers
         slope(b(5.2, 7.6, -8.4, 1.8), 9, 12.6, 1.1, N),
         h.part(b(-5.3, -1.8, -5.8, -.6), 0, 9.4),                  # south wing
         h.part(b(-5.3, 1.2, -5.8, -.6), 9.4, 14.2, 4.8, 'half-hipped'),
         h.part(s.circle(7.6, 5.1, 1.75, 20), 0, 8.4),              # turret
         h.part(s.circle(7.6, 5.1, 2.05, 24), 8.3, 14.9, 6.6, 'cone'),
         h.part(s.ring([(1.3, -9.8), (2, -10.6), (4.2, -10.6), (4.8, -9.8)]), 0, 8),       # bay on the rear gable
         h.part(b(7.8, 9.5, -10.1, -7.8), 0, 4.1, 1.2, 'hipped')]   # porch
    for a, o in ((-3.25, 5.55), (-1.7, 5.55), (-.2, 5.55), (-3.25, 3.6), (-3.25, 1.6), (-3.25, -.4)):
        P.append(h.part(b(a - .12, a + .12, o - .12, o + .12), 0 if a < -3 else 5.2, 7.3))
    return {'o': [s.ring([(-3.4, 5.7), (-3.4, -.6), (-5.3, -.6), (-5.3, -5.8), (-1.8, -5.8), (-1.8, -9.8), (1.3, -9.8), (2, -10.6),
                          (4.2, -10.6), (4.8, -9.8), (7.8, -10.1), (9.5, -10.1), (9.5, -7.8), (8.2, -7.8), (8.2, 3.4), (9.3, 4.6),
                          (9.2, 5.9), (8.1, 6.8), (6.8, 6.7), (6, 5.7)])],
            'p': P, 'v': 238,
            'g': ['....#......',
                  '....#......',
                  '...###.....',
                  '...###..#..',
                  '..#####.#..',
                  '..#.#.####.',
                  '.#########.',
                  '#########.#',
                  '#.#.#######',
                  '#########.#',
                  '..#.#######']}
