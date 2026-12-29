"""Musée des Beaux-Arts, Bordeaux: twin wings on either side of the garden behind the city hall (Palais Rohan), built
from 1875 to 1881 by Charles Burguet.

Each wing is a square two-storey pavilion on cours d'Albret and a long low gallery running back from it. The entrance of
each pavilion faces the garden: paired columns, a balustrade and a low curved pediment.
Sources: OpenStreetMap's outlines of the wings and their parts; the IGN's lidar heights and orthophoto; photographs of the
north wing's entrance (Wikimedia Commons). No photograph of the galleries from the ground was seen.
Measured (lidar): pavilion eaves about 15.8 m and ridge 19 m; galleries 9.7 m at the eaves, 14.1 m at the ridge.
Estimated from the photograph: the balustrade, the pediment (17.4 m) and the depth of the columns; that the south pavilion's
garden front matches the north one's, as its plan does. The north gallery's eaves are taken from the south one's, since the
lidar reads badly through its glass. The museum's exhibition hall, the Galerie des Beaux-Arts, stands apart and is not drawn.
`along` runs back from cours d'Albret; `out` runs from the north wing to the south wing.
"""


def draw(h):
    s = h.site(82.1, 44.8374, -0.581)
    part, box, ring = h.part, s.box, s.ring
    p = []
    north = [(-18.9, -92.2), (1.6, -92.3), (1.4, -70.8), (-16.7, -70.8)]
    south = [(-8.5, 14.9), (5.5, 14.9), (5.6, -6.6), (-10.6, -6.6)]

    def inset(q, d):
        ca, co = sum(a for a, _ in q) / 4, sum(b for _, b in q) / 4
        return [(a - d if a > ca else a + d, b - d if b > co else b + d) for a, b in q]
    for q in (north, south):
        p.append(part(ring(q), 0, 14.6))
        p.append(part(ring(inset(q, -0.5)), 7.6, 8.1))          # the band between the storeys, and the cornice
        p.append(part(ring(inset(q, -0.7)), 14.6, 15.2))
        p.append(part(ring(q), 15.2, 16.0))                      # the balustrade
        p.append(part(ring(inset(q, 0.7)), 15.2, 19.1, 3.3, 'hipped'))
    # The garden fronts: a middle bay between pairs of columns, its curved pediment above the balustrade.
    for mid, face, way in ((-7.65, -70.8, 1), (-2.4, -6.6, -1)):
        def bay(half, d, z0, z1):
            p.append(part(box(mid - half, mid + half, min(face - way * 0.6, face + way * d), max(face - way * 0.6, face + way * d)), z0, z1))
        bay(4.4, 0.5, 0, 14.6)
        for c in (-3.7, -2.3, 2.3, 3.7):
            for z0, z1 in ((2.2, 7.6), (8.6, 14.2)):
                p.append(part(box(mid + c - 0.4, mid + c + 0.4, min(face, face + way * 1.1), max(face, face + way * 1.1)), z0, z1))
        bay(4.6, 1.2, 0, 2.2)
        bay(4.6, 1.2, 7.6, 8.6)
        bay(4.6, 1.2, 14.2, 15.4)
        bay(4.3, 0.9, 15.4, 16.3)
        bay(3.2, 0.9, 16.3, 17.0)
        bay(1.7, 0.9, 17.0, 17.4)
        bay(3.2, 2.0, 0, 0.7)                                     # steps
    # The long galleries, and the small porches on their garden sides.
    for o0, o1, a0, a1 in ((-91.8, -79.1, 1.5, 82.6), (1.9, 14.6, 5.6, 82.3)):
        p.append(part(box(a0, a1, o0, o1), 0, 9.7))
        p.append(part(box(a0, a1, o0 - 0.4, o1 + 0.4), 9.2, 9.7))
        p.append(part(box(a0, a1, o0, o1), 9.7, 14.1, 4.4, 'hipped'))
    p.append(part(box(9.4, 14.6, -79.2, -76.6), 0, 4.2))
    p.append(part(box(27.9, 34.0, -0.4, 1.9), 0, 4.2))
    o = [ring([(-18.9, -92.2), (82.7, -91.8), (82.6, -79.0), (14.7, -79.2), (14.6, -76.6), (9.4, -76.7), (9.3, -79.2), (1.5, -79.3), (1.4, -70.8), (-16.7, -70.8)]),
         ring([(-8.5, 14.9), (82.2, 14.6), (82.3, 2.0), (34, 1.8), (34, -0.4), (27.9, -0.4), (27.9, 1.9), (5.6, 1.0), (5.6, -6.6), (-10.6, -6.6)])]
    mark = ['....###....',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # From cours d'Albret, with the garden between the two pavilions, turned a little to the north wing's entrance.
    return {'o': o, 'p': p, 'v': 60, 'g': mark}
