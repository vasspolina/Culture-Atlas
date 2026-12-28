"""Musee des Beaux-Arts, boulevard Watteau, Valenciennes: a stone and brick palace of galleries, closed since 2021 while its glass
roofs are renewed (museum's works bulletin of 2025); drawn as it stood before the works, which keep its shape.

Two long end pavilions and two lower wings run symmetrically from a tall glass hall. Down the middle of each wing goes a glazed
roof between two lean-to side galleries. The west porch, with a gable and a double flight of steps, faces the Place Verte; the
east portal, with a wide flight, faces the boulevard.

Sources: photographs of both fronts (press and tourism pages); OpenStreetMap's outline; IGN's aerial photographs of 2018 and 2021
and its photo-matched surface less terrain. Measured, to about a metre: the plan; pavilions 14 m at the eaves and 20 m at the
ridge; wings 9 m at the parapet, 13.5 m at the head of the lean-to roofs, 20 m at the glass ridge. The scaffold roof hides the
southern half from that surface, so it is drawn as the mirror of the northern. Estimated by proportion from photographs: glass hall 25 m, its lantern
27.5 m, west gable 18 m, east portal 15.8 m, the steps. Statues, urns, balustrade pieces and chimneys are left out.

Frame: h.site(21.5) at 50.3576, 3.53076: `along` runs north-north-east, `out` east-south-east to the boulevard, in metres.
"""


def draw(h):
    s = h.site(21.5, 50.3576, 3.53076)
    P, b = h.part, s.box
    M = 4.1                                                             # the middle of the building, along

    def lean(ring, base, top, roof, down):
        q = P(ring, base, top, roof, 'skillion')
        q[5] = down
        return q
    p = []
    for d in (-1, 1):                                                   # north and south halves
        x = lambda a0, a1, o0, o1: b(*sorted((M + d * a0, M + d * a1)), o0, o1)
        p += [P(x(24.9, 35.9, -12.4, 21.6), 0, 20, 6, 'hipped'),        # end pavilion
              P(x(9.5, 24.9, -11, 20.3), 0, 9),                         # wing
              P(x(9.5, 24.9, -5.3, 14.6), 9, 13.8),
              lean(x(9.5, 24.9, -10.6, -5.3), 9, 13.2, 4.2, 291.5),
              lean(x(9.5, 24.9, 14.6, 19.9), 9, 13.2, 4.2, 111.5),
              lean(x(8.7, 24.9, -5, 4.65), 13.8, 20, 6.2, 291.5),        # glass roof, its ridge along the wing
              lean(x(8.7, 24.9, 4.65, 14.3), 13.8, 20, 6.2, 111.5)]
    p += [P(b(M - 8.7, M + 8.7, -4.8, 14.2), 0, 17)]                    # glass hall, stepping in to its lantern
    for i in range(8):
        t = 5.2 * i / 8
        p.append(P(b(M - 8.7 + t, M + 8.7 - t, -4.8 + t, 14.2 - t), 17 + i, 18 + i))
    p += [P(b(M - 3.5, M + 3.5, .4, 9), 25, 26.4),
          P(b(M - 3.8, M + 3.8, .1, 9.3), 26.4, 27.5, 1.1, 'pyramidal'),
          # west porch
          P(b(M - 9.5, M + 9.5, -21.7, -11), 0, 9.8),
          P(b(M - 6.2, M + 6.2, -21, -4.8), 0, 13.5),
          P(b(M - 6.2, M + 6.2, -20.5, -4.8), 13.5, 17.6, 4.1, 'mansard'),
          P(b(M - 4.4, M + 4.4, -22.3, -16.5), 0, 14.6),
          P(b(M - 4.4, M + 4.4, -22.3, -11), 14.6, 18, 3.4, 'gabled'),
          # east portal
          P(b(M - 9.5, M + 9.5, 14.2, 21.8), 0, 9.6),
          P(b(M - 5.6, M + 5.6, 14.2, 23.8), 0, 12.6),
          P(b(M - 5.6, M + 5.6, 21.4, 23.8), 12.6, 14),
          P(b(M - 3, M + 3, 21.6, 23.6), 14, 15.8),
          P(b(M - 3, M + 3, 13, 21.4), 12.6, 14.6, 2, 'gabled')]
    for i in range(8):
        z = round(3 - .375 * i, 2)
        p.append(P(b(M - 4 - .12 * i, M + 4 + .12 * i, 23.8 + .8 * i, 24.6 + .8 * i), 0, z))
    p.append(P(b(M - 4.4, M + 4.4, -25, -22.3), 0, 3))                  # west landing and its two flights
    for i in range(6):
        for d in (-1, 1):
            p.append(P(b(*sorted((M + d * (4.4 + .9 * i), M + d * (5.3 + .9 * i))), -25.2 - .15 * i, -22.3), 0, round(2.6 - .43 * i, 2)))
    o = [(-31.8, -12.4), (-20.8, -12.4), (-20.8, -11), (-5.4, -11), (-5.4, -21.7), (-.3, -21.7), (-.3, -25), (8.5, -25), (8.5, -21.7), (13.6, -21.7),
         (13.6, -11), (29, -11), (29, -12.4), (40, -12.4), (40, 21.6), (29, 21.6), (29, 20.3), (13.6, 20.3), (13.6, 21.8), (9.7, 21.8), (9.7, 23.8),
         (8.9, 30.2), (-.7, 30.2), (-1.5, 23.8), (-1.5, 21.8), (-5.4, 21.8), (-5.4, 20.3), (-20.8, 20.3), (-20.8, 21.6), (-31.8, 21.6)]
    return {'o': [s.ring(o)], 'p': p, 'v': 291, 'g': [
        '.....#.....',
        '....###....',
        '...#####...',
        '##..###..##',
        '###########',
        '####.#.####',
        '#.#.###.#.#',
        '#.#.#.#.#.#',
        '#####.#####',
        '....###....']}
