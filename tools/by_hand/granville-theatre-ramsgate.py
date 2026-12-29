"""Granville Theatre, Victoria Parade, Ramsgate: on the cliff edge between the road and the promenade.

A long low flat-roofed hall, a higher stage block and a low range behind it, and across the south-west end the glazed
foyer rebuilt for the 2023 reopening (Tidal Architects), with a curved front and a roof falling away from the hall.

Measured: the hall, stage and back range from the Environment Agency's 1 m lidar surface, above the promenade (25.7 m
above sea; the road is 0.9 m higher); their plan from OpenStreetMap (way 138580855), whose ends the lidar fits.
The foyer is newer than both: its plan is read off the newest aerial, its heights estimated from a photograph of 2024.
Architect: find-an-architect.architecture.com (Tidal Architects, Granville Theatre).
Seen: the road side and the foyer; the sea side and the back only from the air.

`along` runs from the road to the sea, south-east (bearing 135); `out` runs south-west with the cliff, to the foyer.
"""


def draw(h):
    s = h.site(135, 51.3356, 1.4278)
    part, box = h.part, s.box
    p = [
        part(box(-13.6, 8.4, -15.3, 22.5), 0, 4),           # hall
        part(box(-13.4, 7.4, -23.2, -15.3), 0, 5.9),        # stage
        part(box(-13.4, 7.4, -27.6, -23.2), 0, 3.3),        # back range
        part(box(-13.8, -10.3, 19.2, 22.7), 0, 4.5),        # the raised end wall on the road
    ]
    front = [(-10.3, 25.4), (-9.2, 26.9), (-7.6, 28), (-5.4, 28.7), (-2.6, 29.1), (0, 29.1), (8.3, 28.2)]
    foyer = [(8.3, 22.5), (-10.3, 22.5)] + front
    p.append(part(s.ring(foyer), 0, 2.6))
    # The roof and its deep fascia stand a little beyond the glass.
    eave = [(8.7, 22.5), (-10.7, 22.5), (-10.7, 25.6), (-9.5, 27.3), (-7.8, 28.4), (-5.5, 29.1), (-2.6, 29.5), (0, 29.5), (8.7, 28.6)]
    p.append([[s.ring(eave)], 2.6, 4.4, 1.2, 'skillion', 225, 0])

    outline = s.ring([(8.4, 22.5), (8.4, -15.3), (7.4, -15.3), (7.4, -27.6), (-13.4, -27.6), (-13.6, -15.3), (-13.8, 22.7),
                      (-10.7, 22.7)] + eave[2:])
    # The long white hall with the stage behind, and the foyer's sloping roof over a glass front.
    mark = ['###........',
            '####.......',
            '######.....',
            '########...',
            '##########.',
            '###########',
            '####.#.#.#.',
            '####.#.#.#.',
            '####.#.#.#.',
            '###########']
    return {'o': [outline], 'p': p, 'v': 80, 'g': mark}
