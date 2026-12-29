"""Vajda Museum, Hunyadi utca 1, Szentendre: a long gabled house below the Serbian cathedral, blank to the lane, with its
windows and a covered wooden stair landing on the garden behind.

Sources: the OpenStreetMap outline (23 x 8 m, the same size as the roof in the Esri aerial, which leans), and photographs of
the street gate and south gable (gotravel.hu, dunakanyar.hu) and of the garden side (szallas.hu, iranyszentendre.hu,
museum.hu). No open height survey covers Hungary, so the heights were solved from three garden photographs together on the
mapped plan: eaves about 4.7 m and ridge about 8.8 m above the garden. The street at the gate lies about 1 m higher (six
steps lead down), and heights here count from the street: eaves 3.7 m, ridge 7.8 m, right to about 0.8 m. A second check, the
lane wall against its door, gave 3.3 to 3.7 m. The garden side therefore shows about a metre less wall than it has.
Estimated: the size of the wooden landing (4.7 x 3.4 m, from the aerial) and the north gable, which no photograph shows.
The gate wall beside the house, windows and chimney are left out.

`along` runs up the lane towards the north (bearing 352.5), `out` across the house towards the garden in the east.
"""


def draw(h):
    s = h.site(352.5, 47.668722, 19.076389)
    p = []
    # the house and its roof, which overhangs the garden wall
    p.append(h.part(s.box(-10.7, 12.2, -3.0, 5.0), 0, 3.7))
    p.append(h.part(s.box(-10.7, 12.2, -3.3, 5.5), 3.7, 7.8, 4.1, 'gabled'))
    # the wooden landing at the garden door, on its wall, and the steps up to it
    p.append(h.part(s.box(7.5, 12.2, 5.0, 8.4), 0, 1.1))
    for a, o in ((7.7, 6.5), (7.7, 8.2), (9.85, 8.2), (12.0, 8.2)):
        p.append(h.part(s.box(a - .12, a + .12, o - .12, o + .12), 1.1, 3.1))
    q = h.part(s.box(7.2, 12.5, 5.0, 8.7), 3.1, 3.7, .5, 'skillion')
    q[5] = 82.5
    p.append(q)
    for i in range(4):
        p.append(h.part(s.box(7.5 - .35 * (i + 1), 7.5 - .35 * i, 5.0, 6.4), 0, 1.1 - .24 * (i + .5)))

    return {
        'o': [s.ring([(-10.7, -3.0), (-10.7, 5.0), (7.5, 5.0), (7.5, 8.4), (12.2, 8.4), (12.2, -3.0)])],
        'p': p,
        'v': 305,
        'g': ['...........',
              '..#........',
              '.########..',
              '###########',
              '###########',
              '###.#.#.###',
              '###.#.#.#.#',
              '#########.#',
              '#########.#'],
    }
