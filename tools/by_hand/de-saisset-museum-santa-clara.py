"""de Saisset Museum, Santa Clara University, California.

A low rendered block with a higher hall across it: the hall has a tiled hipped roof cut off flat at the top, and two
low blocks stand in front of it either side of the recessed entrance, over a terrace with six steps.

Sources: the 2020 laser survey of Santa Clara County (USGS 3DEP, about 40 points a square metre): every height, the wall
lines, the terrace and the steps, above the paving at the foot of the steps (24.1 m above sea). OpenStreetMap way
277753316: same shape, but 1 to 1.5 m too far west and square at two corners where the survey has steps. Esri aerial and
about eight photographs of the front (Alamy, visitors' pictures) agree.
Measured: low wings 5.5 to 5.6, higher block west of the hall 7.0 (its edge; the roof inside lies at 6.1 to 6.7), hall
eaves 7.5, top of its slopes 9.1, sunken flat 8.1, front blocks 5.6, terrace 1.1.
Estimated: how far the hall's wall stands back under the eaves.
Left out: machinery on the roof, planters, cheek walls, the wall line under the roof edge.

`along` runs 65.9 degrees (east-north-east) with the front, `out` runs south-south-east, to the palms.
"""


def draw(h):
    s = h.site(65.9, 37.34993, -121.94066)
    p = []

    def flat(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def slope(pts, falls):
        q = h.part(s.ring(pts), 7.3, 9.1, 1.6, 'skillion')
        q[5] = falls % 360
        p.append(q)

    # west end and the higher block beside the hall
    p.append(h.part(s.ring([(-17.2, -10.3), (-9, -10.3), (-9, -7), (-13.7, -7), (-13.7, 8.6), (-17.2, 8.6)]), 0, 5.4))
    flat(-13.7, 5.1, -7, 8.7, 7.0)
    flat(-17, -11.3, -13.2, -10.3, 4.3)
    flat(-9, 5.1, -10.1, -7, 4.3)
    # the hall and its roof
    flat(5.1, 15.8, -10.1, 8.8, 7.3)
    A, B, C, D = (4.9, -10.4), (16.0, -10.4), (16.0, 9.2), (4.9, 9.2)
    a, b, c, d = (7.6, -7.9), (12.9, -7.9), (12.9, 6.2), (7.6, 6.2)
    slope([A, B, b, a], 335.9)
    slope([B, C, c, b], 65.9)
    slope([C, D, d, c], 155.9)
    slope([D, A, a, d], 245.9)
    p.append(h.part(s.ring([a, b, c, d]), 7.3, 8.1))
    # east wing
    east = [(15.8, -11.7), (23.4, -11.7), (23.4, -7.9), (26.9, -7.9), (26.9, -4.4), (28.1, -4.4), (28.1, 8.6), (15.8, 8.6)]
    p.append(h.part(s.ring(east), 0, 5.5))
    # front blocks, terrace and steps
    flat(4.3, 8.6, 8.8, 10.6, 5.6)
    flat(12.2, 16.3, 8.8, 10.6, 5.6)
    flat(4.3, 16.5, 8.8, 13.1, 1.1)
    for i in range(5):
        flat(8, 12.4, round(13.1 + i * 0.42, 2), round(13.52 + i * 0.42, 2), round(0.92 - i * 0.18, 2))
    o = [(-17.2, -10.3), (-17, -10.3), (-17, -13.2), (-11.3, -13.2), (-11.3, -10.3), (-9, -10.1), (5.1, -10.1), (15.8, -10.4)] + east[:-1] + [
        (16.5, 8.6), (16.5, 13.1), (12.4, 13.1), (12.4, 15.2), (8, 15.2), (8, 13.1), (4.3, 13.1), (4.3, 8.7), (-13.7, 8.6), (-17.2, 8.6)]
    return {'o': [s.ring(o)], 'p': p, 'v': 336, 'g': [
        '...........',
        '...#####...',
        '..#######..',
        '..#.....#..',
        '#####.#####',
        '#####.#####',
        '###.#.#.###',
        '#####.#####',
        '...#####...',
        '..#######..']}
