"""MAS, the art museum of Santander, calle Rubio 6: a long stone palace by Leonardo Rucabado (museum's guides), closed after the
fire of 2017 and reopened in 2024.

Its side runs along the garden it shares with the Menendez Pelayo library, and an arched loggia with columns stands out from that side
over a high basement, with a stair coming down from it. The low tiled roof hides behind the parapet and is hipped at the street end.

Sources: photographs of the garden front (tourism, press, the Catastro's own), IGN's aerial and lidar, the Catastro's plan, which
OpenStreetMap matches. Measured: the plan; parapet about 15.5 m and ridge 17 (the street falls some 2 m along the building, so
lidar gives 14.5 to 17.5). Estimated: heights inside the loggia, the stair, the lines of the roof. Left out: spires, balusters, coats
of arms, skylights, the shallow columns of the street end, and the two libraries beside it, which are not the museum.

Frame: h.site(168) at 43.462406, -3.812536: `along` runs south to calle Rubio's corner, `out` west to the garden, in metres.
"""


def draw(h):
    s = h.site(168, 43.462406, -3.812536)
    P, b, r = h.part, s.box, s.ring

    def lean(ring, down):
        q = P(r(ring), 15.2, 17, 1.8, 'skillion')
        q[5] = down
        return q
    body = [(-21.5, -10.4), (-11.7, -10.2), (17.9, -8.6), (20.3, -19), (14, -20.4), (-21.5, -19.8)]
    back = [(-21.5, -19.8), (-13.2, -25), (-8.5, -25), (-8.5, -20.2)]
    A, B, C, D = (-21.5, -11.2), (17, -9.5), (19.1, -18.7), (-21.5, -19.2)
    m, n = (-21.5, -15.2), (12.5, -14.9)
    p = [
        P(r(body), 0, 15.2), P(r(back), 0, 14.2),
        lean([A, B, n, m], 258), lean([D, C, n, m], 78), lean([B, C, n], 168),
        # the loggia: basement, two solid flanks, the arch between them, the attic over it
        P(r([(4.4, -9.4), (4.4, -6.5), (5, -5.6), (15.8, -5.1), (16.8, -6.3), (17.2, -8.7)]), 0, 3.6),
        P(r([(4.4, -9.4), (4.4, -6.5), (5, -5.6), (8.2, -5.5), (8.2, -9.2)]), 3.6, 11),
        P(r([(12.8, -8.9), (12.8, -5.3), (15.8, -5.1), (16.8, -6.3), (17.2, -8.7)]), 3.6, 11),
        P(b(8.2, 12.8, -9.1, -5.4), 9, 11),
        P(b(7.8, 13.2, -5.4, -3.2), 0, 3.6)]
    p += [P(b(7.8 - 1.3 * (i + 1), 7.8 - 1.3 * i, -5.4, -3.2), 0, 3 - .7 * i) for i in range(4)]
    return {'o': [r(body)], 'p': p, 'v': 52, 'g': [
        '...........',
        '.....##....',
        '###########',
        '#.........#',
        '#.#.#######',
        '#...#.....#',
        '#.#.#.###.#',
        '#.#.#.###.#',
        '#...#.###.#',
        '#.#########',
        '###########']}
