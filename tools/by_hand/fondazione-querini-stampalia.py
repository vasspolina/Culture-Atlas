"""Fondazione Querini Stampalia, Campo Santa Maria Formosa, Venice: the Querini palace, whose long front bends with the Rio di Santa Maria Formosa and is
reached by its own bridge, with wings round two courts behind and Carlo Scarpa's garden at the back.

Plan: OpenStreetMap's outline and courts; Veneto's survey and 2024 aerial agree within a metre. No survey of heights is open for Venice. The eaves of the
canal front, 17 m above the campiello, are worked out from one photograph taken there, whose camera was found from three corners on the plan (the fit gives
17.3; a scale by hand 15 to 17); photographs from both ends show one level cornice along the whole bend. Hips, ridges and courts are from the aerial.
Estimated: how far the roofs rise, and the wings behind, set 2.5 m lower (14.5 m), which no photograph shows.
Left out: the bridges, the balconies, roof terraces and skylights, the neon lettering, the garden.

`along` runs east, `out` south; the front runs from (-39, 23) round to (1, -12).
"""


def draw(h):
    s = h.site(90, 45.43668, 12.34145)
    r, part = s.ring, h.part
    E, L = 17, 14.5

    def lean(ring, low, high, falls):
        q = part(r(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = falls
        return q

    def f(a, o):                      # metres along the straight part of the front from its west corner, and in from it
        return round(-39.4 + .898 * a + .44 * o, 2), round(23.4 - .44 * a + .898 * o, 2)
    W, K1, K2, K3 = (-39.4, 23.4), (-24.9, 16.3), (-13.2, 6.6), (-5.8, -3.2)
    c1 = [(-3.6, 20.7), (-7, 15.5), (-2, 12), (2.1, 16.9)]
    c2 = [(-14, 26), (-17.5, 20.3), (-12.6, 17.2), (-9, 22.9)]
    p = [part(r([W, (-34.3, 20.9), K1, K2, (-9.7, 2.6), K3, (4, 8), (-2, 12), (-7, 15.5), (-3.6, 20.7), (-9, 22.9), (-12.6, 17.2), (-17.5, 20.3), (-14, 26), (-5.7, 28.6), (-27.6, 41), (-32, 34.8)]), 0, E),
         part(r([K3, (1.2, -11.5), (6.4, -6.1), (7.7, -7.4), (13.3, -1.3), (7.6, 4.6), (18.6, 16.2), (13.8, 21.2), (14.3, 22.6), (7.1, 28.4), (2.1, 16.9), (-2, 12), (4, 8)]), 0, L),
         part(r([(7.1, 28.4), (15.2, 37.7), (7.9, 45.6), (2.1, 38.5), (1.6, 38.7), (-5.7, 28.6), (-14, 26), (-9, 22.9), (-3.6, 20.7), (2.1, 16.9)]), 0, L)]
    # west block: hipped
    a, b, g0, g1 = f(8.5, 10), f(20.5, 10), (-27.6, 41), (-5.7, 28.6)
    p += [lean([W, K1, (-20.3, 20.3), b, a], E, 19.8, 334), lean([g0, g1, (-14, 26), b, a], E, 19.8, 151), lean([W, a, g0, (-32, 34.8)], E, 19.8, 236)]
    # canal wing, bending
    m, n = (-9, 11.5), (-1, 1.5)
    p += [lean([K1, K2, m, (-20.3, 20.3)], E, 18.9, 320), lean([K2, K3, n, m], E, 18.9, 307),
          lean([(-20.3, 20.3), m, (-7, 15.5), (-12.6, 17.2), (-17.5, 20.3)], E, 18.9, 140), lean([m, n, (4, 8), (-2, 12), (-7, 15.5)], E, 18.9, 127)]
    # lower wings behind
    p += [part(r([(3.2, 8.7), (7.6, 4.6), (18.6, 16.2), (13.8, 21.2)]), L, 16, 1.5, 'hipped'), part(r([(7.1, 28.4), (15.2, 37.7), (7.9, 45.6), (-2.5, 33)]), L, 16, 1.5, 'hipped')]
    o = [W, (-34.3, 20.9), K1, K2, (-9.7, 2.6), K3, (1.2, -11.5), (6.4, -6.1), (7.7, -7.4), (13.3, -1.3), (7.6, 4.6), (18.6, 16.2), (13.8, 21.2), (14.3, 22.6), (7.1, 28.4), (15.2, 37.7), (7.9, 45.6), (2.1, 38.5), (1.6, 38.7), g1, g0, (-32, 34.8)]
    return {'o': [r(o), r(c1), r(c2)], 'p': p, 'v': 150,
            'g': ['###########',
                  '#.#.###.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.##.#.##.#',
                  '####.#.####']}
