"""Geelong Gallery, 55 Little Malop Street, Geelong, on the south side of Johnstone Park between the Town Hall and the
Geelong Library and Heritage Centre. Opened 1915 as a memorial to George M. Hitchcock: a portico and vestibule facing
the park and the G. M. Hitchcock Gallery behind; galleries added in 1928 (Douglas), 1937 (Richardson), 1938
(McPhillimy, when the entrance moved to Little Malop Street), 1956 and 1971; renovated 2001 and 2017.

Sources: the Wikipedia article (history and order of building); the Wikimedia Commons photograph "Geelong Gallery from
Johnstone Park.jpg" (the park front: a raised classical front with a tetrastyle Ionic portico under a pediment and a
plain attic block, two bays with pilasters either side, a balustrade along the cornice, a flight of steps to the park);
Esri World Imagery seen from above (the roof: rows of ridged roof lights running across the building over the front
half, a grid of square lantern lights over the back half, a lower flat strip at the Little Malop Street end).
OpenStreetMap's outline (way 1251489847) is right: 26.6 m along the park front, 56.5 m deep, sharing its east wall
with the Town Hall and its west wall with the Library; its single height of 18.8 m is the Town Hall's and is wrong.

Published: nothing on dimensions. Plan from the mapped outline. Estimated from the photograph, scaled on the 26.6 m
front: the floor raised 2.5 m, columns 6 m, cornice 9.5 m, balustrade 10.3 m, pediment apex 11.8 m, attic 12.2 m.
Estimated from the aerial view: the galleries behind at 8.5 m with roof lights to 10.3 m, the back half at 8 m with
lanterns to 9.2 m, the Little Malop Street strip at 6 m.

`along` runs east-south-east (bearing 110) along the park front from its west corner; `out` runs south-south-west
into the building, so the park front is at out = 0 (the portico at out = -0.9) and the Little Malop Street end at
out = 56.5. The Town Hall is at along > 26.6, the Library at along < 0. The pin stands on the building.
"""


def draw(h):
    s = h.site(110, -38.1466776, 144.356887)
    part = h.part
    o = s.ring([(26.6, 56.5), (14.4, 56.4), (0.1, 56.3), (0.0, 11.6), (0.0, 0.0), (9.9, 0.0), (9.9, -0.9), (18.6, -0.9),
                (18.6, -0.1), (26.2, -0.1), (26.3, 5.8), (26.6, 5.8), (26.6, 26.1)])
    p = []
    # Steps up to the portico from the park.
    p.append(part(s.box(8.4, 20.1, -5.0, -3.3), 0, 0.8))
    p.append(part(s.box(8.4, 20.1, -3.3, -1.6), 0, 1.6))
    p.append(part(s.box(9.9, 18.6, -1.6, 0.5), 0, 2.5))
    # The front range: vestibule and the bays either side, cornice and balustrade.
    p.append(part(s.box(0.0, 26.4, 0.0, 7.0), 0, 9.5))
    p.append(part(s.box(0.0, 9.9, 0.0, 7.0), 9.5, 10.3))
    p.append(part(s.box(18.6, 26.4, 0.0, 7.0), 9.5, 10.3))
    # The portico: four columns, the pediment, the attic block behind it.
    for a in (10.6, 13.1, 15.4, 17.9):
        p.append(part(s.circle(a, -0.45, 0.45, 12), 2.5, 8.5))
    p.append(part(s.box(9.9, 18.6, -0.9, 0.0), 8.5, 9.5))
    p.append(part(s.box(9.9, 18.6, -0.9, 9.5), 9.5, 11.8, 2.3, 'gabled'))
    p.append(part(s.box(10.4, 18.1, 3.0, 8.5), 9.5, 12.2))
    # The galleries behind, with rows of ridged roof lights across them.
    p.append(part(s.box(0.0, 26.6, 7.0, 30.0), 0, 8.5))
    for i in range(6):
        o0 = 8.5 + 3.5 * i
        p.append(part(s.box(2.0, 24.6, o0, o0 + 2.2), 8.5, 10.3, 1.3, 'gabled'))
    # The back half: flat, with a grid of lantern lights.
    p.append(part(s.box(0.0, 26.6, 30.0, 50.0), 0, 8.0))
    for a in (4.0, 11.3, 18.6):
        for o0 in (33.0, 40.5):
            p.append(part(s.box(a, a + 4.5, o0, o0 + 4.5), 8.0, 9.2, 0.6, 'hipped'))
    # The lower strip on the Little Malop Street side.
    p.append(part(s.ring([(0.0, 50.0), (26.6, 50.0), (26.6, 56.5), (14.4, 56.4), (0.1, 56.3)]), 0, 6.0))
    g = ['.....#.....',
         '...##.##...',
         '##.#####.##',
         '###########',
         '#.##.#.##.#',
         '#.##.#.##.#',
         '#.##.#.##.#',
         '#.##.#.##.#',
         '###########',
         '....###....',
         '...#####...']
    return {'o': [o], 'p': p, 'v': 200, 'g': g}
