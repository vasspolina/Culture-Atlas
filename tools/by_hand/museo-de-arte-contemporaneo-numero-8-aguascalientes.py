"""Museo de Arte Contemporaneo Numero 8, Aguascalientes: the old shop El Numero 8, a two-storey stone corner building.

Wikipedia gives the shop's opening here as 1918; Wikimedia Commons gives the building to Refugio Reyes Rivas. The outline
is OpenStreetMap's. The roof is read off Esri's aerial picture, laid on that outline (the two differ by about 4 m). The
fronts come from visitors' photographs from the north-west and the west: a cut corner with the door and a balcony, four
bays on Calle Morelos, a string course between the storeys, a cornice with a low parapet. No height is published: the
string course (5.3 m) and parapet (10.3 m) follow from the doors and a parked car, good to about 1 m. The low rooms at
the back and the raised roof in the middle are estimates. The red-roofed house to the east is left out.

Points are metres east and north of 21.88283, -102.29489.
"""


def draw(h):
    s = h.site(90, 21.88283, -102.29489)
    R = lambda pts: s.ring([(e, -n) for e, n in pts])
    p = []

    def flat(pts, top, base=0):
        p.append(h.part(R(pts), base, top))

    full = [(2.9, 21.9), (-9.3, 17.9), (-11, 13.8), (-5.2, -8.1), (9.4, -4.9), (8.2, 0.4), (13.7, 2.0), (10.7, 13.9), (5.3, 12.4)]
    # The body, and the lower rooms behind it.
    flat([(2.9, 21.9), (-9.3, 17.9), (-11, 13.8), (-5.2, -8.1), (6.3, -5.6), (1.9, 11.4), (5.3, 12.4)], 9.5)
    flat([(1.9, 11.4), (6.3, -5.6), (9.4, -4.9), (8.2, 0.4), (13.7, 2.0), (10.7, 13.9)], 5.8)
    # String course, cornice and parapet on the two streets and the cut corner.
    def band(d, t, base, top):
        flat([(2.9 - 0.32 * d, 21.9 + 0.95 * d), (-9.3 - 0.7 * d, 17.9 + 0.8 * d), (-11 - 1.0 * d, 13.8 + 0.12 * d), (-5.2 - 0.97 * d, -8.1 - 0.26 * d),
              (-5.2 + t, -8.1 + 0.26 * t), (-11 + t, 13.8 - 0.1 * t), (-9.3 + 0.7 * t, 17.9 - 0.8 * t), (2.9 + 0.32 * t, 21.9 - 0.95 * t)], top, base)
    band(0.35, 0.1, 5.1, 5.5)
    band(0.45, 0.1, 9.3, 9.7)
    band(0.1, 0.6, 9.5, 10.3)
    flat([(-8.6, 18.3), (-9.5, 18.1), (-11.2, 13.9), (-10.8, 13.0), (-10.2, 13.2), (-10.4, 13.9), (-9.0, 17.4), (-8.4, 17.6)], 10.8, 10.3)
    # The balcony over the corner door.
    flat([(-9.6, 17.0), (-10.5, 17.4), (-11.5, 15.0), (-10.6, 14.6)], 6.4, 5.3)
    # The raised roof over the middle.
    flat([(-0.2, 7.8), (3.6, 9.2), (6.0, -0.6), (2.2, -2.2)], 10.1, 9.5)
    mark = ['###########',
            '.#########.',
            '.###...###.',
            '.###.#.###.',
            '.###.#.###.',
            '###########',
            '.####.####.',
            '.###...###.',
            '.###...###.',
            '.###...###.',
            '.###...###.']
    # Seen from the north-west, across the crossing.
    return {'o': [R(full)], 'p': p, 'v': 125, 'g': mark}
