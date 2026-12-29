"""Musee des Beaux-Arts de Carcassonne, 1 rue de Verdun, on square Gambetta: the old presidial court, a museum since the
late 19th century (city and tourist pages).

The front on the square has three equal parts: a pedimented pavilion at each end and, set slightly back between them, a
centre with an attic wall and a small pediment lettered MUSEE. Behind it four ranges close a court; the north one runs
the length of rue de Verdun, where the other door is.

Sources: photographs of the front, straight and from the left, and of the rue de Verdun door (musees-occitanie.fr,
Tourisme Occitanie); IGN aerial. Measured: the outline and court from OpenStreetMap; roof heights and slopes from IGN's
open lidar survey (LiDAR HD): eaves about 11 m, pavilion ridges 13.1 m, back range up to 14 m. Estimated from the straight
photograph: the attic wall (12.2 m) and the small pediment (14.3 m).
Left out: carving, balcony, the statue in the square, and the taller building against the south end.

Frame: h.site(14) at 43.2125, 2.3553: `along` runs north with the front, `out` east towards the square. The record's pin
stood about 110 m south of the building when this was drawn.
"""


def draw(h):
    b = 14
    s = h.site(b, 43.2125, 2.3553)
    P, r, x = h.part, s.ring, s.box

    def lean(ring, base, top, roof, way):       # a roof falling towards `way`, degrees from `along` towards `out`
        q = P(ring, base, top, roof, 'skillion')
        q[5] = (b + way) % 360
        return q

    def pediment(ring, base, top, roof):        # a gable that faces the square
        q = P(ring, base, top, roof, 'gabled')
        q[6] = 1
        return q
    p = [
        # front: two pavilions, the centre with its attic wall and small pediment
        pediment(x(-19.1, -8.1, -.4, 7.9), 0, 13.2, 2.3),
        pediment(x(3.4, 14.7, -.4, 7.6), 0, 13.2, 2.3),
        P(x(-8.1, 3.4, -.4, 7), 0, 12.0, 1.0, 'hipped'),
        P(x(-8.1, 3.4, 6.4, 7.05), 0, 12.2),
        P(x(-4.0, -.7, 6, 7.5), 0, 13.2),
        pediment(x(-4.3, -.4, 6, 7.7), 13.2, 14.3, 1.1),
        # cornice under the pediments
        P(x(-19.1, -7.9, 7.9, 8.3), 10.4, 10.9),
        P(x(3.2, 14.9, 7.6, 8), 10.4, 10.9),
        # range behind the front, and the long one on rue de Verdun
        P(r([(-19.1, -.4), (2.4, -.4), (1, -11.4), (-19.9, -7.8)]), 0, 12.8, 1.5, 'gabled'),
        P(r([(2.4, -.4), (13.1, -.4), (2.5, -50.2), (-5.9, -48.3)]), 0, 13.1, 1.3, 'gabled'),
        # south and back ranges, their roofs falling to the court
        lean(r([(-19.9, -7.8), (-12.7, -9), (-14.9, -21), (-22.2, -20)]), 0, 13, 1.7, 0),
        lean(r([(-22.2, -20), (-14.9, -21), (-17.9, -37.2), (-22.3, -39.9), (-21.1, -32.7), (-24.1, -31.9)]), 0, 11.7, 1.1, 0),
        lean(r([(-22.3, -39.9), (-17.9, -37.2), (-3.9, -38.9), (-5.9, -48.3), (-23.1, -44.4)]), 0, 14, 3, 80),
    ]
    outer = [(-19.1, 7.9), (-8.1, 7.9), (-8.1, 7.2), (3.4, 7.2), (3.4, 7.6), (14.8, 7.5), (13.1, -.2), (9.5, -17), (7, -30.8),
             (2.5, -50.2), (-23.1, -44.4), (-21.1, -32.7), (-24.1, -31.9), (-21.2, -15.4), (-19.2, -3.7)]
    return {'o': [r(outer)], 'p': p, 'v': 292, 'g': [
        '.....#.....',
        '..#..#..#..',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#####.#####']}
