"""Fundacion MAPFRE, Sala Recoletos, Madrid: the Palacio de la Duquesa de Medina de las Torres, Paseo de Recoletos 23
(Agustin Ortiz de Villajos, 1881 to 1884; the two corner towers added in 1910; reworked by Enrique Simonet Castro,
1932 to 1940, and for the Fundacion by Enrique de Leon Garcia and Inigo Ortiz Diez de Tortosa, 1990 to 1995).

OpenStreetMap maps the palace (relation 4742249, named for the Fundacion's exhibition hall, wikidata Q9054589) as one
outline with a light well and no heights. Spanish Wikipedia gives a semi-basement and four floors, a central body
between two corner bodies, and the towers on those corners. The photographs (Wikimedia Commons, Palacio de la Duquesa
de Medina de las Torres (Madrid) 01, 02 and 04: the Recoletos front seen across the boulevard's lawn, the north corner
tower from below, the garden gate) show a brick and stone block under a balustrade, with a square tower at each end of
the Recoletos front, a storey higher, under a slate dome. Commons file 03 in the same series is the Palacio de
Elduayen next door (Recoletos 25), not this building. All heights are estimates, scaled from photograph 01 against
the 28 m front: balustrade 22.5 m, tower walls 26 m, domes to 30 m. The rear range on the outline (out 28 to 47),
seen only from above (Esri imagery), is given an estimated 17 m; the glazed porch on the north side, 9 m.

The outline is OpenStreetMap's, kept as it is. `along` runs south-south-west down the Recoletos front, from the north
corner (along 0) to the Calle del Almirante corner (along 28); `out` runs west-north-west into the block, from the
Recoletos front (out 0). The Almirante side runs aslant, to the south-west corner at along 36.5, out 24.8.
"""


def draw(h):
    s = h.site(200.3, 40.4227475, -3.692085)
    part = h.part

    def ring(pts):
        return s.ring(pts)

    # The palace: everything between Recoletos and the rear range, with its light well left open.
    palace = ring([(0.1, 12.9), (0.0, 0.0), (12.1, -0.1), (28.0, -0.1), (36.5, 24.8), (21.2, 26.9), (20.6, 22.2),
                   (17.3, 22.6), (17.9, 27.3), (15.2, 27.7), (9.4, 28.9), (7.4, 30.4), (0.4, 30.4), (0.2, 17.6)])
    well = ring([(12.6, 11.5), (12.6, 12.9), (13.7, 13.8), (16.4, 13.8), (17.5, 12.9), (17.6, 11.3), (19.7, 11.3),
                 (21.9, 17.6), (11.3, 19.1), (11.2, 11.5)])
    # The rear range, round the court behind the palace, with a round stair turret on its north side.
    turret = [(-10.2, 33.8), (-10.9, 34.0), (-11.3, 34.1), (-12.0, 34.0), (-12.4, 33.7), (-12.9, 33.3), (-13.1, 32.6),
              (-13.0, 31.9), (-12.7, 31.3), (-12.3, 30.8), (-11.7, 30.7), (-11.1, 30.6)]
    rear = ring([(9.4, 28.9), (10.0, 37.0), (16.0, 36.7), (16.2, 41.1), (16.5, 43.5), (13.0, 43.7), (13.3, 47.0),
                 (0.2, 47.6), (0.0, 44.4), (-3.7, 44.6), (-3.9, 40.6), (-9.8, 40.8)] + turret +
                [(-11.2, 24.1), (-7.4, 23.8), (-7.3, 25.8), (-5.8, 27.5), (-3.5, 27.6), (-3.4, 30.8), (-4.4, 30.8),
                 (-4.1, 37.6), (7.8, 37.0), (7.4, 30.4)])
    porch = s.box(-3.2, 0.1, 13.0, 17.8)

    p = [[[palace, well], 0, 22.5, 0, '', None, 0],
         part(rear, 0, 17.0),
         part(porch, 0, 9.0)]

    # The two corner towers on the Recoletos front, a storey above the balustrade, each under a slate dome.
    north = [(0.0, 0.0), (8.0, 0.0), (8.0, 8.0), (0.0, 8.0)]
    south = [(20.2, 0.0), (28.0, 0.0), (30.7, 8.0), (22.9, 8.0)]
    for t in (north, south):
        p.append(part(ring(t), 22.5, 26.0))
        ca = sum(a for a, _ in t) / 4
        co = sum(o for _, o in t) / 4
        p.append(part(ring([(ca + (a - ca) * 0.9, co + (o - co) * 0.9) for a, o in t]), 26.0, 30.0, 4.0, 'dome'))
        p.append(part(s.box(ca - 0.8, ca + 0.8, co - 0.8, co + 0.8), 29.6, 30.6))

    o = [ring([(0.0, 0.0), (12.1, -0.1), (28.0, -0.1), (36.5, 24.8), (21.2, 26.9), (20.6, 22.2), (17.3, 22.6),
               (17.9, 27.3), (15.2, 27.7), (9.4, 28.9), (10.0, 37.0), (16.0, 36.7), (16.2, 41.1), (16.5, 43.5),
               (13.0, 43.7), (13.3, 47.0), (0.2, 47.6), (0.0, 44.4), (-3.7, 44.6), (-3.9, 40.6), (-9.8, 40.8)] +
              turret +
              [(-11.2, 24.1), (-7.4, 23.8), (-7.3, 25.8), (-5.8, 27.5), (-3.5, 27.6), (-3.4, 30.8), (-4.4, 30.8),
               (-4.1, 37.6), (7.8, 37.0), (7.4, 30.4), (0.4, 30.4), (0.2, 17.6), (-3.1, 17.8), (-3.2, 13.0),
               (0.1, 12.9)])]

    # Its mark: the Recoletos front between its two domed towers.
    mark = ['..#.....#..',
            '.###...###.',
            '.###...###.',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Paseo de Recoletos, looking west-north-west at the front.
    return {'o': o, 'p': p, 'v': 290, 'g': mark}
