"""Museo de la Solidaridad Salvador Allende, Palacio Heiremans, Avenida República 475, Santiago (house built 1925 for
Amadeo Heiremans; the museum has been here since 2006).

From the street photographs on Wikimedia Commons ("Palacio Heiremans, Santiago 20220626.jpg", "2017 Santiago de Chile -
Museo de la Solidaridad Salvador Allende - Casa Heiremans Brockmann - Av. República 475.jpg"), the roof terrace
("Museo de la Solidaridad Salvador Allende.jpg"), Esri aerial imagery, and OpenStreetMap: the palace's outline (way
323353157, "Palacio Heiremans") and the museum's lot (way 828126833). The house faces east onto República: two storeys
over a raised basement, a steep slate hipped roof with a dormer, an arcaded loggia on the south half of the front, and
a narrow brick tower at the north end of the front, a bay window on it, rising a storey above the eaves to a stepped
top. Behind it a lower flat-roofed wing carries the terrace; at the back of the lot a broad flat-roofed hall, seen only
from above. No dimensions are published: all heights are estimates from the photographs (storeys about 4.2 m, eaves
about 10 m, ridge about 15.5 m, tower about 20 m); the plan is OpenStreetMap's. `along` runs north, `out` runs east;
the frame's origin is the pin.
"""


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):              # pts as (east, north) metres from the pin
        return s.ring([(n, e) for e, n in pts])

    def box(e0, e1, n0, n1):
        return ring([(e0, n0), (e1, n0), (e1, n1), (e0, n1)])

    palace = [(-1.0, 9.2), (-0.8, 6.6), (-3.8, 6.2), (-3.1, -0.1), (-8.5, -0.8), (-7.1, -13.4), (5.0, -11.5), (4.7, -9.1),
              (9.6, -8.6), (9.9, -10.6), (10.8, -11.1), (12.0, -11.1), (13.0, -10.9), (14.0, -10.0), (14.4, -8.4),
              (22.3, -7.8), (25.4, -6.3), (24.5, 0.0), (19.9, 4.4), (26.0, 5.7), (25.7, 9.5), (22.4, 9.5), (21.9, 12.6)]
    hall = [(-35.7, 9.2), (-9.5, 8.0), (-9.5, -17.0), (-30.4, -21.3)]
    p = []
    # The house: raised basement, two storeys, and the steep slate hipped roof.
    p.append(part(ring([(-0.5, 9.0), (21.5, 12.2), (23.5, 0.0), (24.5, -6.0), (22.0, -7.6), (4.5, -9.0), (-0.5, -8.0)]),
                  0, 15.5, 5.5, 'hipped'))
    # The south half of the front: the loggia block with the balcony, a little forward, under its own lower hip.
    p.append(part(box(17.0, 25.0, -7.5, 0.5), 0, 13.0, 3.0, 'hipped'))
    # The round stair turret on the south side.
    p.append(part(s.circle(-10.3, 11.6, 1.9, 16), 0, 11.5, 2.5, 'cone'))
    # The rear wing with the roof terrace, a storey and a half, flat.
    p.append(part(ring([(-3.8, 6.2), (-0.5, 6.2), (-0.5, -11.0), (-7.1, -13.4), (-8.5, -0.8), (-3.1, -0.1)]), 0, 6.5))
    # The tower at the north end of the front: brick shaft above the eaves, its stepped top and pinnacle.
    p.append(part(box(21.6, 25.8, 5.4, 9.5), 0, 17.0))
    p.append(part(box(22.3, 25.1, 6.0, 8.9), 17.0, 19.0))
    p.append(part(box(23.0, 24.4, 6.7, 8.2), 19.0, 21.0, 2.0, 'pyramidal'))
    # The dormer on the front slope.
    p.append(part(box(16.5, 19.0, 0.0, 2.2), 10.0, 13.5, 1.5, 'gabled'))
    # The flat-roofed hall at the back of the lot, seen from above only.
    p.append(part(ring(hall), 0, 5.0))
    o = [ring(palace), ring(hall)]
    mark = ['.........#.',
            '........###',
            '...#....###',
            '..#####.###',
            '.#######.##',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#..#..#.#.#',
            '#..#..#.#.#',
            '###########']
    # Seen from Avenida República, looking west at the front.
    return {'o': o, 'p': p, 'v': 262, 'g': mark}
