"""The Phillips Collection, 1600 21st Street NW at Q Street, Dupont Circle, Washington: the Duncan Phillips House
(Hornblower & Marshall, 1897, Georgian Revival; enlarged northward along 21st Street in 1907 and later; the museum
opened in it in 1921), the Goh Annex to the north (a modernist wing of 1960, reconceived in 1989), and the Sant
Building beyond it (Arthur Cotton Moore, opened 2006; about 30,000 sq ft, most of it below ground).

Sources: OpenStreetMap (DC GIS outlines of the Duncan Phillips House, the Goh Annex at 1612 and the Sant Building at
1618 21st Street), the English Wikipedia article, and photographs on Wikimedia Commons ("Phillips Collection 2026a.jpg"
from the Q Street corner, "The Phillips Collection building.jpg" looking south along 21st Street, "1600 block of 21st
Street, N.W. - Blizzard of 2010.JPG", "Duncan Phillips House 2013-10-01 16-03-16.jpg"). The house: a brownstone base
and three storeys of red brick to a cornice, a round bay on the 21st Street front and another on Q Street, then a tall
slate mansard with dormers and a flatter copper top, and big brick chimneys at the Q Street end and the north end. The
newer block on 21st Street (the bird relief beside its door): a buff stone ground storey, two storeys of brick, and a
slate mansard with a glazed ridge.

Published: the dates and architects above. All heights are estimated from the photographs: the house cornice 15 m and
the top of its mansard 21.5 m, the chimneys 24 m; the annex and the Sant Building 14 m to the cornice and 18 to 19 m
over their mansards; the low link between house and annex 10 m. Plan positions are the mapped outlines.

`along` runs north, up 21st Street; `out` runs east, towards 21st Street (the street front is at out = 9 to 10.5,
Q Street at along = -40). The origin is the pin, which stands on the house's north wing.
"""

HOUSE = [(-2.1, -39.3), (-0.9, -40.5), (0.9, -40.6), (2.6, -40.0), (3.4, -38.8), (8.9, -38.9), (9.0, -29.8),
         (9.8, -28.8), (10.1, -27.5), (9.7, -25.8), (9.0, -25.0), (9.0, -15.0), (8.3, -15.0), (8.3, -12.4),
         (6.2, -12.4), (6.2, -2.3), (8.3, -2.3), (8.3, 2.3), (6.2, 2.2), (6.2, 3.2), (-2.8, 3.1), (-5.5, 3.2),
         (-8.3, 3.1), (-8.2, -16.0), (-2.3, -16.0)]
LINK = [(-5.5, 6.7), (-5.5, 3.2), (-2.8, 3.1), (-2.8, 6.7)]
GOH = [(8.5, 28.3), (8.5, 23.1), (9.4, 22.1), (10.9, 18.6), (10.6, 16.1), (9.7, 14.3), (8.3, 12.7), (8.3, 7.5),
       (6.5, 7.5), (6.5, 6.7), (-2.8, 6.7), (-5.5, 6.7), (-20.5, 6.8), (-20.5, 13.4), (-16.6, 13.4), (-16.6, 22.6),
       (-17.9, 22.6), (-17.9, 24.9), (-16.5, 24.9), (-16.5, 28.3), (-14.5, 28.3)]
SANT = [(8.9, 43.3), (9.6, 43.3), (9.6, 34.5), (10.5, 33.8), (10.5, 30.5), (9.8, 29.7), (9.8, 28.4), (8.5, 28.3),
        (-14.5, 28.3), (-14.6, 34.7), (-8.2, 34.7), (-8.2, 42.6), (-8.1, 43.3)]


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    def box(e0, e1, n0, n1):
        return s.box(n0, n1, e0, e1)

    p = []
    # The house: base and brick storeys to the cornice, on the whole mapped outline (both round bays in it).
    p.append(part(ring(HOUSE), 0, 15.0))
    # The mansard over the 21st Street block, the original house and its 1907 north extension.
    p.append(part(box(-2.0, 8.6, -38.6, 2.6), 15.0, 21.5, 6.5, 'mansard'))
    # The rear (west) range of the north wing under its own, lower mansard.
    p.append(part(box(-8.0, -2.0, -15.6, 2.8), 15.0, 20.0, 5.0, 'mansard'))
    # Chimneys: the big stack on the Q Street end, one on the north end, one at the back.
    p.append(part(box(2.6, 4.6, -39.4, -37.6), 15.0, 24.0))
    p.append(part(box(5.0, 6.6, 1.0, 3.0), 15.0, 23.5))
    p.append(part(box(-2.6, -1.2, -17.0, -15.4), 15.0, 23.0))
    # The low link between the house and the annex.
    p.append(part(ring(LINK), 0, 10.0))

    # The Goh Annex: stone ground storey and brick above, a mansard behind the cornice.
    p.append(part(ring(GOH), 0, 14.0))
    p.append(part(box(-16.0, 8.0, 7.5, 27.8), 14.0, 18.0, 4.0, 'mansard'))
    # The Sant Building (2006), with the entrance on 21st Street: the same build, its mansard a little taller.
    p.append(part(ring(SANT), 0, 14.0))
    p.append(part(box(-8.0, 9.4, 28.8, 42.8), 14.0, 19.0, 5.0, 'mansard'))

    o = [ring(HOUSE), ring(LINK), ring(GOH), ring(SANT)]
    g = [
        "....#......",
        "..#####....",
        ".#.#.#.###.",
        "###########",
        "#.#.#.#.#.#",
        "###########",
        "#.#.#.#.#.#",
        "###########",
        "#.#.###.#.#",
        "###########",
    ]
    return {'o': o, 'p': p, 'v': 300, 'g': g}
