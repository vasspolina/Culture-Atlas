"""Primorye State Art Gallery, Aleutskaya 12, Vladivostok: the former Russo-Chinese Bank, about 1900.

Two storeys on a high basement, an L of two hipped wings: the long one on Aleutskaya, the shorter one down the lane to
the yard. Near the corner the street front steps forward under a pediment; two shallow bays with plain attics follow to
the south.
Plan: OpenStreetMap (way 102548611) and two Esri pictures. The mapped depth of the north wing, 33 m, includes the wall that
shows below the roof in a leaning picture; both pictures give a roof about 28 m deep, and that is what is drawn, on the
mapped street line. No height is published. The cornice (13 m at the lower, northern corner), the pediment and the storeys
are estimated against the people in two postcards of about 1907 and 1910 (pastvu.com 876214 and 346012); the slopes of the
roof come from the aerial pictures. Seen: the street front from both ends, part of the yard side. The ground is taken as level,
though Aleutskaya climbs to the south. The posts, railings and chimneys of the old roof line are left out.
`along` runs up the street, bearing 14.5; `out` runs into the block, away from the street.
"""


def draw(h):
    s = h.site(14.5, 43.114417, 131.882148)
    part, box = h.part, s.box
    p = [part(box(-28.6, -1, -19, -4.5), 0, 13),            # the street wing
         part(box(-2, 12.7, -19, 9), 0, 13),                # the wing down the lane
         part(box(-7.4, -2, 1.5, 7.5), 0, 11),              # the stair in the angle
         part(box(-29, -1, -19.5, -4.1), 12.4, 15.6, 2.6, 'hipped'),
         part(box(-2.4, 13.1, -19.5, 9.4), 12.4, 16.4, 3.4, 'hipped')]
    # The pedimented bay by the corner, and the two shallow bays with attics.
    p.append(part(box(1.8, 9.4, -21, -12), 0, 13))
    p.append([[box(1.4, 9.8, -21.5, -10)], 12.4, 15.8, 2.8, 'gabled', None, 1])
    p.append(part(box(-13.4, -8.6, -19.7, -18), 0, 14))
    p.append(part(box(-27, -19.5, -19.7, -18), 0, 14))
    mark = ['.......#...',
            '......###..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    o = s.ring([(-28.6, -19), (1.8, -19), (1.8, -21), (9.4, -21), (9.4, -19), (12.7, -19), (12.7, 9), (-2, 9), (-2, 7.5), (-7.4, 7.5),
                (-7.4, 1.5), (-2, 1.5), (-2, -4.5), (-28.6, -4.5)])
    # From across the street, by the lower corner.
    return {'o': [o], 'p': p, 'v': 140, 'g': mark}
