"""Basil & Elise Goulandris Foundation, Athens: the museum on Eratosthenous Street in Pangrati, a listed town house
with a stone-clad block of galleries built up behind and over it (Vikelas Architects; opened in October 2019).

Sources: the architects' own street elevation, square elevation and two sections, published on ArchDaily, whose level
marks give the heights: third floor 14.45 m, roof slab 26.69, parapet 27.95, roof screen 29.59, stair head 29.31, lift
house 31.27, all above the ground floor on Eratosthenous Street. The daytime and evening photographs there, Esri's
aerial view and OpenStreetMap's outline (way 400456875) give the plan. The old house's cornice (about 14 m) and
parapet (about 15.3 m), and where the tower stands over the house, are scaled off the elevations. The square beside it
climbs about 8 m towards the back; the ground is drawn flat, at street level.

`along` runs north-east up the stepped square from the street front, `out` south-east along Eratosthenous Street;
0, 0 is the corner of the street and the square.
"""


def draw(h):
    s = h.site(55.8)
    A, O = -10.42, -13.49

    def ring(pts):
        return s.ring([(a + A, o + O) for a, o in pts])

    def box(a0, a1, o0, o1):
        return ring([(a0, o0), (a1, o0), (a1, o1), (a0, o1)])

    def ell(d):
        return ring([(6.6 + d, 4.1 + d), (35.7 - d, 4.1 + d), (35.7 - d, 14.6 - d), (20.4 - d, 14.6 - d),
                     (20.4 - d, 24.6 - d), (6.6 + d, 24.6 - d)])

    P = h.part
    p = [
        # the listed house: walls, projecting cornice, parapet, first-floor balcony
        P(box(0, 19.6, 0, 25.0), 0, 13.7),
        P(box(-0.6, 20.0, -0.6, 25.0), 13.7, 14.3),
        P(box(0.1, 19.4, 0.1, 24.9), 14.3, 15.3),
        P(box(-1.0, 0, -0.9, 25.0), 6.2, 6.6),
        P(box(0, 4.5, -0.9, 0), 6.2, 6.6),
    ]
    # the gallery block: bands of stone parted by the long horizontal slots
    slots = [11.3, 14.9, 19.4, 22.2]
    base = 0
    for z in slots:
        p.append(P(ell(0), base, z))
        p.append(P(ell(0.35), z, z + 0.5))
        base = z + 0.5
    p += [
        P(ell(0), base, 24.9),
        P(ell(0.35), 24.9, 26.0),       # the top floor's window band
        P(ell(0), 26.0, 27.95),
        # on the roof: the stair head and lift house at the back, the light metal screen round the plant
        P(box(29.4, 35.4, 4.4, 14.2), 27.95, 29.31),
        P(box(29.8, 34.4, 6.5, 13.0), 29.31, 31.27),
        P(box(7.4, 29.4, 4.8, 5.0), 27.95, 29.59),
        P(box(7.4, 7.6, 4.8, 24.0), 27.95, 29.59),
        P(box(7.4, 20.0, 23.8, 24.0), 27.95, 29.59),
    ]
    o = [ring([(0, 0), (19.6, 0), (19.6, 4.1), (35.7, 4.1), (35.7, 14.6), (20.4, 14.6), (20.4, 25.0), (0, 25.0)])]
    # The square front: the tall block with its slots, the old house standing before it.
    mark = ['.########..',
            '.########..',
            '.#......#..',
            '.########..',
            '.#....####.',
            '.##########',
            '.####.#.#.#',
            '.##########',
            '.####.#.#.#',
            '.##########',
            '.####.#.#.#']
    return {'o': o, 'p': p, 'v': 122, 'g': mark}
