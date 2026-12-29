"""Museu d'Art de Sabadell, Carrer del Doctor Puig 16: Casa Turull, the house and mill of the wool manufacturer Pere Turull,
a museum since 1980.

A plain three-storey house with an attic stands at the corner of Carrer de les Comedies; its roof ridge runs parallel to
the front. A long three-storey wing of the mill runs back along Carrer de les Comedies.

Sources: the cadastre's street photograph and one other of the front, the national aerial, the cadastre's outline (parcel 5903001,
found by the address), the Catalan 1 m lidar of 2021-23. Measured above the street: eaves 14.0 and 13.4 m, ridge 16.2, corner roof
ridge 16.8, wing 12.0 to 12.7. Estimated: the short step where the two roofs of the house meet. Left out: the walled garden and its sheds.

Frame: h.site(60) at 41.5488, 2.1095: `along` runs from the front to the back of the house, `out` to the right, in metres.
"""


def draw(h):
    s = h.site(60, 41.5488, 2.1095)
    P, r = h.part, s.ring
    main = P(r([(-14.3, -14.9), (7, -14.9), (7, -4.5), (-15.3, -4.5)]), 0, 16.2, 2.4, 'gabled')
    corner = P(r([(-13.6, -21), (9.1, -21), (9.1, -14.9), (-14.3, -14.9)]), 0, 16.8, 2.8, 'gabled')
    main[6] = corner[6] = 1        # both ridges run parallel to the front
    wing = P(r([(9.1, -21), (53.7, -21), (53.7, -15.3), (9.1, -15.3)]), 0, 12.7, 0.7, 'gabled')
    o = [(-13.6, -21), (53.7, -21), (53.7, -15.3), (9.1, -15.3), (9.1, -14.9), (7, -14.9), (7, -4.5), (-15.3, -4.5), (-14.3, -14.9)]
    return {'o': [r(o)], 'p': [main, corner, wing], 'v': 84, 'g': [
        '...........',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '##.##.##.##',
        '##.##.##.##',
        '###########',
        '##.##.##.##',
        '##.#...#.##',
        '##.#...#.##',
        '####...####']}
