"""Newport Art Museum, 76 Bellevue Avenue, Newport, Rhode Island: its two exhibition buildings on one lawn.

North: the John N. A. Griswold House, designed by Richard Morris Hunt in 1864 (the museum's own page), a timber-framed
house with steep gables to all sides, a polygonal bay at the north-west corner, a veranda round the avenue side and a
long low wing behind. South: the Cushing building by Delano & Aldrich, about 1920, a one-storey gallery with a domed
round portico to the avenue, a bowed porch to the lawn, two hipped rooflights and a glazed lantern.
The museum's school stands apart on another street and is not drawn.

Measured in the open USGS laser survey of 2022, above the drive in front of the house (27.9 m above sea): ridges
12.4 to 12.8 m, eaves 8.8 to 9.5, veranda 4.5, entrance porch 8.2, rear wing 9.9; gallery 6.6, rooflights 8.2, lantern
10.6, portico dome 7.5. Roof planes and plan come from the same survey, which agrees with OpenStreetMap's outlines
within half a metre. Estimated from photographs: posts, columns, and the floor of the veranda.

`along` runs east (bearing 84) from Bellevue Avenue, `out` runs south across the lawn.
"""


def draw(h):
    s = h.site(84, 41.4855, -71.3082)
    P = []

    def box(a0, a1, o0, o1, lo, hi, roof=0, shape=''):
        P.append(h.part(s.box(a0, a1, o0, o1), lo, hi, roof, shape))

    def ns(a0, a1, o0, o1, eave, ridge, lo=0):             # a gabled block, ridge running with `out`
        m = (a0 + a1) / 2
        box(a0, a1, o0, o1, lo, eave)
        P.append(s.slope(((a0, o0), (a0, o1)), ((m, o0), (m, o1)), eave, ridge))
        P.append(s.slope(((a1, o0), (a1, o1)), ((m, o0), (m, o1)), eave, ridge))

    def ew(a0, a1, o0, o1, eave, ridge, lo=0):             # the same, ridge running with `along`
        m = (o0 + o1) / 2
        box(a0, a1, o0, o1, lo, eave)
        P.append(s.slope(((a0, o0), (a1, o0)), ((a0, m), (a1, m)), eave, ridge))
        P.append(s.slope(((a0, o1), (a1, o1)), ((a0, m), (a1, m)), eave, ridge))

    # --- Griswold House: the middle, with its nearly flat top
    box(-3.9, 14.9, -31.2, -15.6, 0, 9.1)
    box(0, 11.5, -27, -19.6, 9.1, 12.8)
    P.append(s.slope(((0, -31.2), (11.5, -31.2)), ((0, -27), (11.5, -27)), 9.1, 12.6))
    P.append(s.slope(((-5.9, -15.6), (14.9, -15.6)), ((-5.9, -19.6), (11.5, -19.6)), 9.1, 12.4))
    P.append(s.slope(((14.9, -31.2), (14.9, -15.6)), ((11.5, -31.2), (11.5, -19.6)), 9.1, 12.5))
    P.append(s.slope(((-3.9, -31.2), (-3.9, -19.6)), ((0, -31.2), (0, -19.6)), 9.1, 12.5))
    # gables: two to the north, one to the avenue, one to the lawn
    ns(-3.9, 4.0, -32.3, -26.0, 9.0, 12.4)
    ns(8.0, 14.9, -32.3, -26.0, 9.1, 12.4)
    ew(-5.9, 1.0, -23.6, -15.6, 9.1, 12.4)
    ns(1.6, 9.6, -19.6, -12.9, 8.8, 12.4)
    ns(4.0, 7.4, -30.6, -26.8, 10.0, 11.7, 9.1)            # the small one between the north gables
    # polygonal bay at the north-west corner, bay with a hipped top towards the lawn
    P.append(h.part(s.circle(-2.7, -26.2, 2.3, 8), 0, 10.6))
    P.append(h.part(s.circle(-2.7, -26.2, 2.6, 8), 10.6, 12.3, 1.7, 'pyramidal'))
    box(9.3, 13.4, -20.0, -15.2, 0, 10.4)
    box(9.1, 13.6, -20.4, -15.0, 10.4, 12.6, 2.2, 'hipped')
    # the entrance porch, a room on posts
    for a in (2.9, 5.0, 6.8, 9.0):
        box(a - .25, a + .25, -34.5, -34.0, 0, 3.2)
    box(2.4, 9.5, -34.7, -32.2, 3.2, 6.6)
    ns(3.6, 7.8, -34.7, -30.6, 6.6, 8.2, 3.2)
    # the veranda
    box(-8.3, 1.6, -15.6, -13.2, 0, .5)
    box(-8.3, -3.9, -28.2, -15.6, 0, .5)
    P.append(h.part(s.ring([(-8.7, -12.8), (1.6, -12.8), (1.6, -15.6), (-5.9, -15.6), (-5.9, -23.6), (-3.9, -23.6), (-3.9, -31),
                            (-5.6, -30.5), (-7.8, -28.3), (-8.7, -25.8)]), 4.2, 4.5))
    for a, o in ((-8.2, -13.3), (-5.0, -13.3), (-1.8, -13.3), (1.2, -13.3), (-8.2, -16.5), (-8.2, -19.7), (-8.2, -22.8), (-8.0, -26.0),
                 (-6.4, -29.2)):
        box(a - .15, a + .15, o - .15, o + .15, 0, 4.2)
    # the lower part behind, and the long wing
    box(14.9, 20.2, -30.0, -18.0, 0, 6.4)
    box(14.9, 20.2, -26.4, -18.0, 6.4, 9.1)
    P.append(s.slope(((14.9, -30.0), (20.2, -30.0)), ((14.9, -26.4), (20.2, -26.4)), 6.4, 9.1))
    ns(12.9, 20.3, -19.6, -12.9, 6.0, 8.9)
    box(20.2, 21.6, -19.6, -14.4, 0, 6.6)
    box(20.2, 37.0, -33.9, -19.8, 0, 6.5)
    box(20.2, 40.2, -29.0, -24.0, 6.5, 9.9)
    P.append(s.slope(((20.2, -33.9), (40.2, -33.9)), ((20.2, -29.0), (40.2, -29.0)), 6.5, 9.9))
    P.append(s.slope(((20.2, -19.8), (40.2, -19.8)), ((20.2, -24.0), (40.2, -24.0)), 6.5, 9.9))
    ns(36.0, 44.4, -33.9, -19.8, 6.5, 9.9)

    # --- the Cushing building
    wall = [(-11.9, 13.0), (21.2, 12.7), (21.2, 18.2), (26.5, 18.1), (26.6, 24.8), (-11.9, 25.4)]
    P.append(h.part(s.ring(wall), 0, 6.6))
    box(-3.3, 3.7, 14.4, 24.2, 6.6, 8.3, 1.7, 'hipped')
    box(11.2, 20.0, 14.3, 24.0, 6.6, 8.2, 1.6, 'hipped')
    P.append(h.part(s.circle(15.4, 19.1, 1.75, 8), 6.6, 10.6))
    # round portico to the avenue
    c = (-12.0, 19.1)
    P.append(h.part(s.circle(*c, 2.9, 32), 0, .6))
    for a, o in ((-14.1, 19.9), (-14.1, 18.3), (-13.1, 21.0), (-13.1, 17.2)):
        P.append(h.part(s.circle(a, o, .2, 10), .6, 5.0))
    P.append(h.part(s.circle(*c, 2.5, 32), 5.0, 6.5))
    P.append(h.part(s.circle(*c, 2.2, 32), 6.5, 7.5, 1.0, 'dome'))
    # bowed porch to the lawn
    bow = [(3.7, 13.1), (3.7, 11.4), (4.9, 10.2), (8.3, 10.2), (9.5, 11.4), (9.5, 13.1)]
    P.append(h.part(s.ring(bow), 0, .5))
    P.append(h.part(s.ring(bow), 5.0, 6.4))
    for a, o in ((4.2, 11.7), (5.2, 10.7), (8.0, 10.7), (9.0, 11.7)):
        P.append(h.part(s.circle(a, o, .22, 10), .5, 5.0))

    o = [s.ring([(-8.7, -12.8), (20.3, -12.8), (20.3, -19.8), (44.4, -19.8), (44.4, -33.9), (20.2, -33.9), (20.2, -30), (14.9, -30),
                 (14.9, -32.3), (9.5, -32.3), (9.5, -34.7), (2.4, -34.7), (2.4, -32.3), (-3.9, -32.3), (-3.9, -31), (-5.6, -30.5),
                 (-7.8, -28.3), (-8.7, -25.8)]),
         s.ring([(-14.9, 19.1), (-11.9, 16.2), (-11.9, 13.0), (3.7, 13), (3.7, 11.4), (4.9, 10.2), (8.3, 10.2), (9.5, 11.4), (9.5, 12.8),
                 (21.2, 12.7), (21.2, 18.2), (26.5, 18.1), (26.6, 24.8), (-11.9, 25.4), (-11.9, 22.0)])]
    return {'o': o, 'p': P, 'v': 130,
            'g': ['...#....#..', '..###..###.', '.####.#####', '###########', '.#.##.#.##.', '.##########', '.#.##.#.##.',
                  '###########', '#.#.#.#.#.#']}
