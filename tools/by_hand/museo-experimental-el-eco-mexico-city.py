"""Museo Experimental El Eco, Sullivan 43, Colonia San Rafael, Mexico City.

Mathias Goeritz, 1952-53 (technical assistance Ruth Rivera), opened 7 September 1953; UNAM bought it in 2004 and
restored it to its original state for its reopening in 2005, so the 1960s-70s theatre additions are left out.

Sources: es.wikipedia (address, 530 m2); M. Fernández-Bacas et al. on El Eco in Proyecto, Progreso, Arquitectura
(polired.upm.es): an L-shaped building "de 7 metros de altura y dos plantas" around a patio hidden from the street by a
wall, entered on the right through a telescoping corridor, with a double-height hall at the back opening onto the
patio, and the free-standing Torre Amarilla in the patio behind the street wall, 11 m high; Commons photographs
(Entradaeleco1.jpg: the black street front with the entrance door on the right and the yellow tower showing over it;
Patioeleco.jpg: the patio looking towards the street, the dark side wing on the left, the yellow slab and a low white
wall); Esri aerial imagery: tiled roofs in an L along the east side and across the back, the patio at the front left
under trees. The lot is OpenStreetMap way 1427411435 (SIGCDMX import), about 21 m on Sullivan by 24-27 m deep,
which agrees with the 530 m2.

Published: 7 m height of the building, 11 m of the tower, the L plan and where the patio and tower are.
Estimated from the photographs and the aerial view: the wing's width (6 m), the depth of the back hall (8 m), the
tower slab's plan (3.6 by 0.8 m; it shows its broad face to the patio and the street), the street wall (4.5 m) and the
low west wall (3 m).

Frame: origin at the lot's front-left (west) corner on Sullivan; `along` runs east-south-east along the street front,
`out` points to the street, so the lot lies at negative `out` (depth d = -out).
"""


def draw(h):
    s = h.site(115, 19.4333708, -99.1613715)

    def L(d):      # west lot line at depth d
        return -0.165 * d

    def R(d):      # east lot line at depth d
        return 21.0 - 0.171 * d

    P = lambda pts: s.ring([(a, -d) for a, d in pts])
    parts = []

    # east wing: street front with the entrance corridor, two storeys, 7 m
    parts.append(h.part(P([(15.0, 0), (R(0), 0), (R(16), 16), (15.0 - 0.171 * 16, 16)]), 0, 7.0))
    # back block: the double-height hall and the rooms above, across the whole lot, 7 m
    parts.append(h.part(P([(L(16), 16), (R(16), 16), (16.3, 27.4), (-3.9, 23.6)]), 0, 7.0))
    # street wall closing the patio
    parts.append(h.part(P([(0, 0), (15.0, 0), (15.0, 0.4), (L(0.4), 0.4)]), 0, 4.5))
    # low white wall on the west lot line
    parts.append(h.part(P([(0, 0.4), (L(16), 16), (L(16) + 0.4, 16), (0.4, 0.4)]), 0, 3.0))
    # Torre Amarilla: a free-standing slab in the patio behind the street wall, beside the east wing
    parts.append(h.part(P([(11.0, 1.6), (14.6, 1.6), (14.6, 2.4), (11.0, 2.4)]), 0, 11.0))

    o = [P([(0, 0), (R(0), 0), (16.3, 27.4), (-3.9, 23.6)])]
    g = ['......##...',
         '......##...',
         '......##...',
         '......##...',
         '......##...',
         '......##...',
         '......#####',
         '......#####',
         '###########',
         '###########',
         '###########']
    return {'o': o, 'p': parts, 'v': 25, 'g': g}
