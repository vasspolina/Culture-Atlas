"""Historic Dockyard Museum (Falkland Islands Museum and National Trust), Ross Road, Stanley.

A yard of small buildings on the harbour. The largest is the Central Store (built 1843-44, MercoPress), two storeys and
an attic clad in shingles, a gable with an outside stair facing the yard; the museum opened in it in September 2014.
West of it the Diamond Jubilee building, low green gabled wings with one white gable to the yard. Round the yard: the old
telephone exchange, the row of the shop, wash-house and cafe, the printing office, the smithy, the gaol, the boathouse,
and two crossed anchors on a round stone base.

Which building is which: the museum's own illustrated site plan. Plan: OpenStreetMap's outlines (ways 210850645,
210850641, 211749550, 211749555, 211749556, 211749558, 685446499, 454781710). Roof forms: the museum's drone view from
the harbour. The anchors' place was worked out from that view.
Estimated: every height, from doors, storeys and widths in the photographs: Store eaves 5.6 m and ridge 9.3 m, the
others 3.5 to 6.3 m.
Left out: the government offices along Ross Road, the public toilets, the huts just south of the Store.

`along` runs north to the water with the Store's long side, `out` runs east; metres from the pin.
"""


def draw(h):
    s = h.site(7.3)
    part, box = h.part, s.box
    p = []

    def house(a0, a1, o0, o1, eave, top, ridge):
        """Walls and a gabled roof; ridge 'n' runs north-south, 'e' east-west."""
        long_n = (a1 - a0) >= (o1 - o0)
        p.append([[box(a0, a1, o0, o1)], 0, top, round(top - eave, 1), 'gabled', None, 0 if long_n == (ridge == 'n') else 1])

    # The Central Store and the outside stair to the first floor.
    house(-12.8, 9.2, -6.6, 3.6, 5.6, 9.3, 'n')
    p.append(part(box(9.2, 11, -4.4, .6), 2.6, 2.9))
    p.append(part(box(10.9, 11, -4.4, .6), 3.6, 3.8))
    for o in (.4, -2, -4.4):
        p.append(part(box(10.8, 11, o, o + .2), 0, 3.8))
    for i in range(6):
        p.append(part(box(9.5, 10.9, -5.1 - .7 * i, -4.4 - .7 * i), 0, round(2.6 - .4 * i, 1)))
    # The Diamond Jubilee building: the spine and its white gable to the yard, two links to the Store, the west wing.
    house(-11.6, 2, -22.4, -13.4, 2.9, 5.8, 'n')
    house(2, 11.7, -21.8, -13, 2.9, 5.8, 'n')
    house(2.4, 8.9, -15, -6.7, 2.7, 4.7, 'e')
    house(-11, -4.4, -15, -6.7, 2.7, 4.7, 'e')
    house(-5.5, 3.5, -25.4, -17, 2.9, 5.6, 'e')
    # The telephone exchange, with its chimney.
    house(14.5, 23.4, -20.7, -16.4, 2.5, 4.2, 'n')
    p.append(part(box(16.6, 17.3, -18.9, -18.2), 3.6, 5))
    # Shop, wash-house and cafe in one slanting row.
    (a0, o0), (a1, o1) = (24.8, -14.7), (36.8, -1.8)
    da, do = (21.3 - 24.8), (-11.5 + 14.7)
    for f0, f1, eave, top in ((0, .36, 2.6, 4.2), (.36, .66, 2.4, 3.9), (.66, 1, 2.3, 3.8)):
        q0, q1 = (a0 + (a1 - a0) * f0, o0 + (o1 - o0) * f0), (a0 + (a1 - a0) * f1, o0 + (o1 - o0) * f1)
        r = s.ring([q0, q1, (q1[0] + da, q1[1] + do), (q0[0] + da, q0[1] + do)])
        p.append([[r], 0, top, round(top - eave, 1), 'gabled', None, 0])
    # Printing office; smithy and its lower gear shed; gaol, the taller half to the south; boathouse with a chimney.
    house(28.6, 38, 11.4, 18, 2.7, 4.8, 'n')
    house(14.1, 21.6, 21.8, 33, 2.8, 5.3, 'e')
    house(15, 21, 33, 36.3, 2.3, 4.2, 'e')
    house(-2, 10.9, 14.2, 19.8, 3.2, 5.4, 'n')
    house(-7.6, -2, 13.8, 20, 3.8, 6.3, 'n')
    house(8.7, 19.5, 38.6, 45.7, 3.1, 6, 'n')
    p.append(part(box(15.4, 16.2, 39.6, 40.4), 3.6, 6.8))
    # The anchors: base, and two shanks leaning together.
    p.append(part(s.circle(19, 6.7, 2.4, 20), 0, .8))
    for i in range(5):
        for side in (-1, 1):
            o = 6.7 + side * (1.5 - .3 * i)
            p.append(part(box(18.8, 19.2, o - .25, o + .25), round(.8 + .8 * i, 1), round(1.6 + .8 * i, 1)))
    outline = [box(-12.8, 9.2, -6.6, 3.6)]
    # The Store's gable to the yard: attic window, first-floor door and windows, the stair falling to the right.
    mark = ['.....#.....',
            '....###....',
            '...##.##...',
            '..#######..',
            '.#########.',
            '.#.##.##.#.',
            '.#.##.##.#.',
            '.##########',
            '.#.##.##.##',
            '.#.##.##.##']
    return {'o': outline, 'p': p, 'v': 200, 'g': mark}
