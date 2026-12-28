"""Museo Archeologico Nazionale delle Marche, Palazzo Ferretti, Ancona: the street block on Via Ferretti, the cross wing behind its north end and
the flat-roofed rear wing that bends towards the port. The domed church of San Pellegrino beside it is another building and is left out.

Plan: OpenStreetMap (way 305888254), checked against the region's 1:10,000 map and its aerials of 2019 and 2022 and Esri's of 2017 to 2025.
No open roof heights exist for the Marche. Heights here are solved from photographs, from the known 39.8 m of the front, above the street before it:
the cornice comes to 20.7 m in one photograph from the street and 21.1 m in another from across it, so 20.9; the ridge (23.6) and the raised roof
of the cross wing (eaves 23.3, ridge 26) from a view taken from the hill above, whose distance is itself estimated, so good to about 1 m.
Estimated: the flat roof of the rear wing (15 m, from the same view and one of the terrace side), the low pieces at the south end, their depths.
The ground falls away behind; the drawing stands on the level of Via Ferretti throughout.

`along` runs north with the front, `out` east to the street.
"""


def draw(h):
    s = h.site(1.3, 43.62339, 13.51072)
    w = h.site(0, 43.623165, 13.510938)      # the frame the rear wing's mapped corners are read in
    r, part = s.ring, h.part

    def lean(ring, base, high, low, falls):
        q = part(r(ring), base, high, high - low, 'skillion')
        q[5] = (falls + 1.3) % 360
        return q
    E, R, S, N, F, B, M = 20.9, 23.6, -20.1, 19.8, 17.8, -1.6, 8.1      # eaves, ridge; south, north, front, back, ridge line
    x = .9                                                              # eaves overhang
    n = N + x
    p = [part(s.box(S, N, B, F), 0, E - .5), part(s.box(S - x, n, B - .5, F + x), E - .5, E),
         lean([(S - x, F + x), (n, F + x), (n - 9.8, M), (S - x, M)], E, R, E, 90),
         lean([(S - x, B - .5), (n - 9.8, B - .5), (n - 9.8, M), (S - x, M)], E, R, E, 270),
         lean([(n, F + x), (n, B - .5), (n - 9.8, B - .5), (n - 9.8, M)], E, R, E, 0)]
    # cross wing: a raised gable whose ridge runs back from the street block
    p += [part(s.box(7.6, 19, -16.5, 2), 0, 23.3),
          lean([(7.3, -16.9), (7.3, 2.2), (13.3, 2.2), (13.3, -16.9)], 23.3, 26, 23.3, 180),
          lean([(19.3, -16.9), (19.3, 2.2), (13.3, 2.2), (13.3, -16.9)], 23.3, 26, 23.3, 0)]
    # rear wing, flat roof, bent at its far end
    rear = [(30.3, -34.4), (30.3, -35.2), (30.5, -37.6), (31.5, -46.5), (27.7, -53.8), (50.3, -67.6), (55.1, -62.1), (45.3, -55.6), (37.9, -50.1),
            (39.3, -43), (41.8, -42.5), (41.5, -38.4), (40.7, -35.3), (41.1, -34)]
    p += [part(w.ring(rear), 0, 15)]
    # south end
    p += [part(s.box(-23, S, 8.5, 15), 0, 18.6), part(s.box(-21.8, S, 2.5, 8.5), 0, 16.5)]
    ground = [(4.7, -.3), (44.6, .6), (46.7, -20.2), (44.4, -21.2), (44.2, -27.1), (42.5, -28.3), (41.1, -31.7), (40.7, -35.3), (41.5, -38.4), (41.8, -42.5),
              (39.3, -43), (37.9, -50.1), (45.3, -55.6), (55.1, -62.1), (50.3, -67.6), (27.7, -53.8), (31.5, -46.5), (30.3, -35.2), (16.1, -35.4),
              (15.8, -20), (9.1, -19.1), (8.4, -14.3), (4.1, -13.2), (3.8, -8.1), (2.6, -8.1), (2.2, -2.7)]
    return {'o': [w.ring(ground)], 'p': p, 'v': 285,
            'g': ['###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###.#.#.###']}
