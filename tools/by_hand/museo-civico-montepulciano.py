"""Museo Civico Pinacoteca Crociani, Via Ricci 10, Montepulciano: Palazzo Neri Orselli, a brick palace of the 14th century at the corner of Via Talosa,
three tall storeys to the street, with lower wings around a small court behind.

Measured, from Tuscany's open data: the plan (1:2,000 map and the building survey of 2010, which agree; front 19.8 m) and the roofs (2021 1 m surface
model). Heights count from the street at the middle of the front, 596.3 m above the sea; the street climbs from 1.0 m below that at the north corner to
1.4 above it at the south end. Front range: eaves 16.2, ridge 17.6 (the building survey gives 17.7).
Photographs seen: the front straight on (italia.it) and from both ends (it.wikipedia by way of an image search, travel365.it). No open view of the back:
its wings follow the 2019 aerial and the surface model, and their roof slopes are read to about 1 m.
Taken as the museum's: all of the one building of the survey, wings included; no source draws the museum's limits at the back.

Frame: h.site(178, 43.09348, 11.78099): `along` runs south up Via Ricci, `out` west; the front faces `out`.
"""


def draw(h):
    s = h.site(178, 43.09348, 11.78099)

    def lean(ring, high, low, falls):
        q = h.part(s.ring(ring), 0, high, high - low, 'skillion')
        q[5] = falls
        return q
    return {
        'o': [s.ring([(-13.3, 6.9), (6.5, 6.9), (7.9, -2.9), (9, -11.7), (2.4, -12.4), (2.4, -6.5), (-5.8, -6.5), (-5.8, -10.8), (-9.2, -9.9), (-12.3, -5)])],
        'p': [
            lean([(-13.3, 6.9), (6.5, 6.9), (7.2, 2), (-12.9, 2)], 17.6, 16.2, 268),
            lean([(-12.9, 2), (7.2, 2), (7.9, -2.9), (-12.4, -2.9)], 17.6, 16.2, 88),
            lean([(-12.4, -2.9), (-2.8, -2.9), (-2.8, -6.5), (-5.8, -6.5), (-5.8, -10.8), (-9.2, -9.9), (-12.3, -5)], 12.8, 10.8, 88),   # corner of Via Talosa
            lean([(-2.8, -2.9), (2.4, -2.9), (2.4, -6.5), (-2.8, -6.5)], 14, 12.5, 88),
            lean([(2.4, -2.9), (7.9, -2.9), (9, -11.7), (2.4, -12.4)], 15, 13.5, 88),
        ],
        'v': 115,
        'g': ['###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#'],
    }
