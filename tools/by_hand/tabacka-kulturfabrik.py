"""Tabacka Kulturfabrik, Gorkeho 2, Kosice: two ranges of the old royal tobacco factory around a yard.

The front range (1909, for administration, flats and stores, by the centre's own history page) faces the road that was the
bank of the mill race: two low storeys behind a parapet, with a gate between two raised piers in the middle. A second
range runs back from its north end along the yard, with the bistro's glass lean-to against it. The factory's other
buildings (Strojarenska 1A and 3), the parked yard and the small workshop in the middle are not drawn.

Measured: the plan from OpenStreetMap (ways 51706896 and 51706841), checked on the aerial view.
Estimated: the heights. The parapet (9 m) and the piers (10.3 m) are scaled from the old photograph of the whole front,
53 m long; the yard walls (7.6 to 8 m) from photographs of the yard. No recent photograph of the street front was found,
so the parapet is drawn as it was; the aerial view still shows the two shallow projections at the gate. The low block at
the far end of the yard lies in shadow in the aerial view: its height is a guess.
Seen: the front (old photograph), the yard on three sides, the hall inside, an aerial view.

`along` runs south-south-east with the front (bearing 156.5); `out` runs into the yard. The street is at out = -17.5.
"""


def draw(h):
    s = h.site(156.5, 48.729, 21.2558)
    part, box = h.part, s.box
    yard = 246.5   # the front range's roof falls this way

    p = [
        # The front range: one slope from the parapet down to the yard.
        [[box(-26.3, 9.8, -17.1, -6)], 0, 8.7, .9, 'skillion', yard, 0],
        [[box(9.8, 18, -17.1, -8.5)], 0, 8.7, .7, 'skillion', yard, 0],
        [[box(18, 26.5, -17.1, -4.5)], 0, 8.7, .9, 'skillion', yard, 0],
        part(box(-26.4, 26.5, -17.5, -17), 0, 9),
        # The gate between its two piers.
        part(box(-7.2, -2.6, -18.1, -16.8), 0, 10.3),
        part(box(2.6, 7.6, -18.1, -16.8), 0, 10.3),
        part(box(-2.6, 2.6, -17.6, -16.9), 0, 9.4),
        # The yard range, the slope of its roof turned to the yard as well.
        [[s.ring([(-26, -6), (-12.8, -6), (-12.3, 10), (-11.4, 33), (-11.4, 46.5), (-23.1, 46.5), (-23.4, 38)])], 0, 8.1, .6, 'skillion', 156.5, 0],
        # Machines on its roof, beside the front range.
        part(box(-22.5, -19.5, 2, 7), 7.9, 9.2),
        part(box(-22.5, -20, 9, 13), 7.9, 9),
        # The bistro's lean-to.
        [[s.ring([(-12.3, 10), (-8.7, 9.7), (-7.4, 32.8), (-11.4, 33)])], 0, 4.4, 1, 'skillion', 156.5, 0],
        # The end of the yard.
        part(s.ring([(-23.1, 46.5), (6, 45.5), (6.5, 55.8), (-22.9, 59.2)]), 0, 7),
    ]
    # The parapet's upright ends, as in the old photograph.
    for a0, a1 in ((-26.4, -25.2), (25.3, 26.5)):
        p.append(part(box(a0, a1, -17.6, -16.8), 0, 9.6))

    outline = s.ring([(-26.4, -17.5), (26.6, -17.5), (26.5, -4.5), (18, -4.5), (18, -8.5), (9.8, -8.5), (9.8, -6), (-13, -6),
                      (-12.7, 10), (-8.7, 9.7), (-7.4, 32.8), (-12.2, 33), (-11.8, 46.9), (6, 45.4), (6.5, 55.8), (-22.9, 59.2), (-23.4, 38.2)])
    # The front: the gate between its raised piers.
    mark = ['...#...#...',
            '..###.###..',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.##...##.#',
            '#.##...##.#',
            '####...####']
    return {'o': [outline], 'p': p, 'v': 226, 'g': mark}
