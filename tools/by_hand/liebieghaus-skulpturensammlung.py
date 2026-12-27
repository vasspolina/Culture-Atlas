"""Liebieghaus Skulpturensammlung, Frankfurt am Main: the villa of 1896 (Leonhard Romeis) with its octagonal clock tower,
and the gallery wing behind it along the Steinlestrasse, begun in 1909 (Paul Kanold).

Sources: German Wikipedia (architects, dates); OpenStreetMap's outlines of the villa and the galleries; the state survey's
LoD2 model on basemap.de (roof heights); Wikimedia Commons photographs of the garden side about 1900, the tower, the
river side, the courtyard, the gallery entrance and the corner of the Steinlestrasse; Esri's aerial view.
Measured (LoD2): the villa's eaves 13.3 m and ridges 21.4 and 18.4 m, the tower's roof from 28.1 to 34.2 m, the entrance
pavilion 14.8 to 18.6 m, the gallery eaves 7.4 and 6.9 m, the corner pavilion 11.7 m and the far pavilion 9.1 m.
Read off the photographs: the tower's stages, the corner turret (its spire to 22 m), the stepped gable and the dormer.
Estimated: the square tower on the street side above 17.9 m, the glass roofs' profiles.
`along` runs north-east along the galleries (bearing 53.5); `out` runs south-east, away from the river.
"""


def draw(h):
    s = h.site(53.5, 50.101639, 8.6717628)
    part = h.part
    p = []

    def stage(a, o, r, lo, hi, roof=0, shape=''):
        p.append(part(s.circle(a, o, r, 8), lo, hi, roof, shape))
    # the villa
    p.append(part(s.box(11.7, 35.3, -41.0, -23.6), 0, 21.4, 8.1, 'hipped'))                       # the main range
    p.append(part(s.box(24.4, 33.6, -46.4, -33.0), 0, 21.4, 8.1, 'gabled'))                       # the gabled wing to the river
    p.append(part(s.box(11.6, 21.5, -33.0, -20.8), 0, 18.4, 5.1, 'gabled'))                       # the wing to the court
    for half, top in ((4.95, 14.4), (3.8, 15.8), (2.6, 17.2), (1.4, 18.6), (0.6, 19.8)):          # its stepped gable
        p.append(part(s.box(16.55 - half, 16.55 + half, -21.4, -20.7), 12.4, top))
    for half, top in ((4.6, 14.6), (3.5, 16.6), (2.3, 18.8), (1.2, 20.9), (0.5, 22.6)):           # the river gable
        p.append(part(s.box(29.0 - half, 29.0 + half, -46.9, -46.2), 12.6, top))
    p.append(part(s.box(16.2, 20.2, -41.3, -36.5), 13.0, 18.0, 2.4, 'gabled'))                    # the dormer gable
    p.append(part(s.box(21.0, 30.5, -50.0, -46.4), 0, 4.3))                                       # the terrace to the river
    p.append(part(s.box(21.0, 24.4, -46.4, -41.0), 0, 4.3))
    p.append(part(s.box(33.6, 37.7, -33.0, -26.0), 0, 21.0, 5.6, 'hipped'))                       # the square stair tower
    p.append(part(s.box(27.6, 36.3, -26.0, -20.2), 0, 12.0, 1.7, 'hipped'))
    # the clock tower
    stage(11.0, -31.5, 2.7, 0, 17.0)
    stage(11.0, -31.5, 3.0, 17.0, 17.8)
    stage(11.0, -31.5, 3.35, 17.8, 22.6)
    stage(11.0, -31.5, 3.5, 22.6, 25.8, 3.2, 'mansard')
    for a, o in ((-2.0, -2.0), (-2.0, 2.0), (2.0, -2.0), (2.0, 2.0)):                             # its four dormers
        p.append(part(s.circle(11.0 + a, -31.5 + o, 0.9, 6), 22.6, 26.0, 1.0, 'cone'))
    stage(11.0, -31.5, 2.2, 25.8, 28.2)
    stage(11.0, -31.5, 2.55, 28.2, 34.2, 6.0, 'cone')
    # the corner turret under its copper spire
    p.append(part(s.box(10.6, 13.6, -42.2, -39.2), 6.6, 16.4))
    p.append(part(s.box(10.3, 13.9, -42.5, -38.9), 16.4, 22.0, 5.6, 'pyramidal'))
    # the galleries
    p.append(part(s.box(28.0, 35.4, -20.2, -4.0), 0, 10.8, 3.4, 'gabled'))                        # the link
    p.append(part(s.box(-4.9, 4.9, -8.7, 8.9), 0, 18.6, 3.8, 'hipped'))                           # the entrance pavilion
    p.append(part(s.box(4.9, 28.0, -8.0, 7.9), 0, 7.4))
    p.append(part(s.box(5.4, 27.6, -4.6, 4.6), 7.4, 11.4, 3.2, 'round'))                          # its glass vault
    p.append(part(s.box(28.0, 39.4, -4.0, 8.3), 0, 11.7))                                         # the corner pavilion
    p.append(part(s.box(30.2, 37.4, -1.4, 5.8), 11.7, 13.4, 1.4, 'hipped'))
    p.append(part(s.box(-24.6, -4.9, -7.7, 8.3), 0, 6.9))
    p.append(part(s.box(-24.4, -5.4, -4.2, 4.2), 6.9, 9.5, 2.0, 'round'))
    p.append(part(s.ring([(-24.6, -7.5), (-37.2, -7.4), (-37.1, -3.2), (-39.7, -3.2), (-39.6, 8.8), (-24.6, 8.6)]), 0, 9.1))
    p.append(part(s.box(-36.0, -27.8, -3.0, 5.0), 9.1, 10.9, 1.5, 'hipped'))
    villa = [(11.6, -20.6), (11.0, -28.6), (8.4, -30.4), (8.4, -32.6), (10.6, -34.4), (11.0, -42.0), (21.0, -41.0),
             (21.0, -50.0), (30.5, -50.0), (30.5, -46.4), (33.6, -46.4), (34.6, -33.0), (37.6, -33.0), (37.6, -26.0),
             (36.3, -20.2), (35.4, -4.0), (39.4, -4.0), (39.4, 8.3), (4.9, 8.3), (4.9, 8.9), (-4.9, 8.9), (-4.9, 8.4),
             (-39.6, 8.8), (-39.7, -3.2), (-37.1, -3.2), (-37.2, -7.4), (-4.9, -7.9), (-4.9, -8.7), (4.9, -8.7), (4.9, -8.0),
             (28.0, -8.2), (27.6, -23.6), (21.5, -23.6), (21.5, -20.8)]
    mark = ['......#....',
            '.....###...',
            '.....###...',
            '....#####..',
            '.#..##.##..',
            '###.#####..',
            '#########..',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#']
    return {'o': [s.ring(villa)], 'p': p, 'v': 80, 'g': mark}
