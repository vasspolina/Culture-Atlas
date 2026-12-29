"""Palais Mamming Museum, Piazza Duomo (Pfarrplatz) 6, Merano: a white 17th-century palace of three tall floors under a wide hipped roof, behind the parish church,
the city museum since 2015, with a flat-roofed exhibition hall and a long, narrow stair block set between it and the rock at the back.

Measured, from the province's open 0.5 m lidar surface, above the square at the door: eaves 15.4 m, ridge 21.4, hall 13.2, stair block 16.7. The plan is the
province's building outline, checked on the same lidar (the province's aerial leans).
The hall and the stair block are taken as the museum's: they are joined to the palace, and a photograph of the museum shows a new hall against the bare rock.
Only the front is known from photographs; the back is drawn from the lidar and the aerial.
Left out: dormers, chimneys, the balcony, the painted bracket cornice, and the older houses on both sides.

`along` runs east with the front (bearing 95.6), `out` south to the square.
"""


def draw(h):
    s = h.site(95.6, 46.671588, 11.165745)
    r, b, part = s.ring, s.box, h.part
    N, EA, S, W = 5.6, 95.6, 185.6, 275.6
    E, R = 15.4, 21.4

    def lean(ring, low, high, falls):
        q = part(r(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = falls
        return q
    A, B = (1.1, 0), (11, 0)
    a, c, d, e = (-6, 9.3), (17.6, 9.3), (19.5, -8.3), (-6.8, -8.3)
    p = [part(r([(-5.4, 8.5), (17.1, 8.5), (17.5, 3.9), (19, -3.1), (19, -7.6), (-6.4, -7.6), (-5.9, 1.4)]), 0, E),
         lean([a, c, B, A], E, R, S), lean([e, d, B, A], E, R, N), lean([a, A, e], E, R, W), lean([c, B, d], E, R, EA),
         part(b(-5.7, 11.6, -20.5, -7.6), 0, 13.2), part(r([(-5.9, -23.7), (11.6, -24.8), (11.6, -20.5), (-5.7, -20.5)]), 0, 13.5),
         part(r([(11.6, -28), (17.6, -28), (17, -5), (11.6, -5)]), 0, 16.7)]
    return {'o': [r([(-5.4, 8.5), (17.1, 8.5), (17.5, 3.9), (19, -3.1), (19, -7.6), (17.1, -7.6), (17.6, -28), (11.6, -28), (11.6, -24.8), (-5.9, -23.7), (-5.7, -7.6), (-6.4, -7.6), (-5.9, 1.4)])], 'p': p, 'v': 5,
            'g': ['...........',
                  '...#####...',
                  '..#######..',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#####.#####',
                  '#####.#####']}
