"""Musee Maillol, Banyuls-sur-Mer: La Metairie, the farmhouse in the Roume valley where Aristide Maillol worked in his
last years; the museum opened there in 1994 (tourist office, Wikipedia).

A two-storey house of schist and brick, in two lengths, stands on the upper terrace with its gable towards the garden; a
low white house with a porch on square pillars leans against it below, with a short arm and a small room behind.

Sources: three photographs from the garden (tourist office Pyrenees Mediterranee); IGN aerial; OpenStreetMap. Measured:
roof edges and levels from IGN's open lidar survey (LiDAR HD), counted from the garden's level in front of the low house:
stone house 10.3 and 9.3 m to the ridge, low house 5.6, back room 2.8. Estimated: the porch's depth and its pillars.
OpenStreetMap's outline lies about 1 m off the roofs; the lidar's place is used. Left out: Maillol's tomb in the garden
and the separate house at no. 531 behind.

Frame: h.site(40) at 42.46195, 3.1067: `along` runs north-east, away from the garden, `out` south-east, down the slope.
"""


def draw(h):
    b = 40
    s = h.site(b, 42.46195, 3.1067)
    P, x = h.part, s.box

    def lean(ring, base, top, roof, way):       # a roof falling towards `way`, degrees from `along` towards `out`
        q = P(ring, base, top, roof, 'skillion')
        q[5] = (b + way) % 360
        return q

    def ridge_along(ring, base, top, roof):     # a gabled roof whose ridge runs across its longer side
        q = P(ring, base, top, roof, 'gabled')
        q[6] = 1
        return q
    p = [
        # stone house, front and back lengths, and the lean-to at the far end
        ridge_along(x(-10.6, -4.4, -2.6, 5.5), 0, 10.3, 1.0),
        ridge_along(x(-4.4, .8, -2, 5.5), 0, 9.3, .9),
        ridge_along(x(.8, 2.6, -1.8, 1.7), 0, 8.8, .4),
        # low white house: walls, the long roof coming down over the porch, the arm, the back room
        P(x(-11.2, -8, 5.5, 8.4), 0, 3.5),
        P(x(-9.9, -8, 8.4, 16.3), 0, 3.4),
        lean(x(-12.4, -8, 5.5, 16.4), 3.3, 5.6, 2.1, 180),
        lean(x(-8, -4.3, 5.5, 16.4), 0, 5.6, .9, 0),
        lean(x(-4.3, .7, 5.5, 10.3), 0, 5.5, .8, 90),
        lean(x(-4.3, 1, 10.3, 16.4), 0, 3.0, 1.2, 0),
        P(x(-12.2, -9.9, 8.4, 16.4), 0, .4),
    ]
    p += [P(x(-12.2, -11.8, o, o + .4), .4, 3.3) for o in (8.4, 11.05, 13.7, 16)]
    o = s.ring([(-10.6, -2.6), (-4.4, -2.6), (-4.4, -2), (2.6, -1.8), (2.6, 1.7), (.8, 1.7), (.8, 10.3), (1, 16.4),
                (-12.2, 16.4), (-12.2, 8.4), (-11.2, 8.4), (-11.2, 5.5), (-10.6, 5.5)])
    # the stone gable, and the porch lower on its right
    return {'o': [o], 'p': p, 'v': 15, 'g': [
        '..##.......',
        '######.....',
        '######.....',
        '#.##.#.....',
        '#.##.######',
        '######.....',
        '###########',
        '#.##.#..#.#',
        '#.##.#..#.#',
        '######..#.#']}
