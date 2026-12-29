"""National Museum of Art, in the Baroque Palace on Piața Unirii, Timișoara (begun in 1754, according to local guides).

A long three-storey front on the square with a tiled mansard over its middle and two small gables over its two gateways;
lower-roofed ranges run back from both ends round a court.

Measured: the outline (OpenStreetMap, way 193223062, "Palatul Baroc") and the roofs' ridges (Esri World Imagery).
Heights are scaled from a square-on photograph of the front (heritageoftimisoara.ro), using its mapped length of 63.5 m:
cornice 14 m, mansard's upper edge 17.4, gables 18.3. The ridge behind it and the roofs of the side ranges, seen only
from the air, are estimates. The house at Strada Mercy 6 and the low building in the court are left out.

`along` runs east with the front and `out` south, away from the square, from the pin.
"""


def draw(h):
    s = h.site(95.24)
    part = h.part
    b = s.box
    p = []
    # The front range: walls to the cornice.
    p.append(part(b(-23, 40.5, -10.3, 9.4), 0, 14))
    # Its middle: the attic wall, the steep tiled slope, then the flatter roof behind to the ridge.
    p.append(part(b(-15.4, 34, -10.1, 9.2), 14, 15.2))
    for z0, z1, a, o0, o1 in ((15.2, 16.3, .5, -9.5, 7.2), (16.3, 17.4, 1.0, -8.8, 5.0)):
        p.append(part(b(-15.4 + a, 34 - a, o0, o1), z0, z1))
    p.append(part(b(-14, 32.6, -8.2, 3), 17.4, 19, 1.6, 'gabled'))
    # The two gables over the gateways.
    for a in (-2.6, 22):
        p.append(part(b(a - 1.7, a + 1.7, -10.4, -7.5), 14, 17.4))
        p.append(part(b(a - 1.9, a + 1.9, -10.5, -7), 17.4, 18.4))
    # The lower roofs at the two corners, and the ranges running back.
    p.append(part(b(-23, -15.4, -10.3, 9.4), 14, 17, 3, 'hipped'))
    p.append(part(b(34, 40.5, -10.3, 9.4), 14, 17, 3, 'hipped'))
    p.append(part(s.ring([(27.6, 9.4), (40.5, 9.4), (40.6, 32.8), (28.2, 32.9)]), 0, 17.5, 3.5, 'gabled'))
    p.append(part(b(-23.3, -7, 9.4, 18.9), 0, 16.5, 3.5, 'hipped'))
    outline = s.ring([(-23, -10.3), (40.5, -10.3), (40.6, 32.8), (28.2, 32.9), (27.6, 9.4), (-7, 9.4), (-7, 18.9), (-23.3, 19)])
    # The front from the square: the mansard between the lower corners, its gables, the gateways.
    mark = ['...#...#...',
            '..#######..',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###.###.###']
    return {'o': [outline], 'p': p, 'v': 185, 'g': mark}
