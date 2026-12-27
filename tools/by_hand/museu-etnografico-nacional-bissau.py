"""Museu Etnografico Nacional, Praca dos Herois Nacionais, Bissau.

A low hall under tiled roofs with a round tower and a pointed cone on the corner towards the square. From photographs
of the front from the square, of the entrance and of one long side wall (Wikimedia Commons, three by one visitor and
one older) and Esri's aerial view. The plan is OpenStreetMap's outline. The aerial shows the roofs: a ring of galleries,
each with a wide outer slope and a narrow inner one, round a middle hall with its own hipped roof. Heights are
estimates from the entrance (people about 1.7 m) and the tower's proportions: eaves 5.2 m, ridge 7.5 m, cone 13.6 m.
`along` runs north-east, from the west corner to the front on the square; `out` runs south-east, to the tower's corner.
"""


def draw(h):
    k = 111320 * 0.97864
    s = h.site(53.7, h.pin[0] - 0.9 / 111320, h.pin[1] - 33.7 / k)
    part = h.part

    def slope(pts, low, top, down, base=0):
        q = part(s.ring(pts), base, top, round(top - low, 2), 'skillion')
        q[5] = down % 360                                      # the bearing the roof falls to
        return q
    ne, se, sw, nw = 53.7, 143.7, 233.7, 323.7
    E, R, G = 5.2, 7.5, 6.6                                    # eaves, ridge, the gutter round the middle hall
    p = [slope([(0, 0), (6.4, 3.3), (6.4, 22.9), (0, 29.6)], E, R, sw),
         slope([(0, 0), (41, 0), (33.5, 3.3), (6.4, 3.3)], E, R, nw),
         slope([(41, 0), (41, 21), (33.5, 21), (33.5, 3.3)], E, R, ne),
         slope([(6.4, 22.9), (28.7, 22.9), (28.7, 29.6), (0, 29.6)], E, R, se),
         slope([(28.7, 22.9), (33.5, 22.9), (36.5, 27), (28.7, 27)], 6.2, R, se),
         part(s.box(28.7, 36.5, 21, 22.9), 0, 6.9),
         # the narrow inner slopes
         slope([(6.4, 3.3), (8.1, 5.5), (8.1, 19.8), (6.4, 22.9)], G, R, ne),
         slope([(6.4, 3.3), (33.5, 3.3), (31, 5.5), (8.1, 5.5)], G, R, se),
         slope([(6.4, 22.9), (8.1, 19.8), (31, 19.8), (33.5, 22.9)], G, R, nw),
         slope([(33.5, 3.3), (33.5, 22.9), (31, 19.8), (31, 5.5)], G, R, sw),
         # the middle hall
         part(s.box(8.1, 31, 5.5, 19.8), 0, 8.6, 2.2, 'hipped')]
    # The entrance: a canopy on the front to the square.
    p.append(part(s.box(41, 43.6, 9.5, 15.5), 2.9, 3.7))
    p.append(part(s.box(43.2, 43.6, 9.5, 9.9), 0, 2.9))
    p.append(part(s.box(43.2, 43.6, 15.1, 15.5), 0, 2.9))
    # The ribs down the front and the long north-west wall.
    for i in range(5):
        p.append(part(s.box(41, 41.5, 0.2 + 4.3 * i, 0.6 + 4.3 * i), 0, 5.2))
    for i in range(9):
        p.append(part(s.box(0.2 + 5.0 * i, 0.6 + 5.0 * i, -0.5, 0), 0, 5.2))
    # The corner: a round room with a tiled skirt, the tower through it, the slab like a hat's brim, and the cone.
    a, o = 36.4, 22.5
    p.append(part(s.circle(a, o, 4.7), 0, 7.0, 1.3, 'cone'))
    p.append(part(s.circle(a, o, 2.5, 24), 0, 8.8))
    p.append(part(s.circle(a, o, 3.3, 24), 8.8, 9.6))
    p.append(part(s.circle(a, o, 2.0, 12), 9.6, 13.6, 4.0, 'cone'))
    outline = [(-33.7, -0.9), (-0.6, 23.4), (11.7, 6.6), (12.6, 5.1), (12.9, 3.5), (12.3, 1.6), (10.9, 0.4), (11.9, -0.9),
               (5.4, -5.7), (7.0, -7.9), (-16.2, -24.8)]
    ring = [[round(h.pin[1] + e / k, 6), round(h.pin[0] + n / 111320, 6)] for e, n in outline]
    # Its mark: the cone on its brim at the left of the long roof, as seen from the square.
    mark = ['..#........',
            '..#........',
            '.###.......',
            '#####......',
            '.###.......',
            '.#########.',
            '###########',
            '#.#.##.##.#',
            '#.#.##.##.#']
    return {'o': [ring + [ring[0]]], 'p': p, 'v': 255, 'g': mark}
