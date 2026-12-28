"""Museo Venanzo Crocetti, Via Cassia 492, Rome: the sculptor Venanzo Crocetti's studio and house, now his museum. A long plain two-storey block
faces the paved forecourt, travertine below and dark brick above under a thin flat cornice, with a deep doorway; a short wing turns back from its
north end; behind the south end a taller rendered wing with a low glazed room in front of it, all round a garden.

Measured: outline from OpenStreetMap (way 552458156), checked against Esri's dated aerials of 2022 and 2026, which agree within about half a metre;
the glazed room, the south annex and the roof lines from those aerials.
Measured too: the eaves of the front block and the back wing, 10.0 m above the ground, from the City of Rome's open building volumes. A person at the
foot of the front gives about 9 m.
Estimated: the rise of the hipped tile roofs, the glazed room (3.3 m) and the south annex.
Photographs seen: the front and the garden side; none shows the back wing whole.

`along` runs away from Via Cassia (bearing 77.4), `out` runs south; the front is the west side.
"""


def draw(h):
    B = 77.4
    s = h.site(B, 41.95920, 12.454462)
    b, part = s.box, h.part
    W, E, N, S = -8.6, -0.1, -15.0, 13.3       # the front block
    C = 10.0

    def plane(pts, top, rise, to):
        q = part(s.ring(pts), top - rise, top, rise, 'skillion')
        q[5] = round(to) % 360
        return q

    d0, d1 = 1.2, 4.2                          # the doorway in the front
    p = [part(b(W + .6, E, N, S), 0, C), part(b(W, W + .6, N, d0), 0, C), part(b(W, W + .6, d1, S), 0, C), part(b(W, W + .6, d0, d1), 5.2, C),
         part(b(E, 5.7, N, -7.1), 0, C)]
    # the thin cornice
    p += [part(b(W - .5, E + .4, N - .5, S + .4), C - .3, C), part(b(E, 6.1, N - .5, -6.7), C - .3, C)]
    # low hipped roofs, turning the north corner
    r = 1.3
    m, n = (W + E) / 2, (N - 7.1) / 2
    p += [plane([(W, N), (m, n), (m, 9.3), (W, S)], C + r, r, B + 180), plane([(E, -7.1), (m, n), (m, 9.3), (E, S)], C + r, r, B),
          plane([(W, S), (E, S), (m, 9.3)], C + r, r, B + 90),
          plane([(W, N), (5.7, N), (5.7, n), (m, n)], C + r, r, B - 90), plane([(E, -7.1), (5.7, -7.1), (5.7, n), (m, n)], C + r, r, B + 90)]
    # back wing, the glazed room and terrace before it, the south annex
    p += [part(b(E, 8.4, 9.0, 16.6), 0, 10.0), part(b(8.4, 16.4, 8.2, 16.6), 0, 10.0),
          part(b(E, 14.8, .3, 4.4), 0, 3.3), part(b(E - .1, 15.1, 0, 4.6), 3.0, 3.4), part(b(E, 14.9, 4.4, 9.0), 0, 2.9),
          part(b(-7.4, E, S, 17.0), 0, 4.5)]
    mark = ['###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#..#####..#',
            '#..#...#..#',
            '####...####',
            '####...####']
    o = [(W, N), (5.7, N), (5.7, -7.1), (E, -7.1), (E, .3), (14.8, .3), (14.8, 8.2), (16.4, 8.2), (16.4, 16.6), (E, 17.0), (-7.4, 17.0), (-7.4, S), (W, S)]
    # From the gate on Via Cassia, a little from the south.
    return {'o': [s.ring(o)], 'p': p, 'v': 52, 'g': mark}
