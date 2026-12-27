"""Centro de Arte y Cultura de la UNAH, Comayaguela, the former Hotel Panamericano, built by the Bendeck family in 1940
(El Heraldo) and restored by the university, which opened it in 2012.

Measured: the plan with its two cut corners and the patio, from OpenStreetMap; the roofs from Esri World Imagery, where
the building leans about 5 m east. From a photograph in El Heraldo (15 October 2012), taken from the north-west corner:
three storeys, the taller blank ground floor under a string course, the fins that rise over the parapet, the two
balconies on the cut corner, the open galleries in the middle of the long north front and the canopy over the door.
Estimated: the heights, against a man standing at that corner; the low roof behind the parapet and the raised cover over
the patio, seen only from above. The south and east sides were not seen.
`along` runs east along the north front from its west end, `out` runs south, away from the street.
"""


def draw(h):
    lat, lon = 14.097744, -87.207239
    k = h.site(0, lat, lon).k
    s = h.site(94.96, lat + 14.4 / 111320, lon - 14.7 / k)
    part = h.part
    p = []
    outline = s.ring([(0, 0), (37.0, 0), (40.2, 2.8), (40.6, 26.4), (-2.1, 27.2), (-2.6, 2.4)])
    # The ground floor, then the two upper floors with the galleries cut back in the middle of the front.
    p.append(part(outline, 0, 5.2))
    p.append(part(s.ring([(-.2, -.2), (37.2, -.2), (40.5, 2.7), (40.8, 26.4), (-2.3, 27.2), (-2.8, 2.3)]), 5.2, 5.4))
    p.append(part(s.ring([(0, 0), (13.4, 0), (13.4, 2.4), (23.6, 2.4), (23.6, 0), (37.0, 0), (40.2, 2.8), (40.6, 26.4),
                          (-2.1, 27.2), (-2.6, 2.4)]), 5.4, 12.0))
    p.append(part(s.box(13.4, 23.6, 0, 2.4), 8.0, 9.4))
    p.append(part(s.box(13.4, 23.6, 0, 2.4), 5.4, 6.3))
    p.append(part(s.box(13.4, 23.6, 0, 2.4), 11.4, 12.0))
    p.append(part(s.box(18.2, 18.8, 0, 2.4), 6.3, 11.4))
    # The parapet, as four walls and the two cut corners.
    p.append(part(s.box(0, 37.0, 0, .4), 12.0, 12.9))
    p.append(part(s.ring([(0, 0), (-2.6, 2.4), (-2.3, 2.7), (.3, .3)]), 12.0, 12.9))
    p.append(part(s.ring([(37.0, 0), (40.2, 2.8), (39.9, 3.1), (36.7, .3)]), 12.0, 12.9))
    p.append(part(s.ring([(-2.6, 2.4), (-2.1, 27.2), (-1.7, 27.2), (-2.2, 2.4)]), 12.0, 12.9))
    p.append(part(s.ring([(40.2, 2.8), (40.6, 26.4), (40.2, 26.4), (39.8, 2.8)]), 12.0, 12.9))
    # The low roof and the cover over the patio.
    p.append(part(s.ring([(1, 2), (36.5, 2), (39, 4), (39.2, 25.4), (-.8, 26.2), (-1, 4)]), 12.0, 13.1, 1.1, 'hipped'))
    p.append(part(s.box(9.7, 22.7, 9.7, 17.2), 12.0, 14.0))
    # The fins.
    for a in (0, 4.6, 9.0, 13.4, 23.6, 28.0, 32.4, 37.0):
        p.append(part(s.box(a - .3, a + .3, -.35, .1), 5.4, 13.4))
    for i in range(6):
        t = i / 5
        a, b = -2.6 + .5 * t, 2.4 + 24.8 * t
        p.append(part(s.box(a - .35, a + .1, b - .3, b + .3), 5.4, 13.4))
    # The balconies of the cut corner and the canopy over the door.
    u, v = (-.735, .678), (-.678, -.735)
    at = lambda t, d: (u[0] * t + v[0] * d, u[1] * t + v[1] * d)
    for z in (5.6, 9.4):
        p.append(part(s.ring([at(.3, 0), at(3.2, 0), at(3.2, .9), at(.3, .9)]), z, z + 1.1))
    p.append(part(s.box(15.2, 21.8, -2.2, 0), 3.3, 3.6))
    mark = ['#.#.###.#.#',
            '###########',
            '#..#...#..#',
            '#..#...#..#',
            '###########',
            '#..#...#..#',
            '#..#...#..#',
            '###########',
            '#.##...##.#',
            '#.##...##.#']
    return {'o': [outline], 'p': p, 'v': 145, 'g': mark}
