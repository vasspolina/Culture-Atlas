"""Museo Historico Nacional, Buenos Aires: the red Lezama house on Defensa, with its long gallery of arches on the garden
and the belvedere tower behind.

Position: OpenStreetMap's outline. The wings, courts, hipped roofs and skylights are read off the Esri satellite view, to about
a metre; the tower's place comes from its long shadow there. Shapes are from photographs on Wikimedia Commons of the Defensa
front, the garden gallery and the park side. No height is published: 9 m for the street front, 12 m for the tall block on the
park and 20 m for the tower are estimates scaled from doors, people and perspective, all counted from the level of Defensa (the
garden and the park lie higher, which is not drawn). `along` runs east, `out` south, square to the street front.
"""


def draw(h):
    s = h.site(83.8, -34.62694, -58.37055)

    def q(e0, n0, e1, n1):                        # north-west and south-east corners, in metres east and north
        a0, o0 = s.of([-58.37055 + e0 / s.k, -34.62694 + n0 / 111320])
        a1, o1 = s.of([-58.37055 + e1 / s.k, -34.62694 + n1 / 111320])
        return a0, a1, o0, o1

    def b(*c):
        return s.box(*q(*c))

    p = []
    top = 9.0
    # The north range: the gallery of six arches, open under its roof, between two closed ends.
    a0, a1, o0, o1 = q(-26.6, 32.6, -3.4, 29.5)
    p.append(h.part(s.box(a0, a1, o0, o1), 6.6, top))
    for i in range(7):
        a = a0 + 0.3 + i * (a1 - a0 - 0.6) / 6
        p.append(h.part(s.box(a - 0.25, a + 0.25, o0, o0 + 0.5), 0, 6.6))
    p.append(h.part(b(-30.8, 32.2, -23.1, 6.2), 0, top))              # the street front, north part
    p.append(h.part(b(-3.4, 35.1, 9.2, 26.2), 0, 7.5))
    p.append(h.part(b(-25.9, 29.5, -8.8, 18.5), 0, top - 0.4))
    p.append(h.part(b(-24.8, 18.5, -9.0, 6.6), 0, 11.8, 2.8, 'hipped'))
    p.append(h.part(b(-8.8, 29.5, 1.6, 25.0), 0, 7.0))
    p.append(h.part(b(-0.6, 25.0, 11.0, 20.6), 0, 7.0))
    p.append(h.part(b(0.6, 20.6, 7.6, 7.2), 0, 7.0))
    # The middle range, behind the street front: roofs, skylights.
    p.append(h.part(b(-27.9, 6.2, 0.8, 1.6), 0, top - 0.6))
    p.append(h.part(b(-27.4, 1.6, -20.2, -17.5), 0, top))
    p.append(h.part(b(-22.0, 1.6, -8.6, -17.0), 0, top - 0.4))
    p.append(h.part(b(-10.4, 1.4, 1.6, -15.0), 0, top - 0.4))
    p.append(h.part(b(-10.0, -1.6, 0.8, -15.0), top - 0.4, 11.4, 2.8, 'hipped'))
    p.append(h.part(b(1.6, 2.0, 9.6, -14.2), 0, 10.4, 2.4, 'gabled'))
    p.append(h.part(b(7.8, 2.0, 16.0, -14.2), 0, 8.0))
    p.append(h.part(b(4.6, 7.6, 14.0, 2.6), 0, 8.0))
    # The tall block on the park, and the low wing south of it.
    p.append(h.part(b(13.8, 7.0, 21.9, -12.8), 0, 12.0))
    p.append(h.part(b(4.4, -14.2, 21.6, -23.6), 0, 6.0))
    p.append(h.part(b(-9.6, -15.2, 9.6, -28.4), 0, 7.0))
    p.append(h.part(b(-9.0, -19.6, 3.8, -27.2), 7.0, 7.6))
    # The south end of the street front.
    p.append(h.part(b(-25.4, -17.5, -11.4, -40.4), 0, top))
    # The tower: shaft, belvedere, cornice and the parapet round its terrace.
    a, o = s.of([-58.37055 + 2.6 / s.k, -34.62694 + 4.8 / 111320])
    for r, z0, z1 in ((2.0, 0, 17.6), (2.5, 17.6, 18.6), (2.1, 18.6, 20.0)):
        p.append(h.part(s.box(a - r, a + r, o - r, o + r), z0, z1))
    c = [(-30.8, 32.2), (9.6, 36.6), (11.4, 20.4), (7.0, 19.9), (8.3, 8.0), (18.2, 8.9), (23.4, -23.9), (10.4, -25.3), (10.8, -28.9),
         (-11.0, -31.3), (-10.0, -40.5), (-22.7, -41.9)]
    outline = [[round(-58.37055 + e / s.k, 6), round(-34.62694 + n / 111320, 6)] for e, n in c]
    mark = ['......###..',
            '......#.#..',
            '......###..',
            '.####.#.#..',
            '.####.###..',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the garden to the north: the gallery, the tall block at the left, the tower behind.
    return {'o': [outline + [outline[0]]], 'p': p, 'v': 185, 'g': mark}
