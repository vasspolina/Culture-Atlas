"""Musee Felicien Rops, 12 rue Fumal, Namur: a town house of the first half of the 18th century, given a storey and new windows in the 19th.
The Rops family's in-laws, the Polet de Faveaux, owned it from 1834 to 1866; the museum opened here in 1987 (its own site, and its 1995 page
at restart.be).

Three storeys on the street under a slate roof whose ridge runs with the street, and behind them, on the garden, the one-storey veranda with
arched windows. Plan: the Walloon survey's outline in OpenStreetMap, 12.4 m by 13 m with a 2.8 m veranda.
Measured (Wallonia's open lidar surface of 2021-22, less the terrain): eaves 13 m, ridge 16.5 m, veranda 4.3 m. The two dormers on the street
slope are placed off the 2024 aerial; their height (15 m) is estimated.
Left out: the houses joined to it on both sides and the wing across the garden, which no source found gives to the museum.
`along` runs towards the street (bearing 94.5), `out` south along it, from 50.46301 N, 4.86259 E.
"""


def draw(h):
    s = h.site(94.5, 50.46301, 4.86259)
    house = s.ring([(-6.5, -6.7), (5.9, -5.9), (6.3, 6.6), (-6.5, 6.8)])
    veranda = s.ring([(-9.4, -7), (-6.5, -6.7), (-6.5, 6.8), (-9.3, 6.7)])
    p = [h.part(house, 0, 16.5, 3.5, 'gabled'), h.part(veranda, 0, 4.3)]
    p += [h.part(s.box(2.4, 5.6, o - .7, o + .7), 13, 15, .7, 'gabled') for o in (-1.9, 2.8)]
    # The street front: two rows of windows over the arched carriage door.
    mark = ['###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    o = [(-9.4, -7), (-6.5, -6.7), (5.9, -5.9), (6.3, 6.6), (-6.5, 6.8), (-9.3, 6.7)]
    return {'o': [s.ring(o)], 'p': p, 'v': 300, 'g': mark}
