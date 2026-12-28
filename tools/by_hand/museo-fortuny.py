"""Museo Fortuny (Palazzo Pesaro degli Orfei), Campo San Beneto, Venice: a deep brick palace, its long north range and the front wing on the campo under
hipped tile roofs, with a narrow court, a second wing and a light well behind.

Plan: OpenStreetMap's outline, which agrees with Veneto's 1:5,000 survey and its 2024 aerial. No survey of heights is open for Venice. The eaves, 18.3 m
above the campo, are worked out from two street photographs of the front, whose camera was found from the palace's corner and the corner of the house
opposite, both on the plan (the two gave 18.5 and 19.6; a plain scale from the width of the front gave 18.0). Ridges, hips and courts are laid out from the
aerial.
Estimated: how far the roofs rise (about 18 degrees), and the heights at the back: the west and middle wings as high as the front, since their roofs run
into the main one, and the two low links by the light well 14 m.
Left out: the roof loggia, balconies, chimneys, the well.

`along` runs north-east towards the campo (bearing 55), `out` south-east; the front stands at along 17 to 19.
"""


def draw(h):
    s = h.site(55, 45.43532, 12.33208)
    r, part = s.ring, h.part
    E, R = 18.3, 21.1

    def lean(ring, low, high, falls):
        q = part(r(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = falls
        return q
    A, B, C, D = (-18, -1.5), (10, -2.3), (10, 11), (-18, 9)      # ridge ends
    front = [(19.2, -11.1), (16.5, 17.5), (5.1, 18.2), (5, 6.8), (-.8, 6.9), (-4, 6.9), (-4, 13.2), (-8.5, 13), (-8.5, 4.4), (-12.4, 4.5), (-12.3, 12.8), (-22.7, 14.2), (-24.2, -9.7)]
    p = [part(r(front), 0, E),
         part(r([(-4, 6.9), (-.8, 6.9), (-.7, 13.3), (-4, 13.2)]), 0, 14), part(r([(-12.4, 7.5), (-8.5, 7.4), (-8.5, 9.1), (-12.4, 9.2)]), 0, 14),
         # north range
         lean([(-24.2, -9.7), (19.2, -11.1), B, A], E, R, 323), lean([A, B, (5, 5.5), (-12.4, 5)], E, R, 145),
         # front wing
         lean([(19.2, -11.1), (16.5, 17.5), C, B], E, R, 60), lean([(16.5, 17.5), (5.1, 18.2), C], E, R, 145), lean([B, C, (5.1, 18.2), (5, 5.5)], E, R, 235),
         # west wing
         lean([(-24.2, -9.7), A, D, (-22.7, 14.2)], E, R - .6, 231), lean([A, (-12.4, 5), (-12.4, 12.8), D], E, R - .6, 55), lean([(-22.7, 14.2), D, (-12.4, 12.8)], E, R - .6, 145),
         # middle wing
         lean([(-8.5, 3), (-6.3, .8), (-6.3, 13.1), (-8.5, 13)], E, 19.2, 235), lean([(-4, 3), (-6.3, .8), (-6.3, 13.1), (-4, 13.2)], E, 19.2, 55)]
    o = [(19.2, -11.1), (16.5, 17.5), (5.1, 18.2), (5, 6.8), (-.8, 6.9), (-.7, 13.3), (-8.5, 13), (-8.5, 9.1), (-12.4, 9.2), (-12.3, 12.8), (-22.7, 14.2), (-24.2, -9.7)]
    return {'o': [r(o), r([(-12.4, 4.5), (-8.5, 4.4), (-8.5, 7.4), (-12.4, 7.5)])], 'p': p, 'v': 235,
            'g': ['###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '##.##.##.##',
                  '#####.#####']}
