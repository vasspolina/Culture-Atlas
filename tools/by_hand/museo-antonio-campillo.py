"""Casa-Museo Antonio Campillo, Ceuti: the sculptor's house, a red three-storey town house one room wide, with a white base and
cornice and three windows to a floor, standing between a taller house and an empty plot. It opened as a museum on 18 December 2003
(the lettering on the front).

Sources: photographs of the front and the street (Region de Murcia tourism, press, whichmuseum.com); the Catastro's outline with its
floors; IGN's aerial photograph and lidar heights. Measured, to about a metre: the plan, 6.2 m wide and 8.3 m deep, 9.4 m at the
cornice and 10.6 m at the back of the roof. Estimated: the single slope of the tiled roof and the height of the low part behind.
Left out: balcony, window grilles, the statue in front. OpenStreetMap's outline runs about 3 m too far to each end.

Frame: h.site(62) at 38.07875, -1.270212: `along` runs east-north-east with the street, `out` to the back, in metres.
"""


def draw(h):
    s = h.site(62, 38.07875, -1.270212)
    P, r = h.part, s.ring
    house = [(-3.3, -4.2), (2.9, -4.2), (2.8, 4.1), (-4.2, 4.1)]
    roof = P(r(house), 9.4, 10.6, 1.2, 'skillion')
    roof[5] = 332
    p = [P(r(house), 0, 9.4), roof,
         P(s.box(-3.4, 3, -4.4, -4), 9, 9.7),                                       # cornice
         P(r([(-4.2, 4.1), (-2, 4.1), (-2.3, 7.6), (-4.4, 7.5)]), 0, 4)]
    return {'o': [r([(-3.3, -4.2), (2.9, -4.2), (2.8, 4.1), (-2, 4.1), (-2.3, 7.6), (-4.4, 7.5), (-4.2, 4.1)])], 'p': p, 'v': 150, 'g': [
        '#########',
        '.#######.',
        '.#.#.#.#.',
        '.#.#.#.#.',
        '.#######.',
        '.#.#.#.#.',
        '.#.#.#.#.',
        '.#######.',
        '.#.#.#.#.',
        '.#.#.#.#.',
        '.###.###.']}
