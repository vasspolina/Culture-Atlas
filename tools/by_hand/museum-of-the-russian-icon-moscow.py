"""Museum of the Russian Icon, 3 Goncharnaya Street, buildings 1 and 3, Moscow.

Two houses side by side on the slope of Shvivaya Gorka: a two-storey one with a low roof, and a narrow four-storey one
whose street front ends in a round corner bay that starts above the ground floor and rises over the roof as a little
turret with a dome.

Sources: OpenStreetMap ways 151077489 (building 3, the museum) and 116966548 (building 1); photographs of the street front
from 1980, 1989 and 1997 (pastvu.com 9905, 84000, 57651); Esri World Imagery of 2022, 2024 and 2025, which shows the
turret and the low house still there and the taller house's roof now a flat ribbed deck. No recent street photograph was
found, so what the rebuilding of about 2010 changed on the front is not known.
Measured: the outlines (OSM). Read off the 1980 photograph by counting storeys (3.8 m each over a half-basement): cornice
13.6 m, turret 16.6 m; the low house 8.2 m to the eaves. About a metre of doubt. Estimated: the turret's radius (1.9 m),
the roof boxes over the yard.

`along` runs down the street front, south-eastwards (bearing 138); `out` goes back from the street.
"""


def draw(h):
    g = h.site(0, 55.74631, 37.64556)
    P = h.part
    tall = g.ring([(n, e) for e, n in [(-3.9, -9.6), (5.1, -19.5), (18.5, -8.7), (22.5, -6.0), (13.3, 5.0), (6.4, -1.0),
                                       (4.8, 0.9), (2.3, -1.3), (4.0, -3.2)]])
    low = g.ring([(n, e) for e, n in [(-3.9, -9.6), (2.4, -3.6), (-3.6, 2.7), (0.0, 6.1), (-4.5, 10.8), (-7.9, 7.5),
                                      (-11.1, 10.9), (-17.5, 4.9)]])
    c = g.at(-9.6, -3.9)
    s = h.site(137.7, c[1], c[0])          # origin where the two fronts meet; `out` is negative away from the street
    H, L = 13.6, 13.4
    p = [P(tall, 0, H), P(low, 0, 8.2)]
    p.append(P(s.box(-20.1, 0, -9.2, 0.4), 8.2, 9.9, 1.7, 'hipped'))
    # cornice and parapets of the tall house
    p += [P(s.box(0, L - 2.5, -0.5, 0.35), H - 0.4, H + 0.3), P(s.box(0, 0.4, -8.5, -0.5), H, H + 0.9),
          P(s.box(L - 0.4, L, -16.5, -2.5), H, H + 0.9), P(s.box(3.6, 7.6, -0.5, 0.2), H + 0.3, H + 1.5)]
    # the ribbed deck: a few of its beams
    for i in range(5):
        p.append(P(s.box(1.5 + i * 2.3, 1.8 + i * 2.3, -16.0, -1.5), H, H + 0.5))
    # the corner bay, from above the ground floor to the turret
    a, o, r = L - 1.9, -0.6, 1.9
    p += [P(s.circle(a, o, r * 0.7, 20), 4.6, 5.4), P(s.circle(a, o, r, 24), 5.4, 14.4), P(s.circle(a, o, r + 0.25, 24), 14.4, 14.7),
          P(s.circle(a, o, r - 0.1, 24), 14.7, 16.3), P(s.circle(a, o, r + 0.2, 24), 16.3, 16.6),
          P(s.circle(a, o, r - 0.1, 24), 16.6, 17.8, 1.2, 'dome')]
    # two pale boxes above the yard side
    p += [P(s.box(2.2, 5.0, -10.4, -7.8), H, H + 1.8), P(s.box(5.6, 8.4, -9.6, -7.0), H, H + 1.2)]
    return {
        'o': [tall, low],
        'p': p,
        'v': 78,
        'g': ['.........#.',
              '........###',
              '.....######',
              '.....#.#.##',
              '.....######',
              '.....#.#.##',
              '###########',
              '#.#.##.#.##',
              '######.#.#.',
              '#.#.######.',
              '##########.'],
    }
