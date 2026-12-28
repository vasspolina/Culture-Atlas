"""MAO, Museo d'Arte Orientale, Via San Domenico 11, Turin: Palazzo Mazzonis, a town palace turned into the museum opened in 2008, with a glass
hall over part of its court.

Measured, from the City of Turin's survey of building volumes (open, 1:1,000): every wall line; the eaves on Via San Domenico 18.4 m and
those of the lower three-storey house at its left end 11.4 m above the street.
From an elevation and a roof plan of the 2021 facade works (Studio 12), scaled on the measured front: the ridge 4.4 m over the eaves, hipped at the corner
of Via Sant'Agostino, ending in a bare gable over the lower house.
The wing on Via Sant'Agostino has the front's eaves here, 18.4 m, against 14.3 m in the city's survey: the roof plan and the region's 2018 and 2024
aerials show its street slope running on unbroken from the corner, and the region's own map gives front and wing one height, 17 m. No photograph of that side was found, so this height is not certain.
The aerials place the glass hall; its height, 5 m, is estimated from photographs taken inside.
Left out: the dormers, the buildings across the court (the roof plan of the works leaves them out; whether the museum uses them was
not found), the balcony, chimneys.

`along` runs north-north-east (bearing 27) to the front on Via San Domenico, `out` east-south-east along that street.
"""


def draw(h):
    s = h.site(27, 45.0744144, 7.679353)
    r, b, part = s.ring, s.box, h.part
    E, R = 18.4, 22.8
    front = r([(62.1, 27.5), (63, 66.7), (50.3, 67.5), (47.3, 67.7), (46.9, 60.9), (49.8, 60.8), (49.5, 55.7), (48.6, 55.8), (48.4, 45.8), (49.1, 45.7), (48.9, 41), (46.3, 41), (46, 27.1)])
    wing = r([(30.4, 26.5), (46.5, 27.1), (46.5, 41), (29.6, 41), (29.1, 34.3)])
    low = r([(63, 66.7), (62.6, 77.2), (53.1, 76.9), (53.1, 70.4), (50.4, 70.5), (50.3, 67.5)])
    ps = [
        part(front, 0, E), part(wing, 0, E),
        part(r([(62.3, 35), (63, 66.7), (48.6, 67.6), (48.2, 35)]), E, R, R - E, 'gabled'),
        part(r([(62.1, 27.4), (62.7, 50), (48.5, 50), (48, 27.1)]), E, R, R - E, 'hipped'),
        part(r([(29.8, 26.5), (55, 27.3), (55, 40.9), (29.6, 41)]), E, R, R - E, 'gabled'),
        part(low, 0, 11.4),
        part(r([(63, 66.7), (62.6, 77.2), (53.1, 76.9), (53.1, 67.3)]), 11.4, 13, 1.6, 'gabled'),
        part(b(35, 46.3, 42, 59.5), 0, 5),                                  # the glass hall
    ]
    o = r([(30.4, 26.5), (62.1, 27.5), (63, 66.7), (62.6, 77.2), (53.1, 76.9), (53.1, 70.4), (50.4, 70.5), (50.3, 67.5), (47.3, 67.7), (46.9, 59.5), (35, 59.5), (35, 41), (29.6, 41)])
    mark = ['..########.',
            '..#########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####',
            '#####.#####']
    return {'o': [o], 'p': ps, 'v': 178, 'g': mark}
