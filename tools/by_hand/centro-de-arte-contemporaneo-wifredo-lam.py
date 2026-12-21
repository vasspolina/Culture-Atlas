"""Centro de Arte Contemporaneo Wifredo Lam: San Ignacio 22 at the corner of Empedrado, Old Havana, beside the Plaza de
la Catedral and facing the cathedral's west side across San Ignacio. An eighteenth-century two-storey stone house, once
the mansion of the Condes de Penalver, ranged round a patio under tiled roofs; given to the centre in 1993.

Sources: the record; EcuRed (address, the Penalver house, six street doors on San Ignacio and Empedrado in 1855, the
1993 handover); OpenStreetMap node 10808668705 (tagged "Centro de arte contemporaneo Wifredo Lam"), which sits on the
house, while the block it stands in is not mapped as a building; Esri aerial imagery, rectified into this frame, which
shows the corner house with hipped red-tiled ranges round a patio of about 9 by 14 m, a wide gallery on its east and
south sides, and a narrower west range; and a Wikimedia Commons photograph down Empedrado from the plaza ("Calles de la
Habana", panoramio), which shows the plain white Empedrado front of two tall storeys, tall barred windows below and
balconies with iron rails above.
Published: the address, the century, two storeys, the patio. Measured from the imagery: the 29 m Empedrado front, the
34 m San Ignacio front, the 36 m depth on the west, the patio and the ranges. Estimated: eaves at 11 m (scaled from the
photograph against the doors and windows), roofs 2.5 m high, the galleries at 9.5 m, the west range at 10.5 m.
`along` runs west-south-west along the Empedrado front (bearing 247.6) and `out` north-north-west into the house, both
from the corner of San Ignacio and Empedrado. The streets are not square: the San Ignacio front leans (along = 0.172
out) and the west wall leans the other way. The pin (along 8.6, out 19.6) is on the San Ignacio range.
"""


def draw(h):
    s = h.site(247.6, 23.1410635, -82.3519083)
    part = h.part
    ring = s.ring

    def east(o):    # the San Ignacio front
        return 0.172 * o

    def west(o):    # the west wall
        return 29.0 + 0.088 * o

    def north(a):   # the north wall
        return 33.7 + 0.102 * (a - 5.8)

    p = []
    # The four ranges round the patio, hipped tile roofs: Empedrado (south), San Ignacio (east), north, and the
    # narrower, lower west range.
    p.append(part(ring([(0, 0), (29, 0), (west(8), 8), (east(8), 8)]), 0, 13.5, 2.5, 'hipped'))
    p.append(part(ring([(0, 0), (11, 0), (11, north(11)), (5.8, 33.7)]), 0, 13.5, 2.5, 'hipped'))
    p.append(part(ring([(11, 24.5), (west(24.5), 24.5), (32.2, 36.4), (11, north(11))]), 0, 13.5, 2.5, 'hipped'))
    p.append(part(ring([(24.5, 8), (west(8), 8), (west(24.5), 24.5), (24.5, 24.5)]), 0, 12.0, 1.5, 'hipped'))
    # The galleries on the east and south sides of the open patio (along 15.5 to 24.5, out 9.8 to 24.5).
    p.append(part(s.box(11, 15.5, 8, 24.5), 0, 9.5))
    p.append(part(s.box(15.5, 24.5, 8, 9.8), 0, 9.5))
    # The ground it covers.
    o = ring([(0, 0), (29, 0), (32.2, 36.4), (5.8, 33.7)])
    # Its mark: the Empedrado front, tiled eave over balconied upper windows, tall barred windows below.
    mark = ['...........',
            '...........',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the corner by the plaza, looking north-west at both street fronts.
    return {'o': [o], 'p': p, 'v': 305, 'g': mark}
