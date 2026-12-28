"""Palazzo delle Papesse, Siena: the palace on Via di Città begun in 1460 for Caterina Piccolomini, sister of Pius II (design
attributed to Bernardo Rossellino), three storeys of stone with a tall altana standing above the roof and a small court.
From 2024 the whole palace belongs to the company that runs the museum.

Plan: Regione Toscana's building survey of 2010, which agrees with OpenStreetMap's outline. Heights, above Via di Città:
the survey's eaves (26.8 m; altana 32 m; the back 19.4 m) and the region's 1 m surface model of 2021 (roof 27 m at
the edge, about 29 m against the altana; altana 34 m at the top). The street behind lies 7.5 m higher (survey); the
ground is drawn level at the front. Photographs seen: the front along the street, the roofs from the altana (the museum,
Artribune, Radio Siena TV, Province de Sienne); the region's and Esri's aerials show the roofs and the court. The survey
maps the court and the low range round it as one block: the court's edges are read from the aerials, and its floor is put
at the level of the street behind, so both are estimates, as is the reach of the eaves (0.6 m).
`along` runs north-east, up Via di Città; `out` runs south-east, to the street.
"""


def draw(h):
    s = h.site(35.3, 43.317018, 11.330427)
    part = h.part
    E, S, W, N = 35.3, 125.3, 215.3, 305.3

    def slope(pts, base, top, roof, down):
        return [[s.ring(pts)], base, top, roof, 'skillion', down, 0]
    walls = s.ring([(-10, -3.3), (-1, -3.3), (-1, -12.8), (13, -11.7), (13.2, 14.1), (-9.5, 14.7)])
    back = s.ring([(-9.4, -16.1), (-1, -16.2), (-1, -3.3), (-10, -3.3)])
    court = s.ring([(-8.8, -11.8), (-1.6, -11.8), (-1.6, -4), (-9.1, -4)])
    p = [part(walls, 0, 26.7),
         # the low range at the back, round the court
         [[back, court], 0, 19.4, 0, '', None, 0],
         part(court, 0, 7.5),
         # the roof, rising on every side to the altana
         slope([(-10.2, 15.3), (13.8, 14.7), (6.2, 6.4), (-2.9, 6.4)], 26.6, 29.1, 2.2, S),
         slope([(13.8, 14.7), (13.6, -12.3), (6, -7.5), (6.2, 6.4)], 26.6, 29.1, 2.2, E),
         slope([(13.6, -12.3), (-1.3, -13.4), (6, -7.5)], 26.6, 29.1, 2.2, N),
         slope([(-1.3, -13.4), (-1.3, -3.3), (6, -3.3), (6, -7.5)], 26.6, 29.1, 2.2, W),
         slope([(-10.2, 15.3), (-2.9, 6.4), (-2.9, -3.4), (-10.6, -3.4)], 26.6, 29.1, 2.2, W),
         # the altana
         part(s.ring([(-2.9, -3.3), (5.9, -3.4), (6.2, 6.3), (-2.9, 6.4)]), 26.6, 32),
         part(s.ring([(-3.5, -3.9), (6.5, -4), (6.8, 6.9), (-3.5, 7)]), 31.8, 34, 2, 'pyramidal')]
    mark = ['....###....',
            '...#####...',
            '...#.#.#...',
            '###########',
            '#.........#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###.###.###']
    # Seen from across Via di Città, looking north-west at the front.
    return {'o': [walls, back], 'p': p, 'v': 320, 'g': mark}
