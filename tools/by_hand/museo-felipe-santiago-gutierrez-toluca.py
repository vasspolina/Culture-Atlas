"""Museo del Retrato Felipe Santiago Gutiérrez, Nicolás Bravo Norte 303, Toluca: a two-storey town house with five
balconies under a heavy cornice, banded corners and a covered courtyard.

From a photograph of the street front (whichmuseum.com), press photographs of the arcaded courtyard (La Razón) and Esri World Imagery
from above. The outline, the courtyard's white roof and the box north of it are measured on the aerial view;
OpenStreetMap does not map the house. No height is published: the front (9.7 m) is scaled from its doors, the roofs are estimated.
Its neighbours are the Museo Velasco (south) and the Museo Taller Nishizawa (north), each in its own file, same frame.
Metres east and north of 19.293347, -99.657911, the frame the three museums on this street share.
"""


def draw(h):
    s = h.site(90, 19.293347, -99.657911)
    part = h.part

    def ring(pts):                      # given as (east, north)
        return s.ring([(e, -n) for e, n in pts])

    def box(e0, e1, n0, n1):
        return s.box(e0, e1, -n1, -n0)

    WALL, ROOF = 9.5, 8.9
    c = [(8.5, 17.3), (9.0, -4.0), (-15.8, -5.2), (-16.6, 18.2)]            # NE, SE, SW, NW
    p = [part(ring(c), 0, ROOF),
         part(ring([(8.5, 17.3), (9.0, -4.0), (8.4, -4.0), (7.9, 17.3)]), ROOF, WALL),
         part(ring([(8.5, 17.3), (8.5, 16.8), (-16.6, 17.7), (-16.6, 18.2)]), ROOF, 9.3),
         part(ring([(-16.6, 18.2), (-16.1, 18.2), (-15.3, -5.2), (-15.8, -5.2)]), ROOF, 9.3)]
    # The covered courtyard: a low pitched roof, its ridge east to west; the box to its north.
    p += [part(box(-9.4, 1.2, 2.8, 10.6), ROOF, 9.4), [[box(-9.4, 1.2, 2.8, 6.7)], 9.4, 10.1, 0.7, 'skillion', 180, 0],
          [[box(-9.4, 1.2, 6.7, 10.6)], 9.4, 10.1, 0.7, 'skillion', 0, 0], part(box(-1.6, 2.4, 12.1, 16.6), ROOF, 10.6)]

    def x(n):                           # the front's line at a given north
        return 8.5 + (17.3 - n) * 0.5 / 21.3

    def front(n0, n1, lo, hi, d):       # something standing out from the front by d
        return part(ring([(x(n0), n0), (x(n0) + d, n0), (x(n1) + d, n1), (x(n1), n1)]), lo, hi)

    # The cornice, the band between the storeys, the plinth, the banded corners.
    p += [front(-4, 17.3, 9.3, 9.7, 0.55), front(-4, 17.3, 8.8, 9.3, 0.3), front(-4, 17.3, 4.7, 5.0, 0.2), front(-4, 17.3, 0, 1.6, 0.1),
          front(-4, -2.9, 1.6, 8.8, 0.2), front(16.2, 17.3, 1.6, 8.8, 0.2)]
    # The balconies, each with its window and the small cornice over it.
    for k in range(5):
        n = -0.5 + k * 3.6
        p += [front(n - 1.1, n + 1.1, 5.0, 5.9, 0.6), front(n - 0.8, n + 0.8, 5.9, 7.9, 0.15), front(n - 1.0, n + 1.0, 7.9, 8.2, 0.35)]
    # The two doors in the middle, and the caged windows beside them.
    p += [front(5.3, 7.5, 0, 4.0, 0.15), front(8.5, 10.7, 0, 4.0, 0.15)]
    p += [front(n - 0.9, n + 0.9, 1.7, 3.8, 0.15) for n in (-0.5, 3.1, 12.6, 15.0)]
    # Its mark: the cornice, a row of windows on balconies, the band, the doors below.
    mark = ['###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '###########',
            '.#.##.##.#.',
            '.####.####.',
            '.####.####.']
    # The front faces east; the photographs take it from the south: the camera looks west-northwest.
    return {'o': [ring(c)], 'p': p, 'v': 295, 'g': mark}
