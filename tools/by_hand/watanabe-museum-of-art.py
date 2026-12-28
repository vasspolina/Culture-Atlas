"""Watanabe Museum of Art, Tottori: one large hall by the pond, with a deep red roof sloping down over a glass front on
the car-park side and round the west end, and a long canopy to the door.

Outline from OpenStreetMap; the edges of the roofs and of the canopy from the aerial picture of Japan's mapping agency.
Measured: the height, 11.1 m, in the city's 3D model (Project PLATEAU, 2020), taken here for the ridge and the pale roof behind it.
Estimated from two photographs of the front (the museum's site, a visitor's on Fortravel): eaves 5 m, 3.3 m over the
door, canopy 4.6 m. The pond side was seen only from above; the pale roof is drawn flat.
No source named the architect. `along` runs east-north-east (58 degrees) with the front, `out` runs away from it,
to the pond.
"""


def draw(h):
    s = h.site(58, 35.52080556, 134.22730556)

    def slope(pts, base, top, fall, bearing):
        q = h.part(s.ring(pts), base, top, fall, 'skillion')
        q[5] = bearing
        return q

    p = [
        # The glazed walls under the eaves, and the hall.
        h.part(s.ring([(-22.6, -17), (27, -17), (27, 30), (-23, 30), (-27, 26), (-27, -13)]), 0, 5),
        h.part(s.ring([(-20.5, -9.5), (27.9, -9.5), (27.9, 30.2), (-23.5, 30.2)]), 5, 11.1),
        # The red roof: the front, the west end, and its lower edge over the door.
        slope([(-20.5, -9.5), (27.9, -9.5), (27.9, -18.4), (-23.3, -18.4), (-25.8, -16)], 4.7, 11.1, 6.1, 328),
        slope([(-20.5, -9.5), (-25.8, -16), (-28.3, -13.5), (-28.3, 26.5), (-24, 30.2), (-23.5, 30.2)], 4.7, 11.1, 6.1, 242.4),
        slope([(-12, -18.4), (8, -18.4), (5.8, -21.2), (-9.9, -21)], 3, 4.9, 1.7, 328),
        h.part(s.box(-11, 7, -19.5, -17), 0, .9),
        # The canopy.
        h.part(s.box(-9.4, -4.9, -40.2, -21), 3.6, 4.6),
    ]
    for o in (-39.2, -33.4, -27.6, -22):
        for a in (-8.7, -5.6):
            p.append(h.part(s.circle(a, o, .35, 10), 0, 3.6))
    o1 = s.ring([(28, -18.4), (28, 30.2), (-24, 30.2), (-28.3, 26.5), (-28.3, -13.5), (-23.3, -18.5), (-12.1, -18.5), (-9.9, -21), (5.8, -21.2), (8, -18.4)])
    mark = ['..#######..',
            '.#########.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [o1, s.box(-9.4, -4.9, -40.2, -21)], 'p': p, 'v': 125, 'g': mark}
