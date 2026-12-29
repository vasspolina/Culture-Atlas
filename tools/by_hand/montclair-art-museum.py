"""Montclair Art Museum, 3 South Mountain Avenue, Montclair, New Jersey.

A low pale classical front with a pedimented pavilion at each end and four Ionic columns before a recessed entrance between
them, all under one grey hipped roof. The hill falls behind it, and three later parts stand there round a flat middle: a
gabled wing on the south, a flat block with a raised room on the north, and a low bay at the back.
Albert Randolph Ross designed the museum of 1914; Beyer Blinder Belle added the new wing of 2000-2001 (Wikipedia).
Sources: the 2014 laser survey of New Jersey (USGS 3DEP): every height and wall line, above the drive at the front (113.4 m
above sea). OpenStreetMap way 381150573 agrees with it to about half a metre. Esri aerial. Photographs of the front (Real
Journey Travels, WhichMuseum, Dreamstime, Alamy) and of the south side (Reddit).
Measured: ridge 9.8, eaves 7.1, pediments 8.8, south wing 8.8 with eaves 7.0, north block 6.5 with its room at 9.6, middle
6.6 and 8.4, back bay 3.7. The ground at the back lies 6 m below the front, so the rear walls are taller than drawn.
Estimated: the columns' places, height (5.3) and thickness, and the entrance's depth (2.4), from the photographs.
Left out: roof machinery, the porch's flag and banners, windows, wall decoration, the drive and garden.

`along` runs from the front down the hill (bearing 136); `out` runs south-west along the front.
"""


def draw(h):
    B = 136
    s = h.site(B, 40.818611, -74.224167)
    p = []

    def box(a0, a1, o0, o1, top, base=0, roof=0, shape='', turn=0):
        q = h.part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        if shape:
            q[5] = (B + turn) % 360
        p.append(q)

    F, R, N, S, C = -27.3, -4.4, -9.6, 25.4, 7.9
    N1, S1, D, T = C - 5.7, C + 5.7, F + 2.4, 5.3
    # front building: pavilions, recessed entrance and its columns, lintel, roof, pediments
    box(D, R, N, S, 7.1)
    box(F, D, N, N1, 7.1)
    box(F, D, S1, S, 7.1)
    box(F, D, N1, S1, 7.1, T)
    box(F, D, N1, S1, .3)
    for d in (-3.1, -1.4, 1.4, 3.1):
        p.append(h.part(s.circle(F + .6, C + d, .42, 12), .3, T))
    box(F, R, N, S, 9.8, 7.1, 2.7, 'hipped', 0)
    box(F, R, N, N1, 8.8, 7.1, 1.7, 'gabled', 90)
    box(F, R, S1, S, 8.8, 7.1, 1.7, 'gabled', 90)
    # north block with its raised room, and the link beside it
    box(-4.4, .8, -13.4, -.5, 7.2)
    box(.8, 21, -15, -.5, 6.5)
    box(6.6, 19.2, -11.6, -2.2, 9.6, 6.5)
    # middle, its raised hall, the back bay
    box(-4.4, 20.4, -.5, 15, 6.6)
    box(-3.6, 14, 2.7, 13.4, 8.4, 6.6)
    box(20.4, 24.4, 1.2, 15.2, 3.7)
    # south wing and the link to the front building
    box(-4.4, .8, 15, 24.6, 6.5)
    box(.8, 21, 14.9, 25, 8.8, 0, 1.8, 'gabled', 90)
    o = [(F, N), (-4.4, N), (-4.4, -13.4), (.8, -13.4), (.8, -15), (21, -15), (21, 1.2), (24.4, 1.2), (24.4, 15.2), (21, 15.2), (21, 25), (F, S)]
    return {'o': [s.ring(o)], 'p': p, 'v': 155, 'g': [
        '..#.....#..',
        '.###...###.',
        '###########',
        '###########',
        '####.#.####',
        '#.##.#.##.#',
        '#.##.#.##.#',
        '####.#.####',
        '###########']}
