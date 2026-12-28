"""Kunsthaus Dresden in the former robotron canteen, Lingnerallee: a pavilion of 1969 to 1972 by Herbert Zimmer, Peter Schramm and
Siegfried Thiel (city of Dresden, press releases). The city has decided that the Kunsthaus takes the whole building.

Measured: Saxony's open 1 m lidar surface (DOM1), LoD2 building model and 20 cm aerial. Heights are above the lawn, 113.2 m
above the sea: roof 7.7 to 8.7 m in three shallow folds, terrace floor 1.4, kitchen wing on the south 8.2.
Photographs seen: north front, north-west and north-east from a drone, west side from the ground, east side (Bing image search thumbnails).
Estimated: the roof band's depth (2.4 m), the terrace's parapet, the set-back of the glazed walls (3 m) and the columns' places,
all from the photographs.
Left out: roof lights, the canopy over the door, the loading ramps on the south, and the summer installations.

Frame: h.site(122, 51.0456, 13.74581): `along` runs east-south-east with the north front, `out` south-south-west.
"""


def draw(h):
    s = h.site(122, 51.0456, 13.74581)
    W, E, N, S = -28.8, 31.4, -23.6, 18.9            # the roof
    w, e, n = -29.4, 33, -28.5                       # the terrace
    P = [
        h.part(s.box(w + 1, e - 1, n + 1, S), 0, .6),                       # recessed footing
        h.part(s.box(w, e, n, S), .6, 1.4),                                 # terrace
        h.part(s.box(W + 3, E - 3, N + 3, S), 1.4, 6),                      # glazed and tiled hall
        h.part(s.box(W, E, N, S), 6, 8.2),                                  # roof band
        h.part(s.box(-13.3, 16.6, S, 35.3), 0, 8.2),                        # kitchen wing
        h.part(s.box(w, 0, n, n + .3), 1.4, 2.3),                           # parapet, open at the steps
        h.part(s.box(10, e, n, n + .3), 1.4, 2.3),
        h.part(s.box(w, w + .3, n + .3, 9.5), 1.4, 2.3),
        h.part(s.box(w, w + .3, 12.5, S), 1.4, 2.3),
        h.part(s.box(e - .3, e, n + .3, 9), 1.4, 2.3),
        h.part(s.box(e - .3, e, 12, S), 1.4, 2.3),
    ]
    for a0, a1 in ((W, -9.5), (-9.5, 14), (14, E)):                         # the folds of the roof
        q = h.part(s.box(a0, a1, N, S), 8.2, 8.7, .5, 'gabled')
        P.append(q)
    for k in range(3):                                                      # steps
        P.append(h.part(s.box(0, 10, n - 1.8 + .6 * k, n - 1.2 + .6 * k), 0, .35 * (k + 1)))
        P.append(h.part(s.box(w - 1.8 + .6 * k, w - 1.2 + .6 * k, 9.5, 12.5), 0, .35 * (k + 1)))
        P.append(h.part(s.box(e + 1.2 - .6 * k, e + 1.8 - .6 * k, 9, 12), 0, .35 * (k + 1)))
    for a in (-12, 12.5):                                                   # columns, north
        P.append(h.part(s.box(a - .3, a + .3, N + .2, N + .8), 1.4, 6))
    for i in range(8):                                                      # columns, west and east
        o = N + .5 + i * 5.95
        for a in (W + .5, E - .5):
            P.append(h.part(s.box(a - .3, a + .3, o - .3, o + .3), 1.4, 6))
    o = s.ring([(w, n), (e, n), (e, S), (16.6, S), (16.6, 35.3), (-13.3, 35.3), (-13.3, S), (w, S)])
    return {
        'o': [o],
        'p': P,
        'v': 180,
        'g': ['###########',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '###########',
              '.....###...'],
    }
