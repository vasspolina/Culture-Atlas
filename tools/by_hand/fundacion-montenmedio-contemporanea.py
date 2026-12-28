"""Fundacion Montenmedio Contemporanea (NMAC), Dehesa de Montenmedio, Vejer de la Frontera: a sculpture park whose reception,
library, galleries, cafe and workshops occupy old military barracks (the foundation's own words and its 2026 map).

The barracks are low concrete barrel vaults half sunk under the pines: four pairs standing side by side and three single ones, each
open at its ends. Reception and library share the pair nearest the road junction. All of those on the foundation's map
are drawn; the sculptures, the quarry, the round tanks and the lavatories are not.

Sources: two photographs and the map on the foundation's site, the national aerial (PNOA), the cadastre. Measured on
the aerial: places, lengths and widths (vaults about 5.5 m wide, 13 to 21 m long). Pines hide parts of the reception pair, of the
northern pair and of one single vault; there the length is taken from the cadastre or from its neighbours. Estimated: height 3 m.

Frame: three frames at h.site(60, ...), one for each cluster: `along` runs across the vaults, `out` along them, in metres.
"""


def draw(h):
    f1, f2, f3 = h.site(60, 36.2432, -5.90735), h.site(60, 36.24285, -5.90795), h.site(60, 36.2437, -5.90775)
    huts = [
        # by the junction: a single vault, then the pair with library and reception
        (f1, [(-3.2, -5.5), (2.3, -5.5), (3, 7.3), (-2.6, 7.7)]),
        (f1, [(15.4, -3.4), (20.6, -3.1), (19.4, 18), (14.2, 17.7)]),
        (f1, [(20.6, -3.1), (25.9, -2.8), (24.7, 18.3), (19.4, 18)]),
        # beside the road, south-west: a pair and the cafe
        (f2, [(-13.5, -7.8), (-7.5, -7), (-10.6, 13), (-16, 12.2)]),
        (f2, [(-7.5, -7), (-1.8, -6.2), (-5.2, 13.8), (-10.6, 13)]),
        (f2, [(7.6, -4.7), (13.5, -3.9), (12.2, 8.7), (6.3, 7.9)]),
        # beyond the car park: a pair and a single vault, and the pair to the north
        (f3, [(-43.4, -26.7), (-38, -28.2), (-32.6, -8), (-37.6, -6.4)]),
        (f3, [(-38, -28.2), (-32.8, -29.7), (-27.2, -9.7), (-32.6, -8)]),
        (f3, [(-21.7, -24.6), (-16.4, -26.1), (-12.9, -13.4), (-18.2, -11.9)]),
        (f3, [(35.6, 13.7), (41, 13.7), (41, 28), (35.6, 28)]),
        (f3, [(41, 13.7), (46.4, 13.7), (46.4, 28), (41, 28)]),
    ]
    return {'o': [s.ring(q) for s, q in huts], 'p': [h.part(s.ring(q), 0, 3, 2.8, 'round') for s, q in huts], 'v': 185, 'g': [
        '..###......',
        '.#...#.###.',
        '#.....#...#',
        '#.###.#.#.#',
        '#.###.#.#.#',
        '###########']}
