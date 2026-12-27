"""National Art Gallery, Islamabad: the brick galleries and theatre of the Pakistan National Council of the Arts (Naeem
Pasha and Suhail Abbasi, by the press accounts of their 1989 competition win).

Two brick blocks, each with a corner lookout, face each other across a detached entrance portal; vaulted metal scoops
light the galleries, and a half-round open-air theatre lies behind. Plan from Esri World Imagery and OpenStreetMap
(ways 1597176006 to 1597176019). The imagery leans, so every roof is moved back over its foot along the front.
Heights are counted from the brick courses in a square-on photograph of the portal, taking a course as 78 mm: portal
8.2 m, storeys 3.5 m, so about 11.8 m for the three-storey blocks; the lookouts (15.2 m) are scaled from the front
photographs. Estimated, seen only from above: the theatre's rim (12.6 m) and its sunk roof, the lower south-east wing
(6.5 m), the terrace round the open-air theatre (4 m) and its steps, the height of the scoops (2.2 m).

`along` runs south-east with the front (bearing 149.5), `out` runs south-west to the forecourt.
"""
import math


def draw(h):
    s = h.site(149.5, 33.7304831, 73.091032)
    part, p = h.part, []

    def box(a0, a1, o0, o1, z0, z1, *r):
        p.append(part(s.box(a0, a1, o0, o1), z0, z1, *r))

    def scoop(a0, a1, o0, o1, z=11.4):
        box(a0, a1, o0, o1, z, z + 2.6, 1.7, 'round')

    H = 11.8
    # The theatre block, on the left of the entrance: front bay, link, side and back bays round the square auditorium.
    box(-37, -21, 7, 15.9, 0, H)
    box(-21, -11.5, -15.5, 14.6, 0, H)
    box(-55, -46.5, -16, 6.9, 0, H)
    box(-47, -30, -35, -19, 0, H)
    box(-46.5, -21.3, -19, 7.2, 0, 9.4)
    for q in ((-46.5, -21.3, -19, -16.6), (-46.5, -21.3, 4.8, 7.2), (-46.5, -44.1, -16.6, 4.8), (-23.9, -21.3, -16.6, 4.8)):
        box(*q, 9.4, 12.6)
    scoop(-34.5, -25.3, 9.3, 15)
    scoop(-55, -51.6, -8.5, 2)
    scoop(-47, -43.8, -34, -25)
    scoop(-43.5, -30.5, -37.5, -34.6)
    scoop(-34.2, -30.5, -34.3, -25)

    # The gallery block, on the right.
    p.append(part(s.ring([(5.3, 15.9), (31.6, 15.9), (31.6, 7.4), (48.9, 7.4), (48.9, -19.5), (51.5, -23), (58, -36), (51, -42.3),
                          (39, -50), (30.5, -45), (30.5, -10.5), (11, -10.5), (11, -15.8), (5.3, -15.8)]), 0, H))
    p.append(part(s.ring([(51.5, -23), (52.5, -20), (66, -20), (66, -46.5), (51, -46.5), (51, -42.3), (58, -36)]), 0, 6.5))
    scoop(17, 28.7, 9.8, 15.6)
    scoop(35, 44.3, 1, 7)
    scoop(13.8, 39.5, -6.8, -2.2)
    scoop(36, 39.8, -20.8, -6.8)
    scoop(44.5, 48.7, -12.6, -3)
    scoop(31, 34.2, -43, -32.5)
    scoop(39.5, 42.4, -37.5, -28)
    scoop(44.5, 47.5, -37, -28.5)
    scoop(61.2, 65, -42.5, -27.5, 6.2)
    for (a0, o0), (a1, o1) in (((50.5, -24.3), (57.2, -36.2)), ((58, -38.2), (51, -41.8))):
        d = math.hypot(a1 - a0, o1 - o0)
        x, y = -(o1 - o0) / d * 1.7, (a1 - a0) / d * 1.7
        p.append(part(s.ring([(a0 + x, o0 + y), (a1 + x, o1 + y), (a1 - x, o1 - y), (a0 - x, o0 - y)]), 11.4, 14, 1.7, 'round'))
    # The low rooms in its north corner, with two more scoops.
    box(11, 27, -26, -10.5, 0, 5.5)
    scoop(12.5, 23, -21, -17.3, 5.3)
    scoop(21.7, 24.5, -30, -21, 5.3)

    # The two lookouts at the entrance: a shaft, and a wider glazed head under a cornice.
    for a in (-14.1, 7):
        box(a - 2, a + 2, 12.4, 16.6, 0, 11.4)
        box(a - 2.7, a + 2.7, 12, 17.2, 11.4, 14.6)
        box(a - 3, a + 3, 11.7, 17.5, 14.6, 15.2)

    # Between them: the hall at the back of the court, its lower front, and the portal with its three openings.
    box(-11.5, 5.3, -10.5, -1.5, 0, 11)
    box(-8, 1, -1.5, 4, 0, 7.5)
    for a0, a1 in ((-7.8, -6.3), (-5.2, -4.7), (-2.5, -2), (-.9, .6)):
        box(a0, a1, 12.6, 17, 0, 3.7)
    box(-7.8, .6, 12.6, 17, 3.7, 7.7)
    box(-8.1, .9, 12.3, 17.3, 7.7, 8.2)

    # The open-air theatre behind: a crescent terrace over a row of rooms, steps down to the stage.
    c = (-4.5, -37)
    p.append(part(s.arc(*c, 16.6, 23.4, 0, 180, 28), 0, 4))
    for k in range(4):
        p.append(part(s.arc(*c, 7.4 + 2.3 * k, 9.7 + 2.3 * k, 4, 176, 22), 0, .7 + .8 * k))
    box(-7.5, .3, -44.5, -40.5, 0, 3.2)

    outline = [s.ring([(-55, -16), (-55, 6.9), (-37, 7.2), (-37, 15.9), (-21, 15.9), (-11.4, 16.6), (-11.4, 0), (-8, 4), (-7.8, 17), (.6, 17), (1, 4), (4.3, 0),
                       (4.3, 16.6), (31.6, 15.9), (31.6, 7.4), (48.9, 7.4), (48.9, -19.5), (66, -20), (66, -46.5), (51, -46.5),
                       (39, -50), (30.5, -45), (30.5, -26), (19, -26), (18.9, -37), (-27.9, -37), (-30, -35), (-47, -35), (-47, -16)])]
    # The two lookouts over their blocks, and the arched portal between them.
    mark = ['###.....###',
            '#.#.....#.#',
            '###.....###',
            '###.....###',
            '###.....###',
            '###.###.###',
            '###.###.###',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###']
    return {'o': outline, 'p': p, 'v': 60, 'g': mark}
