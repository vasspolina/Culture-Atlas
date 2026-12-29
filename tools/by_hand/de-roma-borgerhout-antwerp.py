"""De Roma, Borgerhout, Antwerp: a narrow cinema front with flats above on the Turnhoutsebaan, and far behind it, inside the block, the
big hall under its long gabled roof with a raised lantern and a stage house.

Built as a 2,000-seat cinema with flats above by Alphonse Pauwels, opened in 1928 (Wikipedia, Cinema Treasures). Plan: OpenStreetMap's
outline, which is one building from the street front to the stage and out to a house on the side street at either end; whether those two
houses are in use by De Roma was not confirmed. Heights are measured: Flanders' open lidar of 2013-2015 (front 20 m to the ridge, foyers
9.7 to 15.3 m, hall 14.1 m at the walls and 19.6 m at the ridge, lantern 20.7 m, stage house 18.7 m). The porch behind the entrance arch
is sized from the photograph of the front. Left out: the round gables on the front, bay windows and lettering, and the glazed structure
that newer aerials show on the foyer roof, whose height is not measured.
`along` runs with the hall's width (bearing 108.5, roughly the street), `out` runs south from the street to the stage.
"""


def draw(h):
    s = h.site(108.5, 51.21376, 4.44022)

    def b(a0, a1, o0, o1, base, top, rise=0, shape=''):
        return h.part(s.box(a0, a1, o0, o1), base, top, rise, shape)

    def west(o):                                             # the front plot leans: its two sides
        return -7.8 + (o - 2.7) * .0984

    def east(o):
        return 1.7 + (o - 1.7) * .1086

    def plot(o0, o1, base, top, rise=0, shape='', w=0, e=0):  # w, e: metres left off at either side
        a, c = (o0 + .5, o0 - .5) if o0 < 4 else (o0, o0)     # the front runs a little askew
        return h.part(s.ring([(west(a) + w, a), (east(c) - e, c), (east(o1) - e, o1), (west(o1) + w, o1)]), base, top, rise, shape)
    p = [plot(2.2, 5.5, 0, 5, e=7.6), plot(2.2, 5.5, 0, 5, w=7.7), plot(5.5, 15.5, 0, 5), plot(2.2, 15.5, 5, 20, 3.1, 'hipped'),
         plot(15.5, 22.4, 0, 15.3), plot(22.4, 28, 0, 6.3), plot(28, 33.2, 0, 9.7),
         b(-12.5, 12.6, 33.2, 41.5, 0, 10.8), b(-12.8, 12.5, 41.5, 45.5, 0, 12.1), b(-12.8, 2.4, 45.5, 49.3, 0, 15.3),
         b(2.4, 12.5, 45.5, 49.3, 0, 12.2), b(-12.9, -10.6, 41.5, 45.5, 0, 14.4),
         b(-13.3, 12.7, 49.3, 79.8, 0, 19.6, 5.5, 'gabled'), b(-3.5, 2.4, 50.5, 75.2, 17, 20.7),            # hall and lantern
         b(-7, 5.9, 79.8, 86.7, 0, 18.7), b(-13.4, -7, 79.8, 86.7, 0, 8.2), b(5.9, 13.1, 79.8, 86.7, 0, 8.3),
         b(12.5, 20, 42.1, 54, 0, 9.7), b(20, 35, 42, 53.7, 0, 3.7), b(35, 41.3, 43.5, 53.6, 0, 13.4),
         b(41.3, 51.2, 42, 53.6, 0, 18.2, 5, 'gabled'),
         b(-21.3, -12.5, 33.4, 39.9, 0, 10), b(-29.5, -21.3, 33.6, 40, 0, 3.7), b(-37, -29.5, 33.7, 40, 0, 12.7),
         b(-45.7, -37, 33.9, 40.1, 0, 17.1, 3, 'gabled')]
    for q in p:
        if q[4] == 'gabled':
            q[5] = 108.5                                      # ridges running away from the street
    o = s.ring([(-7.8, 2.7), (1.7, 1.7), (5.1, 33.2), (12.6, 33.2), (12.6, 42), (51.2, 42), (51.2, 53.6), (20, 54), (12.7, 54), (13.1, 86.7),
                (-13.4, 86.7), (-13.1, 41.5), (-12.5, 39.9), (-45.7, 40.1), (-45.7, 33.9), (-4.8, 33.2)])
    return {'o': [o], 'p': p, 'v': 205, 'g': [
        '.##....##..',
        '####..####.',
        '##########.',
        '#.#..#.#..#',
        '###########',
        '#.#..#.#..#',
        '###########',
        '##.......##',
        '#..#####..#',
        '#.#######.#',
        '#.#######.#']}
