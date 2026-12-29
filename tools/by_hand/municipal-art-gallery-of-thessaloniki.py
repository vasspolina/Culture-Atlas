"""Municipal Art Gallery of Thessaloniki, in the Casa Bianca, 182 Vasilissis Olgas Avenue: a villa of many roofs, with a tall gabled wing,
an open porch and steps on the garden front, an eight-sided bay at the south corner and a pyramid-roofed tower at the north-west.

It stands about 290 m south-east of the record's pin, which is on another villa (Villa Mordoch).
Plan: OpenStreetMap's outline (way 195271899) for place and size, with the roofs traced from a drone picture taken straight above.
Heights: solved from three photographs together (that one, a drone view of the south-east corner and a street view of the same corner), good to
about 0.5 m: main eaves 12.9 m, eight-sided bay 13.9 rising to 17.4, middle ridge 17.0, north wing 13.1 and 17.8, rear wing 11.7 and 17.1,
top of the tower 19.9, porch roof edge 10.1, raised ground floor 1.9.
Estimated: the tower's eaves (13.7), the porch's lower canopy (5.5 to 6.2) and the back terrace (6.3).
Left out: chimneys, round dormer, finials, brackets, railings, balconies of the gable.

`along` runs north along the front, `out` east towards the garden court; 0, 0 is 40.5966, 22.9558.
"""


def draw(h):
    s = h.site(0, 40.5966, 22.9558)
    P = h.part

    def roof(ring, base, top, rise, shape, face):
        q = P(ring, base, top, rise, shape)
        q[5] = face
        return q
    p = []
    # middle block, its ridge north to south
    p += [P(s.box(-20.5, -8, -12.3, 3.4), 0, 12.6), roof(s.box(-20.5, -8.8, -13.2, 3.4), 12.6, 17.0, 4.2, 'gabled', 90)]
    # south-east wing with the low hipped roof
    p += [P(s.box(-22.8, -16.6, -4, 4.6), 0, 12.7), roof(s.box(-23.8, -15.6, -4.6, 5.6), 12.7, 15.1, 2.2, 'hipped', 0)]
    # eight-sided bay at the south corner
    c = (-21.7, -4.7)
    p.append(P(s.ring([(c[0] + x, c[1] + y) for x, y in ((-1.2, 3), (-2.8, 1.5), (-2.8, -1.5), (-1.2, -3), (1.2, -3), (2.8, -1.5), (2.8, 1.5), (1.2, 3))]), 0, 13.6))
    p.append(P(s.ring([(c[0] + x, c[1] + y) for x, y in ((-2.1, 3.9), (-3.7, 2.1), (-3.7, -2.1), (-2.1, -3.7), (2.1, -3.7), (3.7, -2.1), (3.7, 2.1), (2.1, 3.9))]), 13.6, 17.4, 3.5, 'pyramidal'))
    # rear wing, gabled to the west
    p += [P(s.ring([(-22.8, -4), (-22.8, -13.4), (-19.3, -14.8), (-15.8, -13.4), (-15.8, -4)]), 0, 11.4),
          roof(s.ring([(-23.8, -4.5), (-23.8, -14.1), (-19.3, -15.9), (-14.8, -14.1), (-14.8, -4.5)]), 11.4, 17.1, 5.4, 'gabled', 180)]
    # north wing: tall gable to the garden, a two-storey bay under it
    p += [P(s.box(-12.2, -5.3, -9, 5.5), 0, 12.8), roof(s.box(-13.2, -4.3, -10, 7.2), 12.8, 17.8, 4.7, 'half-hipped', 0)]
    p.append(P(s.ring([(-12, 5.5), (-11, 6.8), (-6.5, 6.8), (-5.5, 5.5)]), 0, 6.6))
    # north-west tower and the terrace behind it
    p += [P(s.box(-8.4, -2.1, -13.1, -6.9), 0, 13.5), P(s.box(-9.1, -1.4, -13.9, -6.1), 13.5, 19.9, 6.2, 'pyramidal'),
          P(s.box(-8.4, -2.7, -17.4, -13.1), 0, 6.3)]
    # porch: landing, canopy, two posts and the roof that carries the middle slope down over them
    p += [P(s.box(-17.4, -12.2, 3.4, 7.3), 0, 1.9), P(s.box(-17.7, -12.2, 3.4, 7.7), 5.5, 6.2)]
    for a in (-17.1, -13.1):
        p += [P(s.box(a - .2, a + .2, 6.7, 7.1), 1.9, 5.5), P(s.box(a - .2, a + .2, 6.7, 7.1), 6.2, 9.9)]
    p.append(roof(s.box(-17.7, -12.2, 3.4, 7.6), 9.8, 12.6, 2.6, 'skillion', 90))
    # steps down to the court
    for i in range(5):
        p.append(P(s.box(-16.3, -13.2, 7.3 + i * .68, 7.98 + i * .68), 0, round(1.6 - i * .32, 2)))
    # terrace on piers before the south-east wing
    p.append(P(s.box(-22.8, -17.4, 4.6, 6.9), 1.6, 1.9))
    for a in (-22.5, -20.9, -19.3, -17.7):
        p.append(P(s.box(a - .3, a + .3, 6.2, 6.8), 0, 1.6))
    o = [(-22.8, 6.9), (-17.4, 6.9), (-17.4, 7.3), (-16.3, 7.3), (-16.3, 10.7), (-13.2, 10.7), (-13.2, 7.3), (-12.2, 7.3), (-12.2, 5.5), (-11, 6.8), (-6.5, 6.8), (-5.3, 5.5),
         (-5.3, -6.9), (-2.1, -6.9), (-2.1, -13.1), (-2.7, -13.1), (-2.7, -17.4), (-8.4, -17.4), (-8.4, -12.3), (-15.8, -12.3), (-15.8, -13.4), (-19.3, -14.8), (-22.8, -13.4),
         (-22.8, -7.7), (-24.5, -6.2), (-24.5, -3.2), (-22.8, -1.7)]
    return {'o': [s.ring(o)], 'p': p, 'v': 295,
            'g': ['........#..',
                  '.......###.',
                  '.#....#####',
                  '#####.#####',
                  '#####.##.##',
                  '#...#######',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.###.###']}
