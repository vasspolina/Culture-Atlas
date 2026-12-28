"""Alpineum, beside the Lion Monument in Lucerne: a one-storey hall for painted alpine views behind a stone front with three arches, joined
to a round entrance under a shallow dome. The museum's site calls it a domed building of 1885.

Measured: roof heights and most edges from swisstopo's lidar surface (2020) less its terrain model, above the pavement at the front
(438.1 m above sea): flat roof 6.1 m, rooflight ridge over the west hall 7.6, front dome 9.7 at the top with its drum about 4 m in radius,
and a second, slightly lower curved roof behind it 9.1. The long straight edges follow the OpenStreetMap outline, which agrees with the lidar
within half a metre; it cuts off the round entrance, which is drawn from the lidar.
Estimated from photographs of the front: the band between the drum's cornice (6.1 m) and the dome (7.1 m). Left out: awning, sign, the
kiosk to the right (a separate building in the federal register), the glazed roof of the neighbour on the north-west.

`along` runs east-north-east (bearing 69.2), `out` south-south-east. The arched front faces east-south-east.
"""
B = 69.2


def draw(h):
    s = h.site(B, 47.057913, 8.310394)
    body = [(-20.4, -7.6), (-8.2, -7.5), (0, -14.5), (6.4, -14.6), (6.5, -1), (2.5, 5.2), (-5.4, 13.4), (-9.2, 10.4), (-20.4, 10.4)]
    p = [h.part(s.ring(body), 0, 6.1),
         # round entrance: drum with its cornice, band, dome
         h.part(s.circle(2.4, 1.1, 3.9), 0, 5.6),
         h.part(s.circle(2.4, 1.1, 4.2), 5.6, 6.1),
         h.part(s.circle(2.4, 1.1, 3.8), 6.1, 7.1),
         h.part(s.circle(2.4, 1.1, 3.8), 7.1, 9.7, 2.6, 'dome'),
         # the curved roof behind it
         h.part(s.circle(2.2, -.5, 4.4), 6.1, 9.1, 3, 'dome')]
    # rooflight over the west hall
    for a0, a1, d in ((-20, -16, 180), (-16, -12.4, 0)):
        q = h.part(s.box(a0, a1, -4.2, 6.5), 6.1, 7.6, 1.5, 'skillion')
        q[5] = round((B + d) % 360, 1)
        p.append(q)
    # rooflights in a bent line over the picture hall
    for r in ([(-9.7, 2.8), (-9.2, -2.4), (-7.2, -2.2), (-7.9, 3.2)], [(-8.4, -3.5), (-5.6, -7.9), (-4.3, -6.7), (-6.8, -2.8)],
              [(-5, -8.3), (-.6, -11), (.1, -9.5), (-4.2, -7)]):
        p.append(h.part(s.ring(r), 6.1, 6.6))
    return {'o': [s.ring(body), s.circle(2.4, 1.1, 3.9)], 'p': p, 'v': 303,
            'g': ['......###..',
                  '.....#####.',
                  '....#######',
                  '....#######',
                  '###########',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#']}
