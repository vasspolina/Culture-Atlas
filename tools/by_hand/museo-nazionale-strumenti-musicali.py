"""Museo Nazionale degli Strumenti Musicali, Palazzina Samoggia, Piazza di Santa Croce in Gerusalemme, Rome: a block of the former "Principe di Piemonte"
barracks (built between 1900 and 1919), a museum since 1974. Three tall storeys under a flat roof, 99 m long, with shallow wings on the garden side and an
open arcade along the ground floor of the other side.

Measured: the outline and the 18.46 m from ground to eaves, the City of Rome's building volumes (2020), laid over the Lazio region's aerial of 2020.
Worked out from photographs: storey levels at about 6.3 and 12.2 m, arches 5.3 m high.
The whole block is the museum's: its own page on the building (museostrumentimusicali.cultura.gov.it/palazzina-samoggia) says that
the ministry's cinema and performance offices, which share the address 9/A, are in the next block, the former Capocci barracks.
Estimated: the depth of the arcade (3.2 m) and its 22 bays of 4.4 m. Left out: the narrow link to the next block of the barracks at the south-east end, and
that block, which is not the museum.

Frame: h.site(30, 41.888323, 12.516974): `along` runs north-north-east, across the block; `out` runs east-south-east, down its length.
"""


def draw(h):
    s = h.site(30, 41.888323, 12.516974)
    b = lambda a0, a1, o0, o1, *a: h.part(s.box(a0, a1, o0, o1), *a)
    plan = lambda e, d: [(d, -52 + e), (d, 46.7 - e), (-11.3 + e, 46.7 - e), (-11.3 + e, 38.4 + e), (-8.8 + e, 38.4 + e), (-9 + e, 8.1 - e), (-11.9 + e, 8.1 - e),
                         (-12.1 + e, -13.2 + e), (-9.3 + e, -13.2 + e), (-9.4 + e, -43.4 - e), (-12.1 + e, -43.4 - e), (-12.2 + e, -52 + e)]
    r = lambda pts, *a: h.part(s.ring(pts), *a)
    n, w = 22, 97.5 / 22
    p = [r(plan(.6, 2.7), 0, 5.4),                       # ground floor behind the arcade
         r(plan(.6, 6), 5.4, 17.7),
         r(plan(0, 6.6), 17.7, 18.46)]                   # cornice and flat roof
    p += [b(5.1, 6, max(-51.4, -51.4 + i * w - .8), min(46.1, -51.4 + i * w + .8), 0, 5.4) for i in range(n + 1)]
    return {
        'o': [s.ring(plan(.6, 6))],
        'p': p,
        'v': 85,
        'g': ['###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#'],
    }
