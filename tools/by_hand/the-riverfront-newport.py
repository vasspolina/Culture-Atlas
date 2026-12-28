"""The Riverfront, Bristol Packet Wharf, Newport: theatre and arts centre on the west bank of the Usk.

Three closed boxes clad in pale panels stand at angles to each other: the theatre, much the largest, its roof climbing
to the stage end, a smaller one by the entrance, and one to the north over a dark ground floor. Some sides lean out.
Between them is a tall glass foyer open to the street and to the river under one thin oversailing roof, and a grey
two-storey range with a dark ground floor wraps the theatre's street and southern sides.

Measured: every height, and the plan of the boxes' tops, from the Welsh Government's 1 m lidar surface, above the wharf
(8.7 m above sea): theatre 17.2 m rising to 22.4 m, northern box 12.3 to 13.5 m, street box 11.5 to 13.2 m, foyer roof
9.6 m, grey range 9 to 10.3 m. OpenStreetMap's outline (way 41232781) agrees with it.
Estimated from photographs: how far the walls lean, the ground floors' set-back, where the glass stands under the roof,
the columns. Seen: from the street, from the south-west, from both sides of the river; the north end from the air.

`along` runs from the street to the river, east-north-east (bearing 60); `out` runs downstream, south-south-east.
"""


def draw(h):
    s = h.site(60, 51.5883, -2.9933)
    part, ring = h.part, s.ring
    p = []

    def mix(a, b, f):
        return [(x + (u - x) * f, y + (v - y) * f) for (x, y), (u, v) in zip(a, b)]

    def box(foot, top, base, eave, steps):
        """A box whose sides lean from the ground plan `foot` to the plan `top`."""
        for i in range(steps):
            p.append(part(ring(mix(foot, top, (i + .5) / steps)), round(base + (eave - base) * i / steps, 2),
                          round(base + (eave - base) * (i + 1) / steps, 2)))

    def slope(r, to, low, high):
        p.append([[ring(r)], low, high, high - low, 'skillion', to, 0])

    # The theatre: north and river ends lean out; the roof climbs in two pitches to the stage.
    top = [(-7.5, -9.5), (12, -1.6), (-1, 35), (-24, 27.3)]
    foot = [(-6.4, -7), (9.4, -.4), (-1, 34.4), (-23.4, 27.1)]
    box(foot, top, 0, 17.2, 5)
    m0, m1 = (-15.8, 8.9), (5.5, 16.7)
    slope([top[0], top[1], m1, m0], 351, 17.2, 21)
    p.append(part(ring([m0, m1, top[2], top[3]]), 17.2, 21))
    slope([m0, m1, top[2], top[3]], 351, 21, 22.4)

    # The northern box over its dark ground floor.
    top = [(-7.8, -57.2), (15.6, -48.8), (8.4, -33.6), (-14.8, -44.3)]
    foot = [(-7.2, -56), (13.4, -48.6), (7.4, -34.8), (-14.6, -44.4)]
    p.append(part(ring([(-6.6, -54.6), (12.6, -47.6), (7.2, -35.6), (-12.6, -44.4)]), 0, 3.4))
    box(foot, top, 3.4, 12.2, 3)
    slope(top, 80, 12.2, 13.5)

    # The box on the street beside the entrance; its street side leans out.
    top = [(-26, -30.6), (-1, -32), (.4, -17), (-29, -12.3)]
    foot = [(-24.6, -30.2), (-1, -31.8), (.4, -17), (-27, -12.6)]
    box(foot, top, 0, 11.5, 4)
    slope(top, 56, 11.5, 13.2)

    # The foyer: glass walls, set back from the street under the roof and from its edge along the river.
    p.append(part(ring([(-9.6, -42), (7.6, -34.6), (9, -34.6), (8.6, -17.8), (6, -17), (6.8, -5), (-6, -8), (-23.4, -12),
                        (-23.4, -13), (0, -17), (-1, -31.8), (-15.6, -31)]), 0, 9.1))
    p.append(part(ring([(-14.6, -44.6), (8.4, -34), (11.2, -36.8), (10.6, -17.2), (7.6, -16.9), (8.6, -4), (-7, -9.6), (-10.8, -1),
                        (-24.6, -2), (-23.7, -13), (0, -16.8), (-1, -32), (-22.4, -31.4)]), 9.1, 9.6))
    for a, o in ((-14.6, -41.6), (-18.6, -34)):
        p.append(part(s.circle(a, o, .3, 8), 0, 9.1))

    # The grey range round the theatre, over its dark ground floor; its roof climbs a little to the south.
    p.append(part(ring([(-23.4, -12), (-26, 11.7), (-25.4, 25.2), (-19.8, 32.4), (-16.8, 36.6), (6, 41.6), (6, 15), (-7, -8)]), 0, 3.4))
    p.append(part(ring([(-23.6, -12.4), (-25.6, 4), (-14, 4), (-7.4, -9.4)]), 3.4, 8.9))
    p.append(part(ring([(-25.6, 4), (-26.8, 11.7), (-26.5, 18), (-20, 18), (-14, 4)]), 3.4, 9.4))
    p.append(part(ring([(-26.5, 18), (-26.2, 25.6), (-20.6, 32.9), (-17.3, 37.3), (6.7, 42.6), (6.8, 14.6), (3, 24), (-1, 35), (-24, 27.3),
                        (-20, 18)]), 3.4, 10.2))

    outline = ring([(-7.8, -57.2), (15.6, -48.8), (8.8, -34.4), (11.2, -36.8), (10.6, -17.2), (7.6, -16.9), (8.6, -3), (12, -1.6),
                    (6.8, 14.6), (6.7, 42.6), (-17.3, 37.3), (-20.6, 32.9), (-26.2, 25.6), (-26.8, 11.7), (-23.6, -13.2),
                    (-29, -12.3), (-26, -30.6), (-22.4, -31.4)])
    # From the street: the box over its dark ground floor, the glass under the thin roof, the box beside it, the theatre.
    mark = ['.........##',
            '.......####',
            '####...####',
            '####...####',
            '####.######',
            '###########',
            '####.#.####',
            '####.#.####',
            '.....#.####',
            '###..#.####']
    return {'o': [outline], 'p': p, 'v': 90, 'g': mark}
