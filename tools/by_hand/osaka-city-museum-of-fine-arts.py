"""Osaka City Museum of Fine Arts: a gabled centre block over a great flight of steps, between two long tiled wings.

Opened 1936; OpenStreetMap names 伊藤正文 as architect. Three storeys. The outline is OpenStreetMap's and agrees with the
city's 3D model (Project PLATEAU, 2025). The heights of the west front (wings 12.6 m to the eaves, centre 19.7 m to the eaves and 22.8 m to
the peak, its shoulders, the porch, the steps) are measured on the museum's straight-on photograph at the scale of the 23.2 m wide centre.
The city's model gives 30.1 m to the highest point, counted from the lowest ground beside the building, which falls away behind.
The roofs, a hipped ring round a lower flat middle in each wing, are drawn from two aerials. Estimated: the slope of the roofs,
the heights at the back, and the place and size of the two glass entrance pavilions of the 2025 renewal, which the aerials do not show yet.
Left out: roof lights, plant, the ornament on the gable, lamps and low walls in the square.
`along` runs 15 degrees east of north, with the front; `out` runs away from the square, so the front is at out -26.
"""


def draw(h):
    s = h.site(15, 34.650111, 135.510528)
    p = []
    # The wings: tiled roofs round a flat middle.
    for a0, a1, end in ((-57.4, -12.6, -1), (9, 50.1, 1)):
        p += [h.part(s.box(a0, a1, -22, -10.5), 0, 15.6, 3, 'hipped'),
              h.part(s.box(a0, a1, 3.5, 13.8), 0, 15.6, 3, 'hipped'),
              h.part(s.box(*((a0, a0 + 11.5) if end < 0 else (a1 - 11.5, a1)), -22, 13.8), 0, 15.6, 3, 'hipped'),
              h.part(s.box(*((a0 + 6, a1) if end < 0 else (a0, a1 - 6)), -15, 9), 0, 13)]
    # The centre block, gabled to the square and to the park.
    p.append(h.part(s.box(-12.6, 9, -24, 18.3), 0, 22.8, 3.1, 'gabled'))
    for a0, a1 in ((-13.4, -6.9), (3.3, 9.8)):
        p.append([[s.box(a0, a1, -26, -21.5)], 0, 15.2, 1.4, 'skillion', 285, 0])
    p += [h.part(s.box(-6.9, 3.3, -24.8, -23), 6.6, 15.2),       # the tall window bay
          h.part(s.box(-9, 5.4, -28.6, -24), 6.4, 7.2)]            # the porch roof
    # The steps, spreading towards the square, and the walls beside them.
    for i in range(6):
        f = i * 1.5
        p.append(h.part(s.box(-9 - i * .9, 5.4 + i * .9, -29.5 - f, -26 - f if i else -24), 0, round(2.5 - i * .42, 2)))
    for a0, a1 in ((-16.5, -9), (5.4, 12.9)):
        p.append(h.part(s.box(a0, a1, -29.5, -26), 0, 3.6))
    # The glass pavilions beside the steps.
    import math
    for a in (-19.3, 15.7):
        el = lambda ra, ro: s.ring([(a + ra * math.cos(t * math.pi / 12), -31.5 + ro * math.sin(t * math.pi / 12)) for t in range(24)])
        p += [h.part(s.box(a - 3, a + 3, -34, -29), 0, 3.7), h.part(el(6, 4.4), 3.7, 4.1)]
    # Lower rooms at the back.
    p += [h.part(s.box(-16.5, 14.7, 13.8, 22.8), 0, 9),
          h.part(s.box(-22.3, -16.5, 18.3, 23.2), 0, 5),
          h.part(s.box(-15.6, 5.2, 22.8, 29.4), 0, 5)]
    o = s.ring([(9.8, -21.9), (9.8, -26), (-13.4, -26), (-13.4, -22.2), (-57.4, -22.3), (-57.6, 13.6), (-16.5, 13.8), (-16.5, 18.3), (-22.3, 18.3),
                (-22.3, 23.2), (-15.6, 23.3), (-15.6, 29.4), (5.2, 29.4), (5.2, 22.8), (14.7, 22.8), (14.7, 13.8), (50.1, 14), (50.3, -21.6)])
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '..#.#.#.#..',
            '###########',
            '####.#.####',
            '#.##.#.##.#',
            '####.#.####',
            '...#####...',
            '..#######..']
    return {'o': [o], 'p': p, 'v': 115, 'g': mark}
