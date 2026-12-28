"""Museo de Bellas Artes de Asturias, Oviedo, in three neighbouring buildings beside the cathedral square: the extension by Francisco (Patxi)
Mangado, opened in March 2015; Casa de Oviedo-Portal, Calle Rua 8, of 1660 to designs by Melchor de Velasco; and Palacio de Velarde,
1765-70, by Manuel Reguera.

The extension keeps the old street fronts as a screen: the three-storey stone front on the square and a row of lower ones down Calle
Rua. Behind and above them rises a glass wall and a metal roof of low pyramids, each topped by a wedge-shaped roof light that slopes up
from the west and drops sheer to the east. The house of 1660 has two tiled wings with a low court between; the palace is a square block under
one hipped roof with a flat middle.

Sources: photographs of the extension (metalocus.es) and of the two palaces (museum's site), the architect's sections and elevations
on archdaily.com, the national aerial, the cadastre, OpenStreetMap, the national lidar of about 2010 (the older houses only). Scaled from the
sections and elevations, above Calle Rua: stone front on the square 13.2 m, glass wall 14.8, inner walls 17.2, roof lights 20.2 to 22.1; street
fronts 8.9, 10.3 and 12.1. Measured by lidar: Casa de Oviedo-Portal 12 at the eaves and 14.6 at the ridge, Palacio de Velarde 13.8. Estimated: exact
places of the pyramids' tops, the low glazed strip. Left out: the unbuilt second phase shown on the sections, the museum's fourth building
(offices of the mid 20th century), which no source points out, and the glass cover of the palace court.

Frame: h.site(90) at 43.3619, -5.8442: `along` runs east, `out` south, in metres.
"""


def draw(h):
    s = h.site(90, 43.3619, -5.8442)
    P, r, x = h.part, s.ring, s.box
    p = []

    def light(a0, a1, o0, o1, base, top):       # a roof light: slopes up from the west, sheer on the east
        q = P(x(a0, a1, o0, o1), base, top, top - base - 1, 'skillion')
        q[5] = 270
        p.append(q)

    def tent(pts, eave, top):
        p.append(P(r(pts), 0, top, top - eave, 'pyramidal'))

    def b(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]

    # Extension: three bays along Calle Rua, then the light well and the east block.
    tent([(-20.6, -16.4), (-8, -20.5), (-7.4, -7), (-4.9, -5), (-19.5, -5)], 14.8, 19.8)
    light(-15, -12.4, -14.2, -8.6, 17.4, 22.1)
    tent(b(-19.5, -4.9, -5, 8.4), 14.8, 19.2)
    light(-13.6, -11.2, -1, 4.4, 17, 20.9)
    tent(b(-19.5, -9.8, 8.4, 22.2), 14.8, 19.6)
    light(-15.4, -12.8, 12.6, 18.2, 17.2, 21.9)
    tent(b(-9.8, -4.9, 8.4, 22.2), 15.4, 18.6)
    light(-8.4, -6.4, 13, 17.8, 17.2, 21)
    tent(b(-4.9, 5.6, 5.7, 14), 17.2, 18.6)
    light(-1, 3.2, 8, 12.6, 17.6, 21.6)
    tent(b(-4.9, 5.6, 14, 22.2), 17.2, 18.4)
    light(-0.3, 1.8, 16, 20.2, 17.5, 20.8)
    tent(b(5.6, 20.3, 8.2, 22.2), 17.2, 18.2)
    light(12.2, 14.8, 12.4, 18.4, 17.5, 20.2)
    p.append(P(x(5.6, 20.3, 5.8, 8.2), 0, 8))
    # The street fronts.
    p.append(P(r([(-21.4, -17), (-8, -21.3), (-7.8, -19.4), (-20.2, -15.4), (-20.6, -1.4), (-22, -1.4), (-23, -14.6)]), 0, 13.2))
    for o0, o1, top in ((-1.4, 12.3, 8.9), (12.3, 16.4, 10.3), (16.4, 22.2, 12.1)):
        p.append(P(x(-20.8, -19.5, o0, o1), 0, top))
    # Casa de Oviedo-Portal.
    w = P(x(-20.8, -10.2, 22.2, 32.6), 0, 14.6, 2.6, 'gabled')
    e = P(x(0, 20.7, 22.2, 33.3), 0, 14.8, 2.8, 'gabled')
    w[6] = e[6] = 1             # both ridges run parallel to the street
    p += [w, P(x(-10.2, 0, 22.2, 31.6), 0, 10.2), e]
    # Palacio de Velarde.
    palace = [(23.1, 10), (50.6, 10.2), (50.6, 38.9), (24.2, 38.8)]
    p.append(P(r(palace), 0, 13.8, 2, 'mansard'))
    o = [(-21.4, -17), (-8, -21.3), (-7.4, -7), (-4.9, -5), (-4.9, 5.7), (20.3, 5.8), (20.3, 22.2), (20.7, 22.2), (20.7, 33.3), (0, 33.3), (0, 31.6),
         (-10.2, 31.6), (-10.2, 32.6), (-20.8, 32.6), (-20.8, -1.4), (-22, -1.4), (-23, -14.6)]
    return {'o': [r(o), r(palace)], 'p': p, 'v': 138, 'g': [
        '....#......',
        '....##.....',
        '...####..#.',
        '..#######.#',
        '.##########',
        '###########',
        '#.#.#.#.##.',
        '###########',
        '#.#.#.#.###',
        '###########',
        '#.#.#.#.##.']}
