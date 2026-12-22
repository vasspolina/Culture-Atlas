"""Art Tower Mito, 5-6-8 Gokencho, Mito (Arata Isozaki with Atelier Mikami, built 1988 to 1990, opened 22 March 1990).

A concert hall, a theatre and a contemporary art gallery stand round three sides of a lawn plaza, and the titanium
tower rises from a low stepped triangle at the plaza's east corner. Sources: the Japanese Wikipedia article (100 m tower
of 57 equilateral titanium panels, 9.6 m a side; viewing room at 86.4 m; 4 storeys above ground; an 11 m entrance
atrium); japanarch.com (28 tetrahedra stacked); the Boerdijk-Coxeter helix that the tower follows; GSI and Esri aerial
photographs (z18) for every position; Wikimedia Commons photographs from the plaza, the street and the tower foot
("Art Tower Mito01.jpg", "Mito Art Tower.JPG", "Art Tower Mito 2022-03-20.jpg", the panoramio views).

The tower: 28 tetrahedra of 9.6 m edge make a helix whose corners lie on a circle of 3*sqrt(3)/10 x 9.6 = 5.0 m radius,
each corner 9.6/sqrt(10) = 3.04 m above the one before and turned 131.8 degrees; 31 corners span 91 m, so the helix is
drawn from 9 m (inside the stepped base) to 100 m, one triangular layer per corner. Published: 100 m, 9.6 m, 28, 86.4 m.
Estimated from the photographs and the lean of the roofs in the aerial view: the stepped base to 8 m (OpenStreetMap's
triangle, way 91043607, is its footprint); the copper-coned drum at the north-west corner (taken to be the round ACM
Theatre) 9 m walls, cone to 15 m, white top drum to 21 m; the white drum on the west (the concert hall) 14 m with a
square lantern to 17 m; the gallery along the north street 13 m with its glass pyramid to 19 m and two glazed hip
lights; the east wing, the long bar and the entrance block 9 to 11 m; the colonnade along the lawn 6 m; the round
pavilion at the south-west corner 8 m with a box to 13 m. OpenStreetMap's outline of the complex (way 95187732) is
drawn roughly and is not used; positions come from the aerial photograph, corrected for the lean of each roof.

`along` runs south-east down the street on the north side of the complex (bearing 120) from the pin; `out` runs to its
right, south-west across the plaza. The north street front is near out = -36; the plaza lawn runs from out = 15 to 60.
"""
import math


def draw(h):
    s = h.site(120)
    part = h.part
    p = []

    # The theatre at the north-west corner: a drum, a copper cone stepping in, and a white drum on top.
    ta, to = -11.5, -17.5
    p.append(part(s.circle(ta, to, 19.5), 0, 9))
    for i, (r, z0, z1) in enumerate(((17.5, 9, 11), (15.5, 11, 13), (13.5, 13, 15))):
        p.append(part(s.circle(ta, to, r), z0, z1))
    p.append(part(s.circle(ta, to, 11.2), 15, 21))

    # The entrance block and atrium between the theatre and the gallery.
    p.append(part(s.ring([(2, -15), (10, -27), (24, -6), (14, 5)]), 0, 11))
    p.append(part(s.ring([(-4, -2), (4, -14), (12, 4), (4, 8)]), 0, 8))

    # The long bar between the theatre and the concert hall.
    p.append(part(s.ring([(-24.4, 9.0), (6.3, 2.4), (9.7, 10.4), (-21.4, 18.4)]), 0, 10))

    # The concert hall: a white drum with a square lantern.
    ca, co = -2.7, 35.5
    p.append(part(s.circle(ca, co, 14.0), 0, 14))
    p.append(part(s.box(ca - 9.5, ca + 9.5, co - 9.5, co + 9.5), 14, 17))

    # The gallery along the north street, with its glass pyramid and two glazed hip lights.
    p.append(part(s.ring([(11, -30), (80, -34), (84, -17), (32, -9), (24, -6)]), 0, 13))
    p.append(part(s.box(36, 51, -32, -18), 13, 19, 6, 'pyramidal'))
    p.append(part(s.box(14, 28, -30, -20), 13, 16, 3, 'hipped'))
    p.append(part(s.box(59, 76, -32, -21), 13, 16, 3, 'hipped'))
    # The east wing down the side of the cascade court.
    p.append(part(s.box(70, 84, -17, 8), 0, 10))

    # The colonnade along the west side of the lawn.
    p.append(part(s.ring([(10.5, 9.5), (14.5, 9.5), (20.7, 54.3), (17.0, 54.3)]), 0, 6))

    # The round pavilion at the south-west corner, a box rising behind its drum.
    p.append(part(s.circle(12.2, 63.3, 10.5), 0, 8))
    p.append(part(s.box(5.7, 18.7, 56.8, 69.8), 0, 13))

    # The tower's stepped base: OpenStreetMap's triangle, stepping in twice.
    tri = [(57.8, 52.1), (85.8, 37.5), (58.4, 20.9)]
    ga, go = sum(q[0] for q in tri) / 3, sum(q[1] for q in tri) / 3
    for f, z0, z1 in ((1.0, 0, 3), (0.8, 3, 5.5), (0.6, 5.5, 8)):
        p.append(part(s.ring([(ga + (a - ga) * f, go + (o - go) * f) for a, o in tri]), z0, z1))

    # The tower: a Boerdijk-Coxeter helix of 28 tetrahedra, one triangular layer per corner.
    r, rise, turn, z0 = 3 * math.sqrt(3) / 10 * 9.6, 9.6 / math.sqrt(10), math.radians(131.81), 9.0
    def corner(i):
        return (ga + r * math.cos(i * turn), go + r * math.sin(i * turn))
    p.append(part(s.ring([corner(-1), corner(0), corner(1)]), 0, z0))
    for i in range(30):
        top = min(100.0, round(z0 + (i + 1) * rise, 2))
        p.append(part(s.ring([corner(i - 1), corner(i), corner(i + 1)]), round(z0 + i * rise, 2), top))
    last = round(z0 + 30 * rise, 2)
    if last < 100:
        p.append(part(s.ring([corner(29), corner(30), corner(31)]), last, 100.0))

    outline = s.ring([(-31, -17), (-20, -37), (11, -30), (80, -34), (85, 8), (70, 8), (66, 2), (24, 2), (21, 54),
                      (17, 54), (12, 22), (11, 49), (-17, 49), (-25, 18)])
    rnd = s.circle(12.2, 63.3, 10.5, 24)
    base = s.ring(tri)
    # The mark: the twisted tower standing over the low halls.
    mark = ['......#....',
            '.....##....',
            '......##...',
            '.....##....',
            '......##...',
            '.....##....',
            '......##...',
            '.....##....',
            '##...###.##',
            '###########',
            '###########']
    # Seen from the plaza's south side: the camera looks north-north-west past the tower to the gallery.
    return {'o': [outline, rnd, base], 'p': p, 'v': 345, 'g': mark}
