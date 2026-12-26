"""Museo Correr, Venice: the Ala Napoleonica that closes Piazza San Marco on the west (Giuseppe Maria Soli and others,
from 1807) and the Procuratie Nuove along its south side (Vincenzo Scamozzi, from 1582), whose upper floors the museum's
rooms run through.

Plan: OpenStreetMap's building parts, a corner at a time. Heights: read off "Ala Napoleonica Procuratie.jpg" (Wikimedia
Commons, seen square on from the piazza) with the 58 m front as the scale: the relief attic at about 20 m, the
Procuratie Nuove at about 25 m, which is also OpenStreetMap's figure. The two-slope copper roof behind the attic, the
courts and the tiled ridges are from "Markusplatz Aug 2020 1.jpg", "Veduta aerea di Piazza San Marco.jpg" and satellite
imagery; the ballroom's ridge (22.5 m) and the lean-to at the north end are estimates. The Procuratie Vecchie, the
Marciana library beyond along = 132 and the houses to the north are not the museum and are left out.
`along` runs east up the piazza from the inner corner of the two wings, `out` runs south to the royal gardens.
"""


def draw(h):
    s = h.site(68, 45.4332, 12.3376)
    p = []

    def add(pts, base, top, roof=0, shape='', d=None):
        q = h.part(s.ring(pts), base, top, roof, shape)
        q[5] = d
        p.append(q)

    def box(a0, a1, o0, o1, *r):
        add([(a0, o0), (a1, o0), (a1, o1), (a0, o1)], *r)

    # The Ala Napoleonica: the arcaded front with its attic, the front roof falling to it, the ballroom range behind.
    add([(-4.8, -24.1), (-3.6, -24.1), (-1.9, -88), (-3.1, -88)], 0, 20)
    add([(-9.4, -24.2), (-4.8, -24.1), (-3.1, -88), (-7.2, -92.9)], 0, 20, 1.5, 'skillion', 68)
    add([(-21.6, -24.3), (-9.4, -24.2), (-7.4, -80), (-20, -80.4)], 0, 22.5, 2.5, 'gabled')
    add([(-19.2, -80.4), (-7.4, -80), (-7, -92.9), (-14.7, -93.3)], 0, 14, 3, 'skillion', 248)
    box(-4.1, 0.1, -29.8, -24, 0, 17)
    # The block at the south-west corner that ties the two wings together.
    add([(-22.9, 4.4), (-21.7, -24.3), (-14.6, -24.3), (-15.4, 4.6)], 0, 24, 2, 'gabled')
    box(-14.7, 0, -24, -13.5, 0, 23.5, 1.5, 'gabled')
    add([(-15.2, -3.5), (-1.2, -3.2), (-1.4, 5.6), (-15.4, 4.5)], 0, 23.5, 1.5, 'gabled')
    box(-14.8, -8, -13.6, -3.4, 0, 22)
    # The Procuratie Nuove: the long range on the piazza, the range on the gardens, and the wings between the courts.
    add([(0.1, -29.7), (132.4, -28.6), (132.3, -11.9), (-0.1, -13.5)], 0, 25.5, 3, 'gabled')
    add([(-1.2, -3.2), (102.4, -1.4), (102.1, 13.1), (-1.4, 5.6)], 0, 25, 3, 'gabled')
    for a0, a1 in ((3.7, 12.2), (22.5, 31)):
        box(a0, a1, -13.2, -2.5, 0, 23.5, 1.5, 'gabled')
    box(41.4, 49.4, -12.9, -2.3, 0, 22)
    box(60.3, 68.2, -12.8, -2, 0, 22)
    box(79, 87.5, -12.4, -1.8, 0, 23.5, 1.5, 'gabled')
    box(105.5, 117.3, -12.2, -0.4, 0, 25, 3, 'hipped')
    box(102.4, 132.1, -1.2, 3, 0, 12)
    o = s.ring([(-3.6, -29.8), (132.4, -28.6), (132.1, 3), (102.4, 3), (102.1, 13.1), (-1.4, 5.6), (-22.9, 4.4), (-20, -80.4),
                (-19.2, -83.5), (-14.7, -93.3), (-7, -92.9), (-1.9, -88)])
    # Its mark: the Napoleonic front, relief attic over two rows of arches.
    mark = ['###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the piazza, looking west at the Napoleonic front with the Procuratie Nuove on the left.
    return {'o': [o], 'p': p, 'v': 248, 'g': mark}
