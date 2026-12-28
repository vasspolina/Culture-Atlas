"""Pinacoteca De Nittis, Palazzo della Marra, Via Cialdini 74, Barletta: a palace of the 1500s, remade by the Della Marra family in the baroque of
Lecce. A rusticated ground floor under two plain storeys, a balcony and its stone canopy over the door, a court closed at the back by arcades one
above another, and towards the sea a terrace over a loggia of five arches.

Measured: outline and court from the state cadastre (sheet 129, parcel 147) and the Apulia region's 1:5000 map, which agree within half a metre;
the loggia's depth from the same map; roof edges, the strip behind the court and the sunk roof north of it from the region's 20 cm aerials of 2019
and 2023, moved back by their lean.
Worked out from photographs, within about 1 m, for no open height data was reachable: 17 m to the cornice, 5.6 m to the first floor, 11.6 m to the
sea terrace (rear view scaled on the 22.9 m width gives 18 m, a camera fitted to the front gives 16 m).
Estimated: thickness of piers and slabs, the depth of the sunk roof, the size of the balconies. The carving is left out.

`along` runs east (bearing 99.6), `out` south to the street; the front is skewed to the sides, as on the map.
"""


def draw(h):
    s = h.site(99.6, 41.32154, 16.28179)
    r, b, part = s.ring, s.box, h.part
    W, E, N, L = -12.0, 11.0, -22.4, -17.6      # west and east walls, loggia face, back wall of the main block
    F1, F2, F3, C = 5.6, 11.6, 12.6, 17.0       # first floor, terrace, its balustrade, cornice
    c0, c1, k0, k1 = -6.6, 1.8, 2.2, 9.7        # the court
    st = -1.7                                   # back wall of the court's arcades
    y = lambda a, d=0: 16.0 + 4.4 * (a - W) / (E - W) + d      # the street front

    # the main block round the court
    p = [part(r([(W, k1), (E, k1), (E, y(E)), (W, y(W))]), 0, C),
         part(b(W, c0, L, k1), 0, C), part(b(c1, E, L, k1), 0, C),
         part(b(c0, c1, L, -9.0), 0, C),
         part(b(c0, c1, -9.0, st), 0, 14.5),
         part(b(c0, -4.2, -8.6, -4.0), 14.5, 18.2)]
    # its cornice and parapet
    p += [part(r([(W, y(W) - .7), (E, y(E) - .7), (E + .4, y(E, .4)), (W, y(W, .4))]), C - .4, C + .5),
          part(b(E - .5, E + .4, L, y(E) - .5), C - .4, C + .5), part(b(W, E + .4, L - .3, L + .4), C - .4, C + .5),
          part(b(W, W + .4, L, y(W)), C, C + .5)]
    # rusticated ground floor, a little proud of the walls above
    p += [part(r([(W, y(W)), (E, y(E)), (E + .3, y(E, .3)), (W, y(W, .3))]), 0, F1), part(b(E, E + .3, L, y(E)), 0, F1)]
    # the court's arcades: four tiers on two columns, under a roof as high as the cornice
    p += [part(b(c0, c1, st, k0), lo, hi) for lo, hi in ((4.7, F1 + .9), (9.7, 11.6), (13.3, 14.6), (16.6, C + .7))]
    p += [part(b(a - .25, a + .25, k0 - .6, k0 - .1), 0, C) for a in (-3.8, -1.0)]
    # sea side: a solid ground floor, five open arches, the terrace and its balustrade
    p += [part(b(W, E, N, L), 0, F1), part(b(W, E, N, L), 10.6, F2)]
    n = [W + (E - W - 1.0) * i / 5 for i in range(6)]
    p += [part(b(a, a + 1.0, N, N + 1.0), F1, 10.6) for a in n]
    p += [part(b(a + 1.0, a + 1.0 + .7, N + .1, N + .7), 9.6, 10.6) for a in n[:-1]]
    p += [part(b(a - .7, a, N + .1, N + .7), 9.6, 10.6) for a in n[1:]]
    p += [part(b(W, E, N, N + .3), F1, F1 + .9), part(b(W, E, N, N + .35), F2, F3),
          part(b(W, W + .35, N, L), F2, F3), part(b(E - .35, E, N, L), F2, F3), part(b(W, W + .6, N + 1, L), F1, 10.6)]
    # balcony over the door and the stone canopy above it
    m = lambda a0, a1, d: r([(a0, y(a0)), (a1, y(a1)), (a1, y(a1, d)), (a0, y(a0, d))])
    p += [part(m(-6.4, .2, 1.4), 5.3, 6.9), part(m(-6.0, -.2, 1.2), 10.4, 11.0)]
    p += [part(m(a, a + .7, .8), 0, 5.3) for a in (-5.4, -1.5)]
    # two balconies on the lane
    p += [part(b(E, E + 1.2, 12.6, 15.8), 5.3, 6.7), part(b(E, E + 1.2, -15.6, -13.0), 5.3, 6.7)]
    mark = ['###########',
            '#.........#',
            '#.#.#.#.#.#',
            '#.........#',
            '#.#####.#.#',
            '#.#.#.#.#.#',
            '#.#####...#',
            '###########',
            '####.######',
            '##.#.#.##.#',
            '####.######']
    # The front, from the street's east end.
    return {'o': [r([(W, N), (E, N), (E, y(E)), (W, y(W))])], 'p': p, 'v': 325, 'g': mark}
