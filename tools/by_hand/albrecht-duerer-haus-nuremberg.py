"""Albrecht-Duerer-Haus, Nuremberg, at the Tiergaertnertor: a house of about 1420, two storeys of sandstone under two of
timber framing, with the open gallery across its north gable under a half-hipped roof; the gable over the street was
rebuilt in the 19th century, and the annex on the west is of about 1970.

Sources: German Wikipedia (dates, storeys, roof, annex); the state survey's LoD2 model on basemap.de (plan and heights);
OpenStreetMap; Wikimedia Commons photographs from the square, from the town wall and from the castle; Esri's aerial view.
Measured (LoD2): the plan, the ridge at 20 m, the eaves at 12.9 m on the street and 9.9 m on the west, the annex at 9.1 m
and its link at 7.3 m. Read off the photographs, scaled by those: the top of the sandstone (6.9 m), the gallery, the foot
of the hip (15.2 m), the street gable (17.6 m) and the chimney (22.4 m). The ground falls about a metre along the
street and is drawn level.
`along` runs up the street front to the square (bearing 351.5); `out` runs east, to the street.
"""


def draw(h):
    s = h.site(351.5, 49.4572, 11.0739)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))
    N, W, E = 2.0, -9.7, 4.1                                                                      # the north, west and street walls
    S = -8.0
    box(S, N, W, E, 0, 6.9)                                                                       # sandstone
    box(S, N + 0.25, W, E + 0.25, 6.9, 9.9)                                                       # the framed storeys, each a little out
    box(S, N + 0.4, -8.6, E + 0.4, 9.9, 12.9)
    west = part(s.box(S, N + 0.4, W - 0.3, -8.6), 9.7, 12.4, 2.6, 'skillion')                      # the roof's long west side
    west[5] = 261.5
    p.append(west)
    box(N + 0.4, N + 1.2, -8.8, E + 0.5, 12.2, 13.7)                                              # the gallery on the gable
    box(S, -2.0, -9.2, E + 0.6, 12.4, 20.0, 7.1, 'gabled')
    p[-1][5] = 81.5                                                                               # its ridge runs with the street
    mid, half = (E + 0.6 - 9.2) / 2, (E + 0.6 + 9.2) / 2

    def level(z0, z1, a):                                                                         # the north end of the roof, cut level
        w = half * (1 - ((z0 + z1) / 2 - 12.9) / 7.1)
        box(-2.0, a, mid - w, mid + w, z0, z1)
    level(12.9, 14.0, 1.0)                                                                        # set back behind the gallery
    level(14.0, 15.2, 1.0)
    for i in range(6):                                                                            # the half hip over it
        z = 15.2 + 0.8 * i
        level(round(z, 2), round(z + 0.8, 2), round(N + 1.1 - (i + 0.5) / 6 * 4.6, 2))
    box(-5.3, -2.0, 0.6, E + 0.5, 12.9, 15.5)                                                     # the gable over the street
    box(-5.7, -1.6, -1.4, E + 0.9, 15.5, 17.6, 2.1, 'gabled')
    box(-7.5, -6.5, 1.4, 3.6, 13.6, 15.0)                                                         # small dormers
    box(-1.2, -0.2, 1.4, 3.6, 13.6, 15.0)
    box(-2.6, -1.4, mid - 0.6, mid + 0.6, 18.4, 21.6)                                             # the chimney
    box(-2.4, -1.6, mid - 0.4, mid + 0.4, 21.6, 22.4)
    n = h.site(0, 49.4572, 11.0739)                                                               # (north, east) of the pin
    p.append(part(n.ring([(-7.5, -24.5), (-2.4, -14.6), (-9.4, -11.0), (-14.5, -20.9)]), 0, 9.1))
    p.append(part(n.ring([(-3.4, -14.0), (-2.1, -9.3), (-8.4, -8.9), (-9.0, -11.2)]), 0, 7.3))
    o = [n.at(*q) for q in ((-7.5, -24.5), (-2.4, -14.6), (-3.4, -14.0), (-2.1, -9.3))]
    o += [s.at(N, W), s.at(N, E), s.at(S, E), s.at(S, W)] + [n.at(*q) for q in ((-9.4, -11.0), (-14.5, -20.9))]
    mark = ['......##...',
            '......##...',
            '..#..####..',
            '.########..',
            '#####..###.',
            '##########.',
            '#.#.#.#.##.',
            '##########.',
            '#.#.#.#.##.',
            '##########.',
            '####.#####.']
    return {'o': [o + [o[0]]], 'p': p, 'v': 215, 'g': mark}
