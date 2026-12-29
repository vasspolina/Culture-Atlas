"""Te Pataka Toi Adam Art Gallery, Victoria University of Wellington, Kelburn campus (Athfield Architects, opened
September 1999), a tall zinc-clad sliver built over an old outdoor stair, wedged between the Old Kirk Building, the
Hunter Building and the Student Union.

Drawn: the long zinc wedge on its concrete base, with its narrow end to the east; the stair shaft on its north side;
the low link; and the glazed entrance box on the upper forecourt.

Sources: OpenStreetMap way 251420391 ('Adam Art Gallery') for the plan; the open 1 m lidar of Wellington (LINZ,
2019-2020) for the roofs; the builder's elevation drawing (L.T. McGuinness), which gives the bottom edge of the zinc
and the stair shaft; photographs on Wikimedia Commons (forecourt and the north-east corner) and on the New Zealand
Institute of Architects' award page.

Measured (lidar): the ground falls about 13 m, from 99.6 m above sea level at the forecourt to 86.5 m beside Hunter.
The model stands on the low ground: the wedge's parapet is 20.9 m above it, the shaft 18.5, the link 17.3, the entrance
box 18.9 (6 m above its own forecourt, which the flat map cannot show). Read off the elevation: the zinc starts 6.4 m up.
Estimated: how far the base stands back under the zinc. The red-roofed block between the link and the theatre, which
OpenStreetMap takes into the gallery's outline, is left out: it matches the theatre, and the elevation does not show it.

`along` runs north from the pin, `out` runs east.
"""


def draw(h):
    s = h.site(0, -41.2886, 174.769)
    P = h.part
    TOP = 20.9
    outline = [(-14.4, -2.2), (-2.2, -0.7), (-0.3, -1.8), (3.0, -3.5), (3.9, -3.9), (5.5, -2.9), (8.7, -2.5), (8.4, 0.9),
               (8.1, 4.1), (18.6, 24.3), (14.1, 26.2), (4.0, 6.7), (1.4, 1.6), (-9.5, 1.6), (-9.7, 3.4), (-14.6, 3.4)]
    p = [
        # the concrete base, set back under the zinc
        P(s.ring([(8.7, 6.3), (17.6, 23.5), (14.3, 24.9), (5.4, 7.7)]), 0, 6.4),
        # the zinc wedge
        P(s.ring([(8.6, 5.1), (18.6, 24.3), (14.1, 26.2), (4.1, 6.9)]), 6.4, TOP),
        # its inner end: a band of zinc over a concrete wall
        P(s.ring([(4.0, -3.0), (8.1, 5.3), (4.1, 6.9), (0.3, -1.1)]), 0, 17.0),
        P(s.ring([(3.9, -3.9), (8.1, 4.1), (8.6, 5.1), (4.1, 6.9), (-0.3, -1.8)]), 17.0, TOP),
        # the stair shaft on the north side
        P(s.ring([(5.5, -2.9), (8.7, -2.5), (8.4, 0.9), (6.3, 0.9), (4.4, -2.9)]), 0, 18.5),
        # the link and the glazed entrance box
        P(s.ring([(-9.5, -1.6), (-2.2, -0.7), (-0.3, -1.8), (1.4, 1.6), (-9.5, 1.6)]), 0, 17.3),
        P(s.ring([(-14.4, -2.2), (-9.5, -1.6), (-9.7, 3.4), (-14.6, 3.4)]), 0, 18.9),
    ]
    g = ['.##........',
         '.#####.....',
         '.########..',
         '.##########',
         '.##########',
         '.##########',
         '.##########',
         '.#########.',
         '..########.',
         '..########.']
    return {'o': [s.ring(outline)], 'p': p, 'v': 200, 'g': g}
