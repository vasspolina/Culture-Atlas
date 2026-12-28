"""Museu d'Art de Girona, Pujada de la Catedral 12: the old bishop's palace (Palau Episcopal) beside the cathedral, built up from
the 10th century and expanded in the 16th; the art museum opened in it from 1979.

On the Placa dels Apostols stands the tall west tower block, with a row of small windows under its low hipped roof. The entrance is a deep
archway in the short link between the tower and the south wing. Lower tiled wings close a court behind, and a big hall stands at the
back under one broad roof.

Sources: a street panorama of the front (Panoramax), an aerial photograph on the museum's own site, the national aerial, the cadastre
(parcel 5585106), OpenStreetMap, the Catalan 1 m lidar of 2021-23. Measured above the square: tower eaves 24.4 and ridge 25.6 m, south
wing 17.8, north wing 18.6, wing beside the cathedral 20.2, east wing 19.6, back hall 28.7. The ground climbs about 9 m to the back, so the
hall's own walls are that much lower than drawn. Estimated: the height of the archway (9 m, from the panorama). Left out: the cathedral's chapel that
touches the palace on the north, and a detached building north east on the same parcel, which no photograph shows.

Frame: h.site(90) at 41.9869917, 2.8264056: `along` runs east, `out` south, in metres.
"""


def draw(h):
    s = h.site(90, 41.9869917, 2.8264056)
    P, r = h.part, s.ring

    def shed(pts, top, roof, down):
        q = P(r(pts), 0, top, roof, 'skillion')
        q[5] = down
        return q

    p = [
        P(r([(-4.7, -5), (4.9, -4.7), (4.6, 13.2), (-5, 13)]), 0, 25.6, 1.2, 'hipped'),                   # the tower block
        P(r([(-6.3, 15.6), (27.6, 15.6), (27, 26.4), (-6.3, 26.2)]), 0, 17.8, 1.7, 'gabled'),             # south wing
        P(r([(-3.6, 13), (4.6, 13), (4.6, 15.6), (-3.6, 15.6)]), 9, 17.3),                                # link over the archway
        P(r([(1.5, 13), (4.6, 13), (4.6, 15.6), (1.5, 15.6)]), 0, 9),
        P(r([(-2.7, -16.5), (6.9, -16.5), (6.9, -4.8), (-2.7, -4.8)]), 0, 20.2, 1.2, 'gabled'),           # beside the cathedral
        P(r([(6.9, -10.6), (20, -9.8), (19.4, -0.9), (4.9, -1.2)]), 0, 18.6, 1.5, 'gabled'),              # north of the court
        P(r([(11.5, -13.4), (15.2, -13.4), (15.2, -10.2), (11.5, -10.2)]), 0, 10.2),
        P(r([(18.6, -6.2), (30.2, -5.6), (28.8, 18), (17, 18)]), 0, 19.6, 2.2, 'gabled'),                 # east of the court
        shed([(31, -5.4), (36.6, -5.1), (36.6, 3), (31, 3)], 28.6, 1.7, 270),                             # back hall
        shed([(31, 3), (36.6, 3), (36.6, 13.8), (30, 13.7)], 28.7, 0.9, 270),
        shed([(36.6, -5.1), (48.4, -4.4), (46.9, 11.4), (36.6, 13.8)], 28.7, 4.2, 90),
    ]
    p[4][6] = 0
    court = [(4.8, -1.2), (18.3, -0.9), (17.2, 15.6), (4.6, 15.6)]
    o = [(-4.7, -5), (-2.7, -4.9), (-2.7, -16.5), (6.9, -16.5), (6.9, -10.6), (11.5, -10.3), (11.5, -13.4), (15.2, -13.4), (15.2, -10.1),
         (20, -9.8), (19.8, -6.1), (30.2, -5.6), (48.4, -4.4), (46.9, 11.4), (36.6, 13.8), (29.1, 13.7), (28.8, 18), (27.5, 18), (27, 26.4),
         (-6.3, 26.2), (-6.3, 15.6), (-3.6, 15.6), (-3.6, 13), (-5, 13)]
    return {'o': [r(o), r(court)], 'p': p, 'v': 70, 'g': [
        '...#####...',
        '..#######..',
        '..#.#.#.#..',
        '..#######..',
        '..#######..',
        '###.###.###',
        '#.#######.#',
        '########..#',
        '###.###.#.#',
        '#######...#',
        '#######...#']}
