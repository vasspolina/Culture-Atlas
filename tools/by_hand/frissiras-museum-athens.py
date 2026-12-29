"""Frissiras Museum, Plaka, Athens: two town houses on Monis Asteriou Street with a hotel between them, not joined.
No. 7, at the corner of Tsatsou Street, is the one it is known by: a round two-tier corner turret under a wide tiled cornice, between
two wings with pediments, a higher block behind and a second round tower at the back that rises above everything. No. 3 is a plain
three-storey house of five windows.

Plan: OpenStreetMap's outlines (ways 177282540 and 177282541), checked against Esri's aerial.
Heights: solved from photographs, scaled by those outlines. No. 7, from two views of the corner: belt cornice 7.1 m, wing eaves 12.0,
pediment tops 13.6, turret cornice 13.2, good to about 0.5 m; the back tower (17.1) is scaled on them from a photograph of the rear.
No. 3, from four photographs: string courses 3.5 and 6.6, tiled eaves 10.3, good to about 0.3 m.
Estimated: how far back the roofs of the wings run, the low glazed bay at the east end (7.0), the slope of No. 3's roof and the
height of the flat glass roof behind it.
Left out: roof ornaments, pilasters, balconies, railings, the outside spiral stair, the entrance canopy.

No. 7's frame: `along` runs south-east down Monis Asteriou Street, `out` south-west towards it. No. 3's frame: `along` the same way
from its north-west corner, `out` into the street.
"""


def draw(h):
    P = h.part
    s = h.site(148, 37.97210, 23.73258)
    C = (-2.9, 6.0)
    p = []
    # the corner turret: plinth and ground floor, belt cornice, upper floor, wide cornice
    p += [P(s.circle(*C, 3.15), 0, 6.8), P(s.circle(*C, 3.4), 6.8, 7.1), P(s.circle(*C, 3.0), 7.1, 12.6), P(s.circle(*C, 3.65), 12.6, 13.2)]
    # the wing on Monis Asteriou Street, its pediment towards the street
    p.append(P(s.box(0, 7.9, 3.0, 9.4), 0, 11.8))
    q = P(s.box(-.3, 8.2, 3.0, 9.8), 11.8, 13.6, 1.6, 'gabled')
    q[5] = 148
    p.append(q)
    # the wing on Tsatsou Street, its pediment towards that street
    f, g = (.389, -.921), (.921, .389)            # along its front; inwards

    def L(u, v):
        return (-5.3 + f[0] * u + g[0] * v, 2.6 + f[1] * u + g[1] * v)
    p.append(P(s.ring([L(0, 0), L(7.5, 0), L(7.5, 5), L(0, 5)]), 0, 11.8))
    q = P(s.ring([L(-.3, -.4), L(7.8, -.4), L(7.8, 5), L(-.3, 5)]), 11.8, 13.6, 1.6, 'gabled')
    q[5] = 81
    p.append(q)
    # the higher block between and behind the wings
    body = [L(3.6, 5), L(7.0, 4.4), (2.1, -2.4), (4.6, -3.6), (8.6, .5), (8.6, 3.6), (7.9, 3.6), (7.9, 4.2), (-.6, 4.2)]
    p.append(P(s.ring(body), 0, 13.0))
    # the round tower at the back
    T = (7.1, -2.2)
    p += [P(s.circle(*T, 2.4), 0, 12.7), P(s.circle(*T, 2.7), 12.7, 13.2), P(s.circle(*T, 2.15), 13.2, 17.1)]
    # low bay at the east end
    p.append(P(s.ring([(7.9, 3.9), (11.6, 3.7), (11.7, 8.5), (7.9, 8.9)]), 0, 7.0))
    o7 = [(-.4, 9.4), (-2.9, 9.2), (-5.4, 7.9), (-6.05, 6), (-5.6, 4.4), L(0, 0), L(7.5, 0), (2.1, -2.4), (4.9, -3.3), (7.1, -4.6), (9.4, -2.9), (9.4, -1.4), (8.6, .5),
          (8.6, 3.8), (11.6, 3.7), (11.7, 8.5), (7.9, 8.9), (7.9, 9.4)]

    # No. 3
    w = h.site(90, 37.97227778, 23.73219444)
    c = w.at(.1, -1.6)
    t = h.site(135, c[1], c[0])
    A, B, D, E = [t.of(w.at(*x)) for x in ((.1, -1.6), (8.1, 6.4), (13.7, 2.8), (6.6, -6.0))]

    def mid(a, b, k):
        return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
    k = .7
    M, N = mid(A, E, k), mid(B, D, k)
    p.append(P(t.ring([A, B, N, M]), 0, 9.9))
    q = P(t.ring([(A[0] - .15, A[1] + .5), (B[0] + .15, B[1] + .5), N, M]), 9.9, 11.4, 1.1, 'gabled')
    q[5] = 45
    p.append(q)
    p.append(P(t.ring([M, N, D, E]), 0, 9.6))
    return {'o': [s.ring(o7), t.ring([A, B, D, E])], 'p': p, 'v': 103,
            'g': ['...#####...',
                  '..#######..',
                  '...#.#.#...',
                  '...#.#.#...',
                  '.#.#####.#.',
                  '##.#####.##',
                  '##.#.#.#.##',
                  '###########',
                  '#.##.#.##.#',
                  '###########']}
