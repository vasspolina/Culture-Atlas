"""Mjellby konstmuseum, north-west of Halmstad (opened 1980 as Mjellby konstgard; extended and rebuilt by Fredblad Arkitekter, reopened 7 September
2024): white one-storey halls round a garden, closed on the fourth side by the farm's old red house.

North-east to south-west: the entrance block with its curved canopy, two long halls side by side (the garden one under a roof rising from the garden to
the middle), a raised hall, the glazed link down to the red house, and the store and workshop wing of 2024 at the back.

Plan: OpenStreetMap (ways 506207142, 506207143) for all but the wing of 2024, which it lacks; that and the walls between the halls are read from
Esri's aerial of September 2023, when the work was going on, and two drone photographs taken after it. The wing may be a metre or two out.
Heights: no open survey reaches Halmstad. The entrance block, 3.7 m, comes from the camera of a photograph of its 27.3 m front (3.6 to 3.7 by two
settings); the ridge between the halls 4.8 m from the same picture. The others are scaled from these on the drone photographs, to about half a metre: garden
eaves and link 3.5, outer hall 4.2, raised hall 5.2, wing 4.2, painted wall 4.6, red house 3.0 to the eaves and 7.2 at the ridge.
Left out: the garden's gate wall, the farm's outbuildings, skylights and roof units, the red house's dormer.

`along` runs north-east from the red house's end to the entrance (bearing 37.5), `out` to the south-east, across the garden, from the record's pin.
"""


def draw(h):
    b = 37.5
    s = h.site(b, 56.6789, 12.7739)
    P, box = h.part, s.box

    def roof(ring, base, top, r, shape, faces):
        q = P(ring, base, top, r, shape)
        q[5] = round(faces % 360, 1)
        return q

    canopy = [(30.3, -17.9), (32.2, -19.1), (33.6, -20.8), (34.3, -22.9), (34.4, -25.2), (33.8, -27.5), (32.3, -29.5), (30.3, -30.9)]
    p = [
        P(s.ring([(30.3, -9.4), (30.3, -36.7), (14.7, -36.7), (14.7, -34.2), (18.2, -34.2), (18.2, -9.4)]), 0, 3.7),    # entrance block
        P(s.ring(canopy), 2.8, 3.2),                                                                                   # its canopy
        roof(box(-8, 18.2, -22, -12.4), 0, 4.8, 1.3, 'skillion', b + 90),                                              # garden hall
        P(box(-8, 18.2, -34.2, -22), 0, 4.2),                                                                          # outer hall
        P(box(-17.7, -8, -34.2, -20.5), 0, 5.2),                                                                       # raised hall
        P(box(-17.7, -7.8, -20.5, 16.2), 0, 3.5),                                                                      # link to the red house
        P(s.ring([(-17.7, -34.2), (-29.3, -35.3), (-34.5, -2), (-27.5, -1.5), (-27, -9.2), (-17.7, -9.2)]), 0, 4.2),   # wing of 2024
        P(box(-7.8, -6.4, -12.4, -8.4), 0, 4.6),                                                                       # the painted wall
        roof(box(-5, 14.2, 7.3, 17.6), 0, 7.2, 4.2, 'gabled', b + 90),                                                 # the red house
        P(box(-7.8, -5, 8.4, 16.2), 0, 3.0),
        roof(box(14.2, 17.4, 8.6, 16.2), 0, 3.6, .9, 'skillion', b),                                                   # its porch
        P(box(8.2, 18.2, -12.4, -8.6), 2.7, 3.0),                                                                      # timber roof over the terrace
    ]
    for a in (8.5, 13.2, 17.9):
        p.append(P(box(a - .1, a + .1, -8.9, -8.7), 0, 2.7))
    o = s.ring([(30.3, -9.4)] + canopy + [(30.3, -36.7), (14.7, -36.7), (14.7, -34.2), (-17.7, -34.2), (-29.3, -35.3), (-34.5, -2), (-27.5, -1.5), (-27, -9.2),
                (-17.7, -9.2), (-17.7, 16.2), (-5, 16.2), (-5, 17.6), (14.2, 17.6), (14.2, 16.2), (17.4, 16.2), (17.4, 8.6), (14.2, 8.6), (14.2, 7.3), (-5, 7.3),
                (-7.8, 8.4), (-7.8, -12.4), (18.2, -12.4), (18.2, -9.4)])
    g = ['...........',
         '.....#.....',
         '...#####...',
         '###########',
         '#.....#####',
         '#.#.#......',
         '#.#.#.##.##',
         '#.....##.##',
         '###########']
    return {'o': [o], 'p': p, 'v': 205, 'g': g}
