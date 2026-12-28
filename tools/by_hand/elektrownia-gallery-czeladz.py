"""Elektrownia Contemporary Art Gallery, ul. Dehnelow 45, Czeladz: the brick power house of the Saturn coal mine.

A wide gabled engine hall with two raised skylights, a square water tower with a battlemented head against its east
side, a gabled wing beyond the tower and, at the south end, a modern stair tower in brick and glass.
Jozef Pius Dziekonski designed the power house (1902 to 1908), as the atlas record says.
Sources: Poland's open lidar surface (0.5 m cells), the OpenStreetMap outline (it agrees with the lidar to about half
a metre) and photographs from all round (cegielniadabrowka.pl, arkada.one, wikizaglebie.org).
Measured: every roof height and slope, the gable tops, the skylights, both towers, the level of the tower balcony,
the two door canopies. Heights count from the paving at the south entrance.
Estimated from the photographs: how far the head of the water tower stands out over its shaft (0.3 m).
Merlons, friezes, windows, railings, lettering, ramps and the machines on the stair tower's roof are left out.

`along` runs across the engine hall towards the east (bearing 87.2), `out` towards the stair tower in the south.
"""

E, S, W, N = 87.2, 177.2, 267.2, 357.2


def draw(h):
    s = h.site(87.2, 50.308226, 19.062071)
    p = []

    def slope(a0, a1, o0, o1, base, low, high, down):
        q = h.part(s.box(a0, a1, o0, o1), base, high, high - low, 'skillion')
        q[5] = down
        p.append(q)

    # the engine hall: one long slope to the west, one to the east that runs lower south of the tower
    r, n, o = -8.6, -23.9, 12.5
    slope(-19.4, r, n, o, 0, 8.45, 11.8, W)
    slope(r, 2.8, n, -.7, 0, 8.05, 11.8, E)
    slope(r, 8.3, -.7, o, 0, 6.25, 11.8, E)
    # its gable walls, standing above the roof, with corner piers
    for o0, o1, a1 in ((-24.8, n, 2.8), (o, 13.3, 2.2)):
        slope(-19.3, r, o0, o1, 0, 9.45, 12.65, W)
        slope(r, a1, o0, o1, 0, 9.2, 12.65, E)
    for a0, a1, o0, o1 in ((-19.8, -18.3, -25.1, -23.6), (1.6, 3.1, -25.1, -23.6), (-20.1, -18.6, 12.0, 13.6)):
        p.append(h.part(s.box(a0, a1, o0, o1), 0, 9.55))
    # the skylights along the ridge
    for o0, o1 in ((-16.3, -7.4), (-4.4, 5.2)):
        p.append(h.part(s.box(-10.3, -6.9, o0, o1), 10.9, 13.25, .8, 'gabled'))

    # the water tower: shaft, balcony, wider head with a parapet and corner blocks
    p.append(h.part(s.box(.9, 6.2, -10.3, -1.0), 0, 11.1))
    p.append(h.part(s.box(.6, 7.3, -11.4, .1), 11.1, 11.3))
    p.append(h.part(s.box(.9, 6.2, -10.3, -1.0), 11.3, 13.2))
    a0, a1, o0, o1 = .6, 6.5, -10.6, -.7
    p.append(h.part(s.box(a0, a1, o0, o1), 13.2, 14.05))
    for b in ((a0, a1, o0, o0 + .5), (a0, a1, o1 - .5, o1), (a0, a0 + .5, o0 + .5, o1 - .5), (a1 - .5, a1, o0 + .5, o1 - .5)):
        p.append(h.part(s.box(*b), 14.05, 14.8))
    for a in (a0 - .1, a1 - .8):
        for q in (o0 - .1, o1 - .8):
            p.append(h.part(s.box(a, a + .9, q, q + .9), 13.2, 15.4))

    # the east wing: a gabled roof and a gable wall with corner piers
    p.append(h.part(s.box(6.2, 15.7, -10.1, -.9), 0, 8.65, 1.5, 'gabled'))
    q = h.part(s.box(15.6, 16.4, -10.1, -.9), 0, 9.2, 1.4, 'gabled')
    q[6] = 1
    p.append(q)
    for q in (-10.3, -1.9):
        p.append(h.part(s.box(15.4, 16.7, q, q + 1.2), 0, 8.45))

    # the stair tower, its roof sunk behind the walls
    a0, a1, o0, o1 = 2.2, 8.6, 12.8, 19.8
    p.append(h.part(s.box(a0, a1, o0, o1), 0, 8.1))
    for b in ((a0, a1, o0, o0 + .5), (a0, a1, o1 - .5, o1), (a0, a0 + .5, o0 + .5, o1 - .5), (a1 - .5, a1, o0 + .5, o1 - .5)):
        p.append(h.part(s.box(*b), 8.1, 9.4))

    # canopies over the south and west doors
    p.append(h.part(s.box(-5.2, -.1, 13.3, 15.8), 3.9, 4.05))
    p.append(h.part(s.box(-20.8, -19.4, -7.2, -3.3), 3.2, 3.35))

    outline = [(-19.8, -25.1), (3.1, -25.1), (3.1, -11.4), (7.3, -11.4), (7.3, -10.3), (16.7, -10.3), (16.7, -.7),
               (8.3, -.7), (8.3, 12.8), (8.6, 12.8), (8.6, 19.8), (2.2, 19.8), (2.2, 13.6), (-20.1, 13.6), (-20.1, 12.0),
               (-19.4, 12.0), (-19.4, -23.6), (-19.8, -23.6)]
    return {
        'o': [s.ring(outline)],
        'p': p,
        'v': 235,
        'g': ['...#.#.#...',
              '...#####...',
              '...#.#.#...',
              '...#####...',
              '....###....',
              '.##.###.###',
              '###########',
              '#.###.#.#.#',
              '#.#.#.#.#.#',
              '#.#######.#'],
    }
