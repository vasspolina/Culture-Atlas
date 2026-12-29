"""Coreana Cosmetic Museum, Seoul: Space*C, the glass-fronted seven-storey building by Guyon Chung (hangyo.com, bravo.etoday.co.kr).

The outline is OpenStreetMap's, where it is mapped as an arts centre. From one photograph of the street corner (Bravo, December 2020)
and dated satellite pictures, which show the flat planted roof. The height, 27.5 m, is an estimate from seven storeys, the lowest
taller than the rest. On the south side the ground floor is set back behind two round columns and a concrete pier at the corner.
The buildings behind and to the north are other people's.
`along` runs east, towards Eonju-ro; `out` runs south.
"""


def draw(h):
    s = h.site(90, 37.524048, 127.032799)
    o = [(-3.8, -11.9), (-4.4, 10.4), (8.8, 7.3), (8.5, -11.8)]
    p = [
        h.part(s.ring([(-3.8, -11.9), (-4.3, 6.9), (6.2, 4.6), (6.1, 7.9), (8.8, 7.3), (8.5, -11.8)]), 0, 4.6),    # ground floor and its pier
        h.part(s.ring(o), 4.6, 26.5),                                     # the glass storeys
        h.part(s.ring([(-3.8, -11.9), (-4.4, 10.4), (-4, 10.3), (-3.4, -11.5), (8.1, -11.4), (8.4, 7.4), (-4, 10.3), (-4.4, 10.4), (8.8, 7.3), (8.5, -11.8)]), 26.5, 27.5),   # the parapet
        h.part(s.circle(3.4, 7.9, .3, 12), 0, 4.6),
        h.part(s.circle(4.9, 7.6, .3, 12), 0, 4.6),
    ]
    mark = ['.########',
            '.#.#.#.##',
            '.########',
            '.#.#.#.##',
            '.########',
            '.#.#.#.##',
            '.########',
            '.#.#.#.##',
            '.########',
            '...#.#.##',
            '...#.#.##']
    return {'o': [s.ring(o)], 'p': p, 'v': 335, 'g': mark}
