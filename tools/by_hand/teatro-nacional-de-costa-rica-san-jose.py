"""Teatro Nacional de Costa Rica, San José: the opera house on the Plaza de la Cultura, its front to the west.

A two-storey front with a pedimented middle and three statues; behind it the wider body with a low metal roof; over the
stage a tall square dome with curved sides and a flat, crested top; a narrower block at the back.

Plan measured on Esri World Imagery (0.1 m a pixel), moved about 1 m to sit in OpenStreetMap's outline, which is a plain
rectangle of the right width. Heights are estimates, none is published: the front scaled from a square-on photograph
against its measured 28 m width (eaves 10.6 m, pediment 13 m, statue 16.6 m), the dome (20.5 m) from a photograph of the
north side.

`along` runs from the front to the back, slightly south of east (95.7 degrees); `out` runs south, to Avenida 2.
"""


def draw(h):
    s = h.site(95.7)
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    m = 0.5                                           # the axis
    # The front: a darker ground floor, a cornice line, and the upper storey.
    box(-36.0, -23.0, m - 14.1, m + 14.1, 0, 5.0)
    box(-35.7, -23.0, m - 13.8, m + 13.8, 5.0, 10.0)
    box(-36.2, -23.0, m - 14.3, m + 14.3, 10.0, 10.7)
    box(-34.6, -23.0, m - 13.0, m + 13.0, 10.7, 11.6, 0.9, 'hipped')
    # Its middle, a little forward, with the pediment in steps, and the statues.
    box(-37.0, -30.0, m - 6.7, m + 6.7, 0, 10.7)
    for half, z0, z1 in ((6.9, 10.7, 11.3), (5.3, 11.3, 11.9), (3.4, 11.9, 12.5), (1.5, 12.5, 13.0)):
        box(-37.2, -31.0, m - half, m + half, z0, z1)
    box(-37.0, -35.8, m - 0.6, m + 0.6, 13.0, 14.0)
    box(-36.7, -36.1, m - 0.35, m + 0.35, 14.0, 16.6)
    for o in (m - 6.2, m + 6.2):
        box(-37.0, -35.8, o - 0.6, o + 0.6, 11.3, 12.3)
        box(-36.7, -36.1, o - 0.3, o + 0.3, 12.3, 14.2)
    # The iron porch: a thin roof on posts.
    box(-40.0, -37.0, m - 6.7, m + 6.7, 4.3, 4.8)
    for o in (-6.4, -2.2, 2.2, 6.4):
        box(-39.9, -39.5, m + o - 0.2, m + o + 0.2, 0, 4.3)
    # The body, with a cornice and its low roof, and the raised strips on it.
    box(-23.1, 20.0, m - 17.3, m + 17.7, 0, 10.6)
    box(-23.4, 20.2, m - 17.6, m + 18.0, 10.6, 11.2)
    box(-23.0, 20.0, m - 17.2, m + 17.6, 11.2, 13.6, 2.4, 'gabled')
    box(-15.0, -5.0, m - 1.3, m + 1.3, 13.0, 14.2, 0.6, 'gabled')
    # The back block.
    box(20.0, 28.4, m - 13.9, m + 14.5, 0, 10.8)
    box(20.0, 28.6, m - 14.1, m + 14.7, 10.8, 11.8, 1.0, 'hipped')
    # The dome over the stage: a square drum, then its curved sides in steps to a crested flat top.
    a0, a1, o0, o1 = 3.6, 19.4, -10.9, 13.3
    for d, z0, z1 in ((0, 11.2, 14.4), (0.3, 14.4, 15.6), (0.8, 15.6, 16.7), (1.5, 16.7, 17.7), (2.3, 17.7, 18.5), (3.2, 18.5, 19.1)):
        box(a0 + d, a1 - d, o0 + d, o1 - d, z0, z1)
    box(6.9, 16.3, -6.8, 9.0, 19.1, 19.9)
    box(6.6, 16.6, -7.1, 9.3, 19.9, 20.5)
    outline = [(-37.0, m - 6.7), (-36.0, m - 6.7), (-36.0, m - 14.1), (-23.1, m - 14.1), (-23.1, m - 17.3), (20.0, m - 17.3),
               (20.0, m - 13.9), (28.4, m - 13.9), (28.4, m + 14.5), (20.0, m + 14.5), (20.0, m + 17.7), (-23.1, m + 17.7),
               (-23.1, m + 14.1), (-36.0, m + 14.1), (-36.0, m + 6.7), (-37.0, m + 6.7)]
    # Its mark: the front, three statues over the pediment.
    mark = ['.....#.....',
            '..#..#..#..',
            '..#.###.#..',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # From the square before the front: the camera looks east.
    return {'o': [s.ring(outline)], 'p': p, 'v': 88, 'g': mark}
