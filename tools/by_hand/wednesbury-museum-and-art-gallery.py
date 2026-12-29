"""Wednesbury Museum and Art Gallery, Holyhead Road: a two-storey red-brick front building with a roof behind its parapet, a
gallery wing with three rows of rooflights behind it, and a narrow low link to the town hall next door.

Measured: walls, ridges and rooflights, from the Environment Agency's open 1 m laser survey (first return), moved 2 m north to
fit OpenStreetMap's outline (way 1299561416), which gives the plan. The survey narrows the front by about 0.5 m at its west end
and sets the gallery wing in a little, as the photographs show. Heights are above the Holyhead Road pavement (130.9 m above
sea level); the ground falls about 1 m to the back, and the drawing is level.
Estimated: the eaves of the roof behind the parapet and the slopes of the rooflights, which are only about 1 m high.
Seen: the front, the west side and part of the back in photographs, and the roofs from the air.
Left out: balustrade, urns and the small gablet over the middle, the door surround, chimneys, and the town hall.

`along` runs along Holyhead Road to the north-west (bearing 305.5), `out` runs towards the road, metres from h.site's point.
"""


def draw(h):
    s = h.site(305.5, 52.550489, -2.022078)
    part, box = h.part, s.box

    def deep(r, base, top, roof):                           # a gable whose ridge runs back from the road
        return [[r], base, top, roof, 'gabled', 305.5, 0]
    p = [
        part(box(-8.7, 9.7, 3.9, 11.5), 0, 11.3),                           # front building
        part(box(-8, 9, 4.3, 10.6), 11.3, 12.5, 1.1, 'hipped'),             # its roof behind the parapet
        part(box(-10.5, -8.7, 4.6, 11.3), 0, 4.8),                          # link to the town hall
        part(box(-7.1, 9.2, -9.4, 3.9), 0, 9.9),                            # gallery wing
        part(box(-6.6, 8.7, -9.2, -5), 9.9, 11, 1, 'gabled'),               # roof across its back
        deep(box(-6.8, -3.2, -4.6, 3.9), 9.9, 10.9, .9),                    # rooflights
        deep(box(-1.9, 1.7, -4.6, 3.9), 9.9, 11, .9),
        deep(box(3.9, 7.7, -4.6, 3.9), 9.9, 10.9, .9),
    ]
    outline = s.ring([(-10.5, 11.3), (-8.7, 11.3), (-8.7, 11.5), (9.7, 11.5), (9.7, 3.9), (9.2, 3.9), (9.2, -9.4), (-7.1, -9.4), (-7.1, 3.9), (-8.7, 3.9), (-8.7, 4.6), (-10.5, 4.6)])
    # The brick front: parapet, blank upper storey, the arched door between two pairs of windows.
    mark = ['#.#.#.#.#.#',
            '###########',
            '###########',
            '####.#.####',
            '###########',
            '#####.#####',
            '####...####',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': [outline], 'p': p, 'v': 190, 'g': mark}
