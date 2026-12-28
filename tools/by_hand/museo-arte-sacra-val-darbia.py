"""Museo d'Arte Sacra della Val d'Arbia, Via Soccini 18, Buonconvento: Palazzo Ricci Socini, a three-storey town house in the row on the east side of
the main street, with a stuccoed front of the early 1900s (works directed by the architect Gino Chierici, says the museum's own site).

Measured, from Tuscany's open data: the plan (1:2,000 map: front 12.8 m, back wall on a small court, a longer strip on the north side), the roof (2021
1 m surface model: 12.5 m at the street eaves, 15.0 at the ridge, above 144.57 m; the street before the door lies 0.3 lower, and heights here count
from it) and the ridge line (2019 aerial). The house was found by the open street photographs of April 2025 (Panoramax), which show it between the
yellow house at the lane and the brick house beside Palazzo Pretorio.
Photographs seen: the front from the south three times (provincedesienne.com, the museum's site, kunstbeziehung.de) and from the street (Panoramax).
Estimated: the height of the back eaves, since the surface model runs together with the houses behind. No open view of the back.
Left out: the balcony, the roof light over the stair, and the houses on the back lane, which the map parts from this one.

Frame: h.site(162.5, 43.13868, 11.48201): `along` runs south down the street, `out` west to the street; the front faces `out`.
"""


def draw(h):
    s = h.site(162.5, 43.13868, 11.48201)

    def lean(ring, high, low, falls):
        q = h.part(s.ring(ring), 0, high, high - low, 'skillion')
        q[5] = falls
        return q
    return {
        'o': [s.ring([(-9.2, 8.6), (3.6, 8.6), (3.6, -7.5), (-4.2, -7.5), (-4.2, -12.1), (-9.2, -12.1)])],
        'p': [
            lean([(-9.2, 8.6), (3.6, 8.6), (3.6, .3), (-9.2, .3)], 15.3, 12.8, 252.5),
            lean([(-9.2, .3), (3.6, .3), (3.6, -7.5), (-9.2, -7.5)], 15.3, 13.2, 72.5),
            lean([(-9.2, -7.5), (-4.2, -7.5), (-4.2, -12.1), (-9.2, -12.1)], 13.2, 12, 72.5),
        ],
        'v': 50,
        'g': ['###########',
              '.#########.',
              '.##.#.#.##.',
              '.##.#.#.##.',
              '.#########.',
              '.##.#.#.##.',
              '.##.#.#.##.',
              '.#########.',
              '.##.#.#.##.',
              '.####.####.',
              '.####.####.'],
    }
