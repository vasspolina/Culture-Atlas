"""Museu Nacional de Etnologia, Restelo, Lisbon: a tall windowless exhibition block to the north, a long two-storey wing on pillars
to the south, and low links round a planted court between them.

Architect (OpenStreetMap): Antonio Saragga Seabra. Plan: OpenStreetMap's outline with its two courts; the blocks inside it are read from
the aerial (Esri), moved about 4 m south to sit on that outline. Heights are estimated from photographs of the entrance (east) and the
south front and from the lengths of the shadows: north block 11.5 m, south wing 9 m, east block 6.5 m, links about 5 m.
A guess: the low blocks at the west end, seen only from above; the slope of the ground is not drawn. The deep grid of rooflights on
the north block is left out.
`along` runs east-north-east (bearing 68.3) with the south wing, `out` runs south to the garden.
"""


def draw(h):
    s = h.site(68.3, 38.7048, -9.2085)
    p = [h.part(s.ring([(-8, -30.6), (39.7, -30.1), (41, -21.9), (39.6, -12.5), (-8, -12.5)]), 0, 11.5),    # exhibition block
         h.part(s.box(-24, -8, -30.6, -15), 0, 10.5),
         h.part(s.box(-41.7, -24, -29.2, -21.6), 0, 7),
         h.part(s.box(-31.7, -14, -21.6, -5.5), 0, 4.8),
         h.part(s.box(-16.3, -4.7, -15, 6.8), 0, 4.8),
         h.part(s.box(-4.7, 18.8, -12.5, -10.4), 0, 4.8),
         h.part(s.box(18.8, 37.5, -12.5, 6.8), 0, 4.8),
         h.part(s.box(-41, -24, 2.2, 6.8), 0, 3.5),
         h.part(s.box(37.5, 41, -6.5, -2), 3, 3.8),                      # canopy at the entrance
         h.part(s.box(31, 46.7, 1, 20.3), 0, 6.5),                       # east block
         h.part(s.box(-44.4, -24, 6.8, 21.1), 0, 9),                     # west end of the south wing
         h.part(s.box(-24, 31, 6.8, 19.6), 0, 4.2),                      # its ground floor, set back behind the pillars
         h.part(s.box(-24, 31, 6.8, 22.7), 4.2, 9),
         h.part(s.box(17.5, 22.7, 10.5, 19), 9, 11.4)]
    for i in range(11):
        a = -21.6 + 4.9 * i
        p.append(h.part(s.box(a - .3, a + .3, 21.8, 22.6), 0, 4.2))
    o = [s.ring([(-41.7, -29.2), (-24, -29.2), (-24, -30.6), (39.7, -30.1), (41, -21.9), (39.6, -11.1), (37.5, -7.7), (37.5, 1),
                 (46.7, 1), (46.7, 20.3), (31, 20.3), (31, 22.7), (-24, 22.7), (-24, 21.1), (-44.4, 21.1), (-44.4, -5.3),
                 (-31.7, -5.3), (-31.7, -21.6), (-41.7, -21.6)]),
         s.box(-4.7, 18.8, -10.4, 6.8)]
    return {'o': o, 'p': p, 'v': 310, 'g': [
        '....#######',
        '....#######',
        '....#######',
        '###########',
        '###########',
        '#.#.#.#.###',
        '###########',
        '.#.#.#.####',
        '.#.#.#.####']}
