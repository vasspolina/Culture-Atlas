"""Musée International des Arts Modestes (MIAM), 23 quai Maréchal-de-Lattre-de-Tassigny, Sète.

A wine merchant's house on the quay with his long store behind it, made into the museum by the architect Patrick Bouchain (miam.org).
The house is three storeys high between party walls, its roof falling to the quay and to a small court; a low link along the court's
north side leads to the store, 38 m deep under one wide, shallow roof. OpenStreetMap names the whole for the museum (way 135810757),
it is one plot of the land register, and the state's building file counts no dwelling in it.

Sources: IGN LiDAR HD for the heights and the walls inside the block (the mapped ones lie up to 2 m off at the back), the mapped
outline for the front, the IGN aerial, and photographs of the front with its sign, from the quay and from across the canal (miam.org,
radiofrance.fr, carnets-de-balades.com). Measured above the pavement: front eaves 12.4, ridge 14.3, court side 11.9; store 7.4 at the
court, 11.4 at its ridge, 7.7 at the back, with a raised roof of 9.9 near the back. The link is overgrown in the scan: 7 and 5 are rough.
Left out: the balcony, the banners, the row of roof lights.

`along` runs north along the quay, `out` east towards it, from the pin, which is on the party wall with the house to the north.
"""


def draw(h):
    s = h.site(346.6, 43.406111, 3.696111)
    L, R = -11.1, -0.6
    p = [h.part(s.box(L, R, -12.8, -0.5), 0, 11.9), h.part(s.box(L, R, -0.5, 7.3), 0, 12.4),
         s.slope([(L, -12.8), (R, -12.8)], [(L, -0.5), (R, -0.5)], 11.9, 14.3),
         s.slope([(L, 7.3), (R, 7.3)], [(L, -0.5), (R, -0.5)], 12.4, 14.3)]
    # link beside the court
    p += [h.part(s.box(-3.1, R, -17, -12.8), 0, 7), h.part(s.box(-3.1, 0, -22, -17), 0, 5)]
    # the store
    a, b, c, d, e, f = (-9, -22), (0.2, -22), (-8.3, -41), (1.3, -41), (-7.7, -60.5), (1.9, -60.5)
    p += [h.part(s.ring([a, b, d, c]), 0, 7.4), h.part(s.ring([c, d, f, e]), 0, 7.7),
          s.slope([a, b], [c, d], 7.4, 11.4), s.slope([e, f], [c, d], 7.7, 11.4),
          h.part(s.box(-4.3, 1.5, -59, -55), 0, 9.9)]
    o = [(L, -12.8), (L, 7.3), (R, 7.3), (R, -17), (0, -17), b, d, f, e, c, a, (-3.1, -22), (-3.1, -12.8)]
    return {'o': [s.ring(o)], 'p': p, 'v': 285, 'g': [
        '#########',
        '#########',
        '#.#.#.#.#',
        '#.#.#.#.#',
        '#########',
        '#.#.#.#.#',
        '#########',
        '#.#...###',
        '#.#...###',
    ]}
