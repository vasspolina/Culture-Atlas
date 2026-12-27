"""Novgorod State Museum-Reserve, main building: the former Government Offices (Prisutstvennye Mesta), Novgorod Kremlin.

A long yellow two-storey house on a low basement, across the middle of the kremlin and facing the Millennium of Russia
monument: 132 m of front with a stepped attic over the middle, a red hipped roof, and three wings running back from it.
The museum's exhibitions of history and icons are here. Only this building is drawn, not the kremlin walls or the
churches, which the museum also keeps.

Sources: OpenStreetMap way 27275134 (the outline); photographs of the front from the monument (novgorodmuseum.ru); Esri
World Imagery for the roof. Built 1783-1786, architect V. S. Polivanov (web search result, not checked further).
Measured: the outline (132.2 m front, 18.2 m deep, wings 35.6 m from the front). Read off the front photograph, scaled by
the door and the storeys: cornice 9.8 m, top of the attic 12.5 m, ridge about 14 m; about a metre of doubt. The attic's
width (26 m) is from the aerial picture. Estimated: the steps' size.

`along` runs down the front from its west end (bearing 116); `out` goes back through the building.
"""


def draw(h):
    c = h.site(0, 58.520601, 31.274847).at(36.9, -58.8)
    s = h.site(116.1, c[1], c[0])
    P = h.part
    L, M, D, W, E = 132.2, 66.1, 18.2, 35.6, 9.8
    out = s.ring([(0, 0), (L, 0), (L, W), (119.7, W), (119.7, D), (76.2, D), (76.2, W), (63.4, W), (63.4, D),
                  (13.1, D), (13.1, W), (0, W)])
    p = [P(out, 0, E)]
    p.append(P(s.box(-0.5, L + 0.5, -0.5, D + 0.5), E, 14.0, 4.0, 'hipped'))
    for a0, a1 in ((-0.5, 13.6), (62.9, 76.7), (119.2, L + 0.5)):
        p.append(P(s.box(a0, a1, 6.0, W + 0.5), E, 13.1, 3.1, 'hipped'))
    # the middle of the front stands a little forward, under its stepped attic
    p += [P(s.box(M - 17, M + 17, -0.6, 0.4), 0, E), P(s.box(M - 17, M + 17, -0.6, 0.6), E, 10.9),
          P(s.box(M - 13, M + 13, -0.4, 1.0), 10.9, 12.5)]
    # the roof that runs back from the attic
    p.append(P(s.box(M - 11, M + 11, 1.0, 5.0), 10.0, 12.2))
    # steps to the door, with the two lions' plinths
    p += [P(s.box(M - 5, M + 5, -2.2, -0.6), 0, 1.5), P(s.box(M - 5, M + 5, -3.4, -2.2), 0, 0.8),
          P(s.box(M - 6.6, M - 5, -3.6, -0.6), 0, 1.8), P(s.box(M + 5, M + 6.6, -3.6, -0.6), 0, 1.8)]
    # chimneys seen from above
    for a, o in ((12, 11.5), (47, 11.0), (59, 11.5), (72, 11.5), (109, 11.5)):
        p.append(P(s.box(a - 0.5, a + 0.5, o - 0.5, o + 0.5), 12.6, 14.6))
    return {
        'o': [out],
        'p': p,
        'v': 214,
        'g': ['...#####...',
              '..#######..',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '#####.#####',
              '...#####...'],
    }
