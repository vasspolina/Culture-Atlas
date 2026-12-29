"""Museo Barjola, calle Trinidad 17, Gijon: the 17th-century palace of the Jove Huergo family and, at its north end, the chapel of the
Trinity, finished in 1676 (tourism pages), opened up inside as one museum.

The old stone front bends slightly along the street, three storeys high; the chapel's stands on the same line and ends in a stepped
gable with a bell arch. Behind them the walls are plain concrete under one shallow roof.

Sources: photographs of the front from both ends and of the rear wall (the museum's builder, tourism, the Catastro), the national
aerial, IGN lidar, the Catastro's plan. Measured: the plan, eaves about 11.5 m, roof 14.6 to 15.2 at the middle, where its two slopes meet in a
low step. Estimated: the height of the bell gable, about 17 m, from the photographs. Left out: windows, balconies, the roof's
glazing and railing, and the office block north of the chapel (Edificio Trinidad), which is another building.

Frame: h.site(30) at 43.544236, -5.663748: `along` runs north-east with the front, `out` south-east to the rear wall, in metres.
"""


def draw(h):
    s = h.site(30, 43.544236, -5.663748)
    P, b, r = h.part, s.box, s.ring
    body = [(-19.9, -.2), (-10.8, .7), (-.4, .4), (8.5, -.2), (8.6, 6), (9, 12.7), (10.4, 14.5), (8.7, 18), (-20.1, 17)]

    def lean(ring, z1, down):
        q = P(r(ring), 11.5, z1, z1 - 11.5, 'skillion')
        q[5] = down
        return q
    p = [
        P(r(body), 0, 11.5),
        lean([(-19.7, 1.2), (8.5, 1.2), (8.6, 8.2), (-19.8, 8.2)], 14.6, 300),
        lean([(-19.8, 8.2), (8.6, 8.2), (8.8, 17.6), (-20, 16.8)], 15.2, 120),
        # the chapel's gable and bell arch
        P(b(-.5, 8.5, .1, 1.2), 11.5, 12.1),
        P(b(1, 7, .1, 1.2), 12.1, 13.1), P(b(2.1, 5.9, .1, 1.2), 13.1, 13.8),
        P(b(2.7, 3.4, .1, 1.2), 13.8, 16), P(b(4.6, 5.3, .1, 1.2), 13.8, 16), P(b(2.5, 5.5, .1, 1.2), 16, 17)]
    return {'o': [r(body)], 'p': p, 'v': 92, 'g': [
        '.###.......',
        '.#.#.......',
        '.###.......',
        '###########',
        '#..#.#.#.##',
        '#..#......#',
        '#..#.#.#.##',
        '#..#......#',
        '##.#.#.#.##',
        '##.#.#.#.##']}
