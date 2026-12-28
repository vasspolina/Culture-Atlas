"""Museu de l'Almodi, Carrer de la Corretgeria 46, Xativa: the old grain exchange and the tall building in front of it.

Two joined buildings. The rear one is the grain exchange, dated 1548 by the plaque on its front (comunitatvalenciana.com): blank
brick walls round a narrow court, the roofs falling inward to it. The front one, on the small square, was the royal weigh house and later the
customs house and the Bank of Spain: four storeys, its roofs falling outward to the square and to both side streets, with a
lower middle part behind.

Sources: tourism photographs of the square front and of the grain exchange's side wall and court (Comunitat Valenciana, Diputacio de Valencia);
the cadastre's parts (parcel 4786406YJ1148N); IGN's aerial and its lidar of about 2010. Measured: outlines and court; front block
17.8 m at the eaves, 19.6 m at the ridge, its rear middle 17.2 m; grain exchange 12.2 m at the outer walls, 10.5 m at the court.
Estimated: the exact lines of the hips, the raised attic over the middle of the front. The four pinnacles, balconies and shields are left out.

Frame: h.site(90) at 38.98786, -0.52176: `along` runs east, `out` south towards the square, in metres.
"""


def draw(h):
    s = h.site(90, 38.98786, -.52176)

    def P(pts, base, top, roof=0, shape='', fall=None):
        q = h.part(s.ring(pts), base, top, roof, shape)
        q[5] = fall
        return q
    # corners: front block, its ridge line, the grain exchange and its court
    A, B, C, D = (-12.8, 7.4), (7.2, 5.4), (5.5, -10), (-16.4, -10)
    r1, r2, r3, r4 = (1.4, -10), (1.4, -.4), (-7.2, .2), (-9.4, -10)
    E, F = (-17.3, -23.3), (5.2, -22.6)
    c1, c2, c3, c4 = (-11.3, -17.8), (-1.4, -17.8), (-1.3, -14.4), (-11.3, -14.1)
    return {'o': [s.ring([A, B, C, F, E, D])], 'p': [
        P([A, B, r2, r3], 0, 19.6, 1.8, 'skillion', 174),        # roof falling to the square
        P([B, C, r1, r2], 0, 19.6, 1.8, 'skillion', 86),         # to the east street
        P([D, A, r3, r4], 0, 19.6, 1.8, 'skillion', 258),        # to the west street
        P([r4, r3, r2, r1], 0, 17.2),                            # lower middle at the back
        P([(-6.6, 4.9), (2.8, 4), (2.9, 4.8), (-6.5, 5.7)], 17.8, 19.7),   # attic over the middle of the front
        P([E, F, c2, c1], 0, 12.2, 1.7, 'skillion', 180),        # grain exchange, four roofs falling to the court
        P([F, C, c3, c2], 0, 12.2, 1.7, 'skillion', 270),
        P([C, D, c4, c3], 0, 11.8, 1.3, 'skillion', 0),
        P([D, E, c1, c4], 0, 11.8, 1.3, 'skillion', 90)],
        'v': 0, 'g': [
        '...#####...',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '##.##.##.##',
        '###########',
        '##.##.##.##',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#####.#####']}
