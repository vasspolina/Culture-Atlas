"""Kuboso Memorial Museum of Arts, Izumi: the main building (1982), the new wing (opened April 1998) and the round hall.

Low white buildings under grey tiled roofs, strung along a garden: the new wing with the entrance on the avenue, the
egg-shaped concert hall in the trees, and the main building beyond it. The museum's own site plan (ikm-art.jp) says which
is which. From photographs of the entrance (walkerplus.com, artagenda.jp) and of both gardens (ikm-art.jp) and two aerial
pictures (the Geospatial Information Authority of Japan and Esri), between which the roofs are placed. OpenStreetMap maps only
the new wing. The city's 3D model (Project PLATEAU, 2023) gives the middle height of the roofs: 7.1 m for the new wing,
9.1 m for the hall and 11.2 m for the main building, the last two above the stream they stand over. Estimated from these and
the photographs: eaves 3.8 m and ridges 7.3 to 9 m on the new wing, 9.5 m on the main building, 9 m for the hall. The hall was seen
only from above. The covered paths, the tea houses, the citizens' gallery and the small roof vents are left out.
`along` runs 97 degrees (the avenue) for the new wing and the hall, 74 degrees for the main building; the ground is drawn flat.
"""
import math


def draw(h):
    n = h.site(97, 34.44506, 135.4533)
    m = h.site(74, 34.44665, 135.4532)
    k = h.site(97, 34.44618, 135.45315)

    def egg(a, o, ra, ro, turn, count=36):
        c, d = math.cos(math.radians(turn)), math.sin(math.radians(turn))
        t = [2 * math.pi * i / count for i in range(count)]
        return k.ring([(a + ra * math.cos(x) * c - ro * math.sin(x) * d, o + ra * math.cos(x) * d + ro * math.sin(x) * c) for x in t])

    def house(ring, eave, ridge):
        return h.part(ring, 0, ridge, round(ridge - eave, 2), 'gabled')

    p = [
        # The new wing: the long front, with the lower entrance roof and its porch between two higher ones.
        house(n.box(-39, -8.3, -2, 13.8), 3.8, 9),
        h.part(n.box(-8.3, -.7, -1, 9.5), 0, 3.4),
        [[n.box(-8.3, -.7, -1.4, 13)], 3.4, 7.3, 3.9, 'gabled', 187, 0],
        h.part(n.box(-8.5, -.5, 12.4, 14.8), 3, 3.4),
        h.part(n.box(-7.6, -7.2, 13.8, 14.2), 0, 3),
        h.part(n.box(-1.8, -1.4, 13.8, 14.2), 0, 3),
        [[n.box(-.7, 15.5, -2, 14)], 0, 9, 5.2, 'gabled', 187, 0],
        house(n.box(15.5, 34.8, -1.6, 12.8), 3.8, 8.6),
        # Its north range, the lounge roof that crosses between them, and the service range behind.
        house(n.box(-.5, 34.4, -20.4, -6), 3.8, 9),
        house(n.box(-.3, 15.7, -17, 6), 3.8, 9),
        house(n.box(2, 12.5, -39, -20.4), 3.8, 7),
        # The concert hall: the egg and the lobby against it.
        h.part(egg(4, 12.5, 15.5, 10.8, 14), 0, 9, 6.5, 'dome'),
        h.part(egg(-4, 4, 7.5, 6.5, 0), 0, 6, 3.5, 'dome'),
        # The main building: north range, middle, south range and its lower end.
        house(m.box(11.5, 25, -36, -5), 4.5, 9.5),
        h.part(m.box(14, 20, -5, -1), 0, 3.6),
        house(m.box(2, 21, -1, 37), 4.5, 9.5),
        house(m.box(-20, 12, 23.3, 38.5), 4.5, 9.5),
        house(m.box(-34.5, -20, 31, 40), 3.6, 7),
    ]
    o = n.ring([(-39, -2), (-39, 13.8), (34.8, 13.8), (34.8, -2), (15.7, -2), (15.7, -6), (34.4, -6), (34.4, -20.4), (12.5, -20.4), (12.5, -39), (2, -39), (2, -20.4), (-.5, -20.4), (-.5, -2)])
    main = m.ring([(2, -1), (2, 23.3), (-20, 23.3), (-20, 31), (-34.5, 31), (-34.5, 40), (-20, 40), (-20, 38.5), (12, 38.5), (12, 37), (21, 37), (21, -1), (20, -1), (20, -5), (25, -5), (25, -36), (11.5, -36), (11.5, -5), (14, -5), (14, -1)])
    mark = ['.##.....##.',
            '####...####',
            '###########',
            '###########',
            '#.#######.#',
            '#.#.....#.#',
            '#.#.....#.#']
    return {'o': [o, egg(4, 12.5, 15.5, 10.8, 14), main], 'p': p, 'v': 345, 'g': mark}
