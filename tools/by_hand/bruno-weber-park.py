"""Bruno Weber Park, Zur Weinrebe 3, Dietikon: the buildings of the sculpture park that Bruno Weber (1931-2011) began in
1962 (Wikipedia): his house with its tower, partly open to visitors, and, 50 m to the south-west, the hall of the water
garden (Wassergartensaal) with the double pyramid beside it (both named on weberpark.ch or OpenStreetMap).

Measured: heights and roof plans from swisstopo's open lidar surface less its terrain model (2024, 0.5 m). The house is
measured from the garden terrace before its front (447.4 m above sea; the slope behind is 2.6 m lower), the hall from the
path at the pond (450.2 m) and the pyramids from the ground at their door (450.0 m). House: gallery roof 6.5 m, attic ridge
10.7, rear terrace 3.1, tower rim 18.3, dome 20.9, cap of the lantern 26.5 (its spike reaches 28.3 and is left out), side
turret 22. Hall roof 4.1 m, pyramids 7.8 and 8.1 m. The OpenStreetMap outlines fit the hall and the pyramids; the house
was set by the lidar.
Estimated, from photographs (the garden front, the pond side, the south-west, an aerial): the gallery floor at 2.7 m, the
belvedere's floor at 12 m, the width of the shaft under it, the split between the lantern's drum and its cap, and the
number of posts.
Left out: all sculpture (the dragon walk round the pond, gates, figures, spikes and masks on the roofs), the workers'
pavilion under the trees, of which no clear photograph was found, and the covers laid on the hall's roof.

House: `along` runs north-north-west (bearing 337) with the garden front, `out` runs away from the garden, towards the
valley, from the record's pin. Hall: bearing 325, from a point of its own.
"""


def draw(h):
    s = h.site(337, 47.405449, 8.381321)
    p = []

    def add(ring, base, top, roof=0, shape=''):
        p.append(h.part(ring, base, top, roof, shape))

    def post(t, a, o, base, top, w=0.16):
        add(t.box(a - w, a + w, o - w, o + w), base, top)

    # house: two storeys behind a gallery on the garden side and the south-west end, attic under a low hipped roof
    add(s.box(-0.6, 9.5, -7.4, -2.3), 0, 6.2)
    gallery = [(-2.2, -9.7), (9.3, -9.7), (9.3, -7.4), (-0.6, -7.4), (-0.6, -2.3), (-2.2, -2.3)]
    add(s.ring(gallery), 2.7, 3.7)
    add(s.ring(gallery), 6.2, 6.5)
    for a in (-2.0, -0.2, 1.6, 3.4, 5.2, 7.0, 8.8):
        post(s, a, -9.5, 0, 6.2)
    for o in (-7.1, -4.8, -2.5):
        post(s, -2.0, o, 0, 6.2)
    add(s.box(-0.4, 9.4, -7.0, -2.5), 6.2, 10.7, 1.8, 'hipped')
    add(s.box(-0.1, 9.8, -2.3, 2.7), 0, 3.1)                                 # rear terrace

    # tower: shaft, open belvedere with a balcony, dome, lantern
    A, O = 12.2, -5.2
    add(s.circle(A, O, 3.3, 8), 0, 12.0)
    add(s.circle(A, O, 4.3, 8), 12.0, 13.1)
    add(s.circle(A, O, 3.2, 8), 13.1, 17.5)
    import math
    for i in range(8):
        t = math.radians(45 * i)
        post(s, A + 4.0 * math.cos(t), O + 4.0 * math.sin(t), 13.1, 17.5)
    add(s.circle(A, O, 4.4, 8), 17.5, 18.3)
    add(s.circle(A, O, 3.7, 24), 18.3, 20.9, 2.6, 'dome')
    add(s.circle(A, O, 1.1, 8), 20.6, 23.3)
    add(s.circle(A, O, 1.45, 16), 23.3, 26.5, 2.4, 'dome')
    add(s.circle(8.7, -1.5, 0.8, 8), 0, 20.2)                                # glazed side turret
    add(s.circle(8.7, -1.5, 0.95, 8), 20.2, 22.0, 1.8, 'cone')

    # bays at the tower's foot: the open balcony to the north, the closed one towards the valley
    add(s.box(10.2, 15.0, -8.2, -1.0), 0, 6.5)
    bay = [(13.6, -9.8), (16.3, -9.8), (17.3, -8.4), (17.3, 0.0), (15.0, 0.0), (15.0, -8.2), (13.6, -8.2)]
    add(s.ring(bay), 2.7, 3.7)
    add(s.ring(bay), 6.1, 6.5)
    for a, o in ((13.8, -9.6), (16.1, -9.6), (17.1, -8.2), (17.1, -5.6), (17.1, -3.0), (17.1, -0.3)):
        post(s, a, o, 0, 6.1)
    add(s.circle(15.7, -8.9, 0.8, 8), 6.5, 8.3, 1.8, 'cone')
    add(s.ring([(9.8, -1.6), (16.4, -1.6), (16.4, 2.0), (15.2, 3.1), (11.0, 3.1), (9.8, 2.0)]), 0, 9.4)

    # hall of the water garden: flat roof carried in front by posts along the pond
    t = h.site(325, 47.405018, 8.380923)
    hall = [(10.6, 13.3), (-5.9, 14.6), (-7.8, 12.9), (-7.7, 1.8), (-9.2, 1.1), (-10.4, -0.5), (-10.4, -2.7), (-9.3, -4.1),
            (-7.8, -4.7), (-7.4, -15.2), (-0.5, -18.9), (4.7, -18.9), (5.5, -7.6), (8.7, -7.2)]
    add(t.ring(hall), 3.4, 4.1)
    add(t.ring([(10.4, 13.1), (-5.3, 14.3), (-5.4, -16.0), (-0.5, -18.6), (4.5, -18.6), (5.3, -7.4), (8.5, -7.0)]), 0, 3.4)
    for a, o in ((-7.4, 12.4), (-7.4, 8.9), (-7.4, 5.4), (-7.4, 2.0), (-9.9, -0.4), (-9.9, -2.8), (-7.4, -5.0), (-7.2, -8.3),
                 (-7.1, -11.6), (-7.0, -14.8)):
        post(t, a, o, 0, 3.4, 0.2)

    # double pyramid
    left, right = t.box(-7.6, -0.8, 16.3, 23.0), t.box(-3.7, 4.3, 16.3, 23.0)
    add(left, 0, 7.8, 6.8, 'pyramidal')
    add(right, 0, 8.1, 7.1, 'pyramidal')
    add(t.box(-0.8, 1.0, 20.5, 24.3), 0, 4.4, 1.6, 'gabled')                 # its door

    house = s.ring([(-2.2, -9.7), (9.3, -9.7), (16.3, -9.8), (17.3, -8.4), (17.3, 0.0), (16.4, 0.0), (16.4, 2.0), (15.2, 3.1),
                    (11.0, 3.1), (9.8, 2.7), (-0.1, 2.7), (-0.1, -2.3), (-2.2, -2.3)])
    g = ['..#........',
         '.###.......',
         '..#........',
         '.###.......',
         '#####......',
         '#.#.#......',
         '#####......',
         '.###.#####.',
         '.##########',
         '####.#.#.#.',
         '###########']
    return {'o': [house, t.ring(hall), t.box(-7.6, 4.3, 16.3, 23.0)], 'p': p, 'v': 67, 'g': g}
