"""Museo Artequin, Avenida Portales 3530, Santiago: the Pabellon Paris, Henri Picq's iron and glass pavilion for Chile
at the Paris exposition of 1889, put up again in the Quinta Normal in 1894.

Measured: the municipal survey of the pavilion published by ArchDaily (plan of both floors, north elevation and section
A-A, with written dimensions) gives every plan size and height here but those named below: body 20.6 m square, stair
block behind it, side galleries, eaves 16.6 m, pilasters 19 m, great dome 14.1 m across from 19 m to 26.4 m, small
domes 4 m across. The place and the bearing are OpenStreetMap's footprint. Checked on photographs from the street and
the forecourt (Flickr), which show the dome ending today in a flat railed ring, not in the survey's conical cap.
Estimated: the height of the stair block (drawn as high as the body), and the middle mast, from a photograph.
`along` runs west along the front, `out` runs north to the street; the origin is the middle of the great dome.
"""


def draw(h):
    s = h.site(271.3, -33.444655, -70.684126)
    part, box = h.part, s.box
    B = 10.0
    outline = s.ring([(-10.3, -10.3), (-9, -10.3), (-9, -14.1), (9, -14.1), (9, -10.3), (10.3, -10.3), (10.3, 10.25),
                      (5, 10.25), (5, 12.1), (-5, 12.1), (-5, 10.25), (-10.3, 10.25)])
    p = [
        # The body, its cornice and the low roof rising to the foot of the dome; the stair block behind.
        part(box(-B, B, -B, B), 0, 15.6),
        part(box(-10.4, 10.4, -10.4, 10.4), 15.6, 16.6),
        part(box(-10, 10, -10, 10), 16.6, 19.4, 2.8, 'pyramidal'),
        part(box(-8.8, 8.8, -13.9, -B), 0, 15.6),
        part(box(-9, 9, -14.1, -10.4), 15.6, 16.6),
        # The front: two piers, the balcony between them, the door and the gable.
        part(box(-5, -3.9, B, 12.1), 0, 13.4),
        part(box(3.9, 5, B, 12.1), 0, 13.4),
        part(box(-3.9, 3.9, B, 11.4), 7.3, 8.8),
        part(box(-1.9, 1.9, B, 11), 0, 6.6),
        part(box(-5.2, 5.2, 1.2, 12.2), 14.2, 18.5, 2.5, 'gabled'),
        part(box(-6, 6, B, 12.8), 0, 0.7),
        # The great dome on its drum, and the railed ring on top.
        part(s.circle(0, 0, 7.05), 16.6, 19.0),
        part(s.circle(0, 0, 7.4), 18.9, 19.2),
        part(s.circle(0, 0, 7.05), 19.0, 26.6, 7.6, 'dome'),
        part(s.circle(0, 0, 1.95, 24), 25.6, 26.8),
        part(s.circle(0, 0, 2.4, 24), 26.8, 27.3),
        part(box(-0.12, 0.12, -0.12, 0.12), 27.3, 36),
    ]
    # The glazed galleries hung on the two sides.
    for m in (-1, 1):
        p.append(part(box(*sorted((m * B, m * 12.2)), -4, 4), 7.4, 11.4))
        p.append(part(box(*sorted((m * B, m * 13)), -4.9, 4.9), 11.4, 11.9))
    # The four small domes.
    for a in (-6.95, 6.95):
        for o in (-6.95, 6.95):
            p.append(part(s.circle(a, o, 2.0, 24), 16.6, 17.7))
            p.append(part(s.circle(a, o, 2.0, 24), 17.7, 20.6, 2.9, 'dome'))
            p.append(part(box(a - 0.12, a + 0.12, o - 0.12, o + 0.12), 20.6, 22.4))
    # The pilasters, four to a side, each with its flared cap and mast.
    E = 9.75
    spots = [(a, o) for a in (-E, -4.45, 4.45, E) for o in (-E, E)] + [(a, o) for a in (-E, E) for o in (-4.45, 4.45)]
    for a, o in spots:
        p.append(part(box(a - 0.65, a + 0.65, o - 0.65, o + 0.65), 0, 18.1))
        p.append(part(box(a - 0.95, a + 0.95, o - 0.95, o + 0.95), 18.1, 18.9))
        p.append(part(box(a - 0.1, a + 0.1, o - 0.1, o + 0.1), 18.9, 28))
    # The dome between its small ones, the masts, the gable and the big window.
    mark = ['.....#.....',
            '#..#####..#',
            '#.#######.#',
            '#.#######.#',
            '###########',
            '####...####',
            '#...###...#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [outline], 'p': p, 'v': 181, 'g': mark}
