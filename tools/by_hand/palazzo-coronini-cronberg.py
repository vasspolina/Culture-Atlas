"""Palazzo Coronini Cronberg, Viale XX Settembre 14, Gorizia: the counts' house in its park, now the foundation's museum: a long yellow block of three
floors, a wing and a short pavilion closing the pool court behind it, a balcony on four columns at the door, and a two-storey loggia that ties the house
to the chapel.

Measured, from the region's open 1:5,000 map (building volumes with foot and eaves levels): the plan and every eaves height: house 11.2 m, wing 11.6,
pavilion 12.0, loggia 9.0, chapel range 6.3, balcony 4.3. A photograph of the pool court gives the same height for the house. Roof lines are laid out from
the region's 10 cm true orthophoto.
Estimated: how far the roofs rise (about 20 degrees), the attic over the pool court, the double stair and the loggia's arches (all from photographs).
Left out: the stables beyond the chapel, dormers, statues, the pool. The chapel's small bell-cote is left out too.

`along` runs east-north-east with the front (bearing 64), `out` south-south-east to the pool.
"""


def draw(h):
    s = h.site(64, 45.9492, 13.6203)
    r, b, part = s.ring, s.box, h.part
    E = 11.2
    N, EA, S, W = 334, 64, 154, 244

    def lean(ring, low, high, falls):
        q = part(r(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = falls
        return q
    A, B = (-2.2, 0), (12.2, 0)
    # house
    p = [part(b(-10.7, 20.4, -8.1, 8.6), 0, E),
         lean([(-11.1, -8.6), (20.8, -8.6), B, A], E, 14.3, N), lean([(-11.1, 8.9), (20.8, 8.9), B, A], E, 14.3, S),
         lean([(-11.1, -8.6), A, (-11.1, 8.9)], E, 14.3, W), lean([(20.8, -8.6), B, (20.8, 8.9)], E, 14.3, EA)]
    # wing with its gable to the garden, pavilion with a hip
    p += [part(b(-10.7, -4.4, 6.8, 28.2), 0, 11.6), lean([(-11.1, 6.8), (-7.55, 6.8), (-7.55, 28.5), (-11.1, 28.5)], 11.6, 12.9, W),
          lean([(-4, 6.8), (-7.55, 6.8), (-7.55, 28.5), (-4, 28.5)], 11.6, 12.9, EA),
          part(b(14, 20.4, 6.8, 13), 0, 12), lean([(13.7, 6.8), (17.2, 6.8), (17.2, 9.8), (13.7, 13.3)], 12, 13.3, W),
          lean([(20.8, 6.8), (17.2, 6.8), (17.2, 9.8), (20.8, 13.3)], 12, 13.3, EA), lean([(13.7, 13.3), (17.2, 9.8), (20.8, 13.3)], 12, 13.3, S)]
    # attic over the pool court
    p += [part(b(2.1, 6.3, .5, 8.6), E, 13.5), lean([(1.9, .5), (4.2, .5), (4.2, 8.9), (1.9, 8.9)], 13.5, 14.4, W),
          lean([(6.5, .5), (4.2, .5), (4.2, 8.9), (6.5, 8.9)], 13.5, 14.4, EA)]
    # double stair to the first floor
    p += [part(b(2.1, 6.3, 8.6, 10.5), 0, 2.5)]
    for i in range(4):
        z = round(2 - .5 * i, 2)
        p += [part(b(6.3 + .55 * i, 6.85 + .55 * i, 8.6, 10.5), 0, z), part(b(1.55 - .55 * i, 2.1 - .55 * i, 8.6, 10.5), 0, z)]
    # balcony on columns
    p += [part(b(2.4, 8, -12, -8.1), 3.9, 4.3)] + [part(s.circle(a, -11.5, .33, 12), 0, 3.9) for a in (2.9, 4.5, 6, 7.5)]
    # loggia: solid below, four arches a side above
    p += [part(b(16.6, 20.3, -20, -8.1), 0, 4.4), part(b(16.6, 20.3, -20, -8.1), 8.2, 9)]
    for a0, a1 in ((16.6, 17), (19.9, 20.3)):
        for o in (-20, -17.1, -14.2, -11.3, -8.5):
            p += [part(b(a0, a1, o, round(o + .4, 2)), 4.4, 7.4), part(b(a0, a1, max(-20, round(o - .5, 2)), min(-8.1, round(o + .9, 2))), 7.4, 8.2)]
    p += [lean([(16.2, -20.2), (18.45, -20.2), (18.45, -8.6), (16.2, -8.6)], 9, 9.8, W), lean([(20.7, -20.2), (18.45, -20.2), (18.45, -8.6), (20.7, -8.6)], 9, 9.8, EA)]
    # chapel range
    c = [(16.5, -20), (25.8, -19), (24.8, -37.3), (23.5, -38.8), (21.7, -39.3), (18.3, -39.2), (16.8, -37.6)]
    C, D = (21, -22), (20.8, -35)
    p += [part(r(c), 0, 6.3), lean([(16.5, -20), C, D, (16.8, -37.6)], 6.3, 7.9, W), lean([(25.8, -19), C, D, (24.8, -37.3)], 6.3, 7.9, EA),
          lean([(16.5, -20), C, (25.8, -19)], 6.3, 7.9, S), lean([(16.8, -37.6), D, (24.8, -37.3), (21.7, -39.3), (18.3, -39.2)], 6.3, 7.9, N)]
    o = [(-10.7, -8.1), (16.6, -8.1), (16.6, -20), (16.8, -37.6), (18.3, -39.2), (21.7, -39.3), (24.8, -37.3), (25.8, -19), (20.3, -19.6), (20.4, 13), (14, 13), (14, 8.6), (-4.4, 8.6), (-4.4, 28.2), (-10.7, 28.2)]
    return {'o': [r(o)], 'p': p, 'v': 130,
            'g': ['...........',
                  '....#######',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#######',
                  '#####.#.#.#',
                  '#.#.#######',
                  '#.#.#######',
                  '#####.#.#.#',
                  '#####.#.#.#',
                  '...........']}
