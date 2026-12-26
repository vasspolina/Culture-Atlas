"""Palais des Papes, Avignon: the Palais Vieux of Benedict XII (Pierre Poisson, 1335-1342) round its cloister in the north,
and the Palais Neuf of Clement VI (Jean de Louvres, 1342-1352) round the Cour d'Honneur in the south.

Sources: the outline of the palace in OpenStreetMap (relation 1253164, one flat block with four courts, no heights); the
national laser survey of France (IGN LiDAR HD, surface model at 0.5 m), from which every wall line inside the block and
every height below is measured, except where stated; IGN aerial photography; a photograph of the west front from the place
du Palais, a photograph of the palace's own model of itself, and a plan and a bird's-eye drawing (Wikimedia Commons).

The ground is not level: the square lies at about 28 to 29 m, the cloister at 41 m, the gardens on the east at 27 m. The
map is flat, so all heights are given above the square at the foot of the great west front (28 m), and the roofs keep their
true heights to one another. Measured: Tour de la Campane 56 m, Trouillas tower 48.6 m (its turret 51), Tour des Anges
47 m, Tour Saint-Laurent 44 m, the Grande Audience and chapel 39 m, the Tinel wing 36 m, the west wing 30 m.
Estimated: the two spired turrets over the Champeaux gate, too thin for the survey (41 m, from the photograph) and the height
of the parapets above the roofs behind them.
The seating put up in the Cour d'Honneur for the festival is left out.

`along` runs east from the pin and `out` runs south; the corners below are written (east, north) and turned by R().
"""


def draw(h):
    s = h.site(90)
    p = []

    def R(pts):
        return s.ring([(e, -n) for e, n in pts])

    def add(pts, top, roof=0, shape='', base=0):
        p.append(h.part(R(pts), base, top, roof, shape))

    # Palais Vieux. The Campane tower at the north-west corner, its battlements standing out on corbels.
    add([(-14, 58.6), (0.5, 57.4), (-0.5, 47.0), (-15, 48.2)], 51)
    add([(-15, 59.4), (1.6, 58.2), (0.4, 46.2), (-16, 47.4)], 55.2, base=51)
    add([(-12.6, 57), (-0.8, 56), (-1.6, 48.8), (-13.4, 49.6)], 57, 1.4, 'pyramidal', base=55.2)
    # The Familiars' wing on the west, the Conclave wing on the south, the chapel of Benedict XII on the north.
    add([(-15, 48.2), (-2.2, 47.0), (-3.0, 18.5), (-18.4, 19.0)], 37.0, 2.6, 'gabled')
    add([(-18.4, 19.0), (-3.0, 18.5), (27.5, 12.0), (20.5, -1.5), (-19.3, 7.5)], 35.6)
    add([(1.0, 57.6), (43.6, 57.2), (43.6, 47.6), (0.4, 47.6)], 36.8, 2.8, 'gabled')
    add([(-7.0, 23.0), (-3.4, 23.0), (-3.8, 18.6), (-7.4, 18.6)], 43.5, base=35)
    # The Tinel wing on the east.
    add([(43.6, 47.6), (48.5, 53.0), (59.6, 50.0), (54.7, 34.6), (29.6, -6.8), (20.0, -4.0)], 35.8)
    # The galleries of the cloister.
    add([(0.4, 47.6), (43.6, 47.6), (33.9, 36.6), (4.7, 38.9)], 24.5)
    add([(-2.2, 47.6), (4.7, 47.6), (4.7, 38.9), (2.8, 20.9), (-3.0, 18.5)], 24.5)
    add([(-3.0, 18.5), (2.8, 20.9), (22.7, 16.2), (27.5, 12.0)], 24.0)
    add([(27.5, 12.0), (22.7, 16.2), (33.9, 36.6), (43.6, 47.6)], 24.8)
    # The Trouillas tower in the north-east, with its turret, and the lower Latrines tower beside it.
    add([(55.2, 58.1), (58.9, 69.4), (77.0, 65.5), (71.0, 48.4), (53.5, 53.0)], 48.6)
    add([(53.8, 56.6), (59.8, 55.2), (58.6, 51.2), (52.6, 52.4)], 51.2, base=48.6)
    add([(43.6, 58.6), (55.2, 58.1), (53.5, 53.0), (43.6, 52.0)], 27.0)
    add([(58.5, 50.5), (70.6, 47.6), (68.6, 41.5), (57.0, 43.5)], 35.5)
    add([(57.0, 43.5), (68.6, 41.5), (65.0, 32.8), (54.7, 34.6)], 31.0)
    # The kitchen tower on the garden side.
    add([(37.9, 5.2), (44.6, 1.3), (49.4, 9.8), (42.6, 13.8)], 37.2)

    # Palais Neuf. The papal apartments, then the Tour des Anges with its slate roof, and the wardrobe tower south of it.
    add([(20.0, -4.0), (29.6, -6.8), (23.7, -19.4), (26.5, -25.9), (10.0, -26.5)], 30.4, 1.6)
    add([(8.8, -27.6), (25.6, -30.5), (21.8, -46.4), (5.6, -42.4)], 43.6)
    add([(8.0, -26.8), (26.6, -29.9), (22.6, -47.2), (4.8, -43.0)], 45.0, base=42.4)
    add([(10.6, -30.6), (22.8, -32.6), (20.0, -43.6), (8.0, -40.8)], 48.4, 4.4, 'pyramidal', base=44.0)
    add([(5.6, -42.4), (16.6, -45.0), (14.4, -53.0), (3.5, -54.0)], 37.0)
    add([(-0.8, -46.0), (5.2, -44.0), (3.5, -54.6), (-0.4, -56.5)], 28.4)
    # The south wing: the Grande Audience under the great chapel, the buttressed west end on the square, Saint-Laurent behind.
    add([(-58.8, -43.6), (-38.5, -38.4), (-0.8, -46.0), (-3.6, -72.2), (-35.7, -69.4), (-63.5, -63.1)], 37.0)
    add([(-57.4, -44.6), (-1.8, -47.4), (-4.2, -71.0), (-62.0, -62.4)], 39.6, 2.6, 'gabled', base=37.0)
    add([(-26.6, -70.6), (-3.8, -73.3), (-7.3, -87.2), (-26.6, -82.4)], 44.6)
    # The Gache tower at the south end of the west front.
    add([(-51.2, -29.6), (-37.0, -31.6), (-40.6, -45.0), (-57.3, -43.6), (-55.0, -33.6)], 38.0)
    add([(-51.2, -29.6), (-37.0, -31.6), (-40.6, -45.0), (-54.6, -43.6)], 40.0, 2.0, 'gabled', base=38.0)
    # The west wing over the Champeaux gate, with the arcaded gallery along its foot.
    add([(-45.0, 6.0), (-29.0, 3.0), (-38.0, -33.0), (-51.4, -30.0)], 30.2)
    add([(-48.6, 2.8), (-44.0, 2.0), (-50.6, -30.0), (-53.6, -33.7)], 18.0)
    for e, n in ((-46.6, -5.6), (-48.0, -11.6)):
        p.append(h.part(s.circle(e, -n, 1.8, 8), 15.5, 33.5))
        p.append(h.part(s.circle(e, -n, 1.9, 8), 33.5, 41.0, 7.5, 'cone'))
    # The corner tower at the north end of the front, its round turret on corbels, and the lower wing behind the gate.
    add([(-47.4, 15.5), (-30.6, 11.4), (-32.6, 3.2), (-49.4, 5.2)], 28.0)
    p.append(h.part(s.circle(-47.2, -13.8, 2.6, 12), 13.0, 31.0))
    add([(-30.6, 11.4), (-19.3, 9.2), (-20.6, 1.0), (-29.0, 2.6)], 33.4)
    add([(-23.4, 7.8), (-17.4, 6.6), (-18.6, 0.6), (-24.6, 1.8)], 37.6)
    # The rampart closing the small garden on the south-east.
    add([(14.4, -51.8), (21.6, -51.8), (44.6, -47.8), (46.4, -50.6), (23.3, -54.5), (14.6, -54.8)], 9.4)

    outer = h.part(R([(48.5, -45.5), (47.6, -47.4), (46.4, -50.6), (23.3, -54.5), (3.5, -55.1), (-0.4, -56.5), (-3.8, -73.3),
                      (-7.3, -87.2), (-23.4, -83.6), (-27.3, -78.3), (-29.8, -72.9), (-35.7, -70.0), (-63.5, -63.1),
                      (-58.6, -43.4), (-53.7, -33.7), (-45.0, 2.0), (-49.4, 5.7), (-47.0, 15.5), (-19.3, 9.7), (-13.7, 59.4),
                      (3.0, 57.5), (55.2, 58.1), (58.9, 69.4), (77.0, 65.5), (65.0, 32.8), (54.7, 34.6), (49.4, 9.8),
                      (44.6, 1.3), (37.9, 5.2), (30.4, -7.7), (23.7, -19.4), (26.5, -25.9), (21.6, -46.4), (21.6, -52.1)]), 0, 1)[0][0]
    # Its mark: the front on the square. The Campane tower on the left, the two spired turrets over the gate, the tall
    # buttressed end of the chapel on the right.
    mark = ['#.#........',
            '###........',
            '###..#.#...',
            '.#...#.#.##',
            '.#...#.####',
            '.##########',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '#######.###',
            '#######.###']
    # From the place du Palais, looking east at the great front.
    return {'o': [outer], 'p': p, 'v': 78, 'g': mark}
