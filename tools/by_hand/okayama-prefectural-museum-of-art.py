"""Okayama Prefectural Museum of Art, Okayama: tiled halls behind a lower stone wing, with a stone tower at the corner.

By Shin'ichi Okada's office, built 1987, four storeys above ground (Agency for Cultural Affairs survey of modern
buildings). A long tiled hall lines the street on the east, a second one runs west from it, and the stone wing in front
of that closes the entrance square on the west. The outline is OpenStreetMap's, which agrees with the city's 3D model
(Project PLATEAU, 2025); that model gives the highest point, 26.9 m, taken here as the tower. Estimated from two photographs of the
south-east corner and the national aerial: the tiled halls (23 m), the stone wing (14 m), the north end (14 m), the
shape of the tower's top, the raised roof box, the skylight and the recessed ground floor on the street. The steps
and the granite walls of the square are left out.
`along` runs east (84.3 degrees) towards the street; `out` runs south.
"""


def draw(h):
    s = h.site(84.3, 34.66777778, 133.93)
    hall = [(-49.3, -14.5), (-20.6, -20), (-16.7, -20.9), (-13.7, -5.2), (4.1, -8.6), (7.8, -9.3), (7.8, 2), (-44.2, 12.1)]
    wing = [(-44.2, 12.1), (7.8, 2), (11.4, 26.6), (-38.6, 36.2)]
    p = [
        h.part(s.ring(hall), 0, 23),
        h.part(s.ring(wing), 0, 14),
        h.part(s.ring([(-13, 8.5), (-7, 7.3), (-4, 22.3), (-10, 23.5)]), 14, 16.5, 2.5, 'gabled'),   # the skylight
        # The street hall: walls set back at the ground, the tiled box above.
        h.part(s.ring([(7.8, -48), (27, -48), (27, -1), (7.8, -1)]), 0, 5.5),
        h.part(s.ring([(7.8, -48), (30.2, -48), (30.2, 1), (7.8, 1)]), 5.5, 23),
        h.part(s.box(7.8, 30.2, -56.6, -48), 0, 14),
        h.part(s.box(16, 27, -15, -8), 23, 25.5),
        # The low link north of the second hall.
        h.part(s.ring([(1.7, -21.2), (6.7, -29.4), (7.8, -29.4), (7.8, -9.3), (4.1, -8.6)]), 0, 14),
        # The corner tower, open under its east half.
        h.part(s.ring([(15.4, 1), (15.4, 7.8), (15.8, 9.9), (21, 8.9), (21, 1)]), 0, 22.4),
        h.part(s.ring([(21, 1), (21, 8.9), (26.2, 7.9), (24.8, 1)]), 5.5, 20.5),
        h.part(s.ring([(16.2, 4), (16.4, 9.8), (22.5, 8.6), (22.5, 3), (19.5, 1)]), 20.5, 26.9),
    ]
    o = s.ring([(-49.3, -14.5), (-20.6, -20), (-16.7, -20.9), (-13.7, -5.2), (4.1, -8.6), (1.7, -21.2), (6.7, -29.4),
                (7.8, -29.4), (7.8, -56.6), (30.2, -56.6), (30.2, 1), (24.8, 1), (26.2, 7.9), (15.8, 9.9), (15.4, 1),
                (7.8, 2), (11.4, 26.6), (-38.6, 36.2), (-44.2, 12.1)])
    mark = ['......##...',
            '......##...',
            '....#######',
            '#########.#',
            '###.#####.#',
            '###.#######',
            '###.###.#.#']
    return {'o': [o], 'p': p, 'v': 325, 'g': mark}
