"""Janossy Gallery, Civitas Fortissima ter 5, Balassagyarmat: a one-storey town casino of 1913, now the town gallery, with a
tall pointed roof over its west half and a lower ridge over the east, above steps on the square. Architect Dezso Magos and
the date are as OpenStreetMap gives them.

Sources: the OpenStreetMap outline, the Esri aerial (coarse here and shifted by up to 10 m, but it shows the same two roofs)
and four photographs of the front: straight on (csodalatosmagyarorszag.hu), from the left (orszagut.com), from the right
before the refit (ipoly-taj.hu) and in summer (mkmk.hu). No open height survey covers Hungary, so the heights were solved
from the four photographs together on the mapped plan. Above the foot of the wall: eaves 5.3 m, east ridge 9.0 m, point of
the west roof 11.4 m, right to about half a metre. Twelve steps lead up from the square, about 1.5 m to the foot of the
wall; heights here count from the square. The middle of the front is 8 m wide in the photographs, not the 5.5 m mapped.
Estimated: the low rear annexes, mapped but shown by no photograph but for one edge (4.7 m), and the depth of the steps.
Terrace walls, planting and windows are left out.

`along` runs along the front towards the east-north-east (bearing 62.7), `out` from the square into the plot.
"""


def draw(h):
    s = h.site(62.7, 48.076389, 19.290278)
    EAVE, RIDGE, POINT = 6.8, 10.5, 12.9
    p = []
    # west block under the pointed roof, east wing under the lower ridge
    p.append(h.part(s.box(-9.2, 6.4, 2.8, 19.1), 0, EAVE))
    p.append(h.part(s.box(-9.7, 6.9, 2.3, 19.6), EAVE, POINT, POINT - EAVE, 'pyramidal'))
    p.append(h.part(s.box(6.4, 12.9, 2.8, 12.7), 0, EAVE))
    p.append(h.part(s.box(-1.0, 13.4, 2.3, 13.2), EAVE, RIDGE, RIDGE - EAVE, 'hipped'))
    # the middle of the front, half a metre forward, with a hip of its own
    p.append(h.part(s.box(-2.2, 5.8, 2.2, 3.5), 0, EAVE))
    p.append(h.part(s.box(-2.7, 6.3, 1.7, 11.5), EAVE, RIDGE, RIDGE - EAVE, 'pyramidal'))
    # low annexes at the back
    p.append(h.part(s.box(6.4, 15.6, 12.7, 19.1), 0, 4.7))
    p.append(h.part(s.box(-5.0, 2.0, 19.1, 21.4), 0, 4.7))
    # the steps from the square, in two flights
    n = 6
    for i in range(n):
        o0 = 2.2 - 1.2 - .7 * i - (1.2 if i >= 4 else 0)
        p.append(h.part(s.box(-2.2, 5.8, o0 - (1.9 if i == 3 else .7), o0), 0, 1.8 - .3 * (i + .5)))
    p.append(h.part(s.box(-2.2, 5.8, 1.0, 2.2), 0, 1.8))

    return {
        'o': [s.ring([(-9.2, 2.8), (-2.2, 2.8), (-2.2, 2.2), (5.8, 2.2), (5.8, 2.8), (12.9, 2.8), (12.9, 12.7), (15.6, 12.7),
                      (15.6, 19.1), (2.0, 19.1), (2.0, 21.4), (-5.0, 21.4), (-5.0, 19.1), (-9.2, 19.1)])],
        'p': p,
        'v': 165,
        'g': ['......#....',
              '.....###...',
              '..#######..',
              '.#########.',
              '###########',
              '.#########.',
              '.##.#.#.##.',
              '.##.#.#.##.',
              '.####.####.',
              '...#####...',
              '..#######..'],
    }
