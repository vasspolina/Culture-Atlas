"""Poster Museum at Wilanow, Warsaw: the hall built on the site of the palace's riding school.

The riding school's low classical front stands before a plain hall, opened in 1968, between two splayed concrete fins; the hall's
roof is folded into sharp ridges that run across it. A long flat store and a small newer gallery adjoin at the back.
From two photographs of the front (muzea.waw.pl) and the view from above (Esri World Imagery).

Measured: the outlines (OpenStreetMap, ways 201494524, 201494530 and 201494557) and the folds of the roof, from above.
Scaled from the photograph of the front, taking the mapped 20 m between the fins: the hall's wall 9 m, the fins rising
to 10, the old front 6.9 with its pediment at 8.4. The depth of the folds, and the heights of the store and the newer
gallery, seen only from above, are estimates.

`along` runs east with the front and `out` south, away from the lane, from the pin.
"""


def draw(h):
    s = h.site(87.9)
    part = h.part
    b = s.box
    c = -2.5                      # the middle of the front
    p = []
    # The hall, and its folded roof behind the front wall.
    p.append(part(b(-10.4, 5.4, 3.5, 40.5), 0, 7.6))
    p.append(part(b(-10.4, 5.4, 3.3, 4), 0, 9))
    p.append(part(b(-10.4, 5.4, 39.9, 40.5), 0, 8.8))
    for i in range(10):
        d = 4 + 3.59 * i
        p.append(part(b(-10.2, 5.2, d, d + 3.59), 7.6, 9, 1.4, 'gabled'))
    # The two fins, splayed and rising outward.
    for x0, x1 in ((-10.6, -12.5), (5.4, 7.4)):
        d = .5 if x1 > x0 else -.5
        p.append(part(s.ring([(x0, 4), (x0 + d, 4), ((x0 + x1) / 2 + d, 1.7), ((x0 + x1) / 2, 1.7)]), 0, 9.4))
        p.append(part(s.ring([((x0 + x1) / 2, 1.7), ((x0 + x1) / 2 + d, 1.7), (x1 + d, -.4), (x1, -.4)]), 0, 10))
    # The old front: a wall with its cornice, the middle forward under a pediment, the doorway's two plinths.
    p.append(part(b(c - 7.4, c + 7.4, 1.9, 3.4), 0, 6.3))
    p.append(part(b(c - 7.6, c + 7.6, 1.6, 3.4), 6.3, 6.9))
    p.append(part(b(c - 4.2, c + 4.2, 1.3, 3.4), 0, 6.3))
    p.append(part(b(c - 4.6, c + 4.6, 1, 3.4), 6.3, 6.9))
    # The pediment, in three steps (its ridge runs back into the wall).
    for w, z in ((3.7, 6.9), (2.4, 7.4), (1.1, 7.9)):
        p.append(part(b(c - w, c + w, 1.1, 3.4), z, z + .5))
    for a in (-2.9, 2.9):
        p.append(part(b(c + a - .5, c + a + .5, -.6, .9), 0, 1.7))
        p.append(part(b(c + a - .3, c + a + .3, -.4, .7), 1.7, 3))
    # The store and the newer gallery with its glazed pyramid.
    store = [(-62.3, 46.7), (-55.2, 44), (-34.1, 35.8), (-30.6, 34.6), (-10.5, 34.6), (-10.5, 40.5), (-12.5, 40.5), (-12.5, 46.7), (-26.8, 46.6), (-58.7, 58.6)]
    p.append(part(s.ring(store), 0, 4.6))
    new = [(-72, 28.8), (-54.9, 28.7), (-50.8, 39.9), (-55.9, 42), (-55.2, 44), (-62.3, 46.7), (-63.2, 44.8), (-66.1, 45.9)]
    p.append(part(s.ring(new), 0, 5.6))
    p.append(part(b(-64.5, -58.5, 33.5, 39.5), 5.6, 7.2, 1.6, 'pyramidal'))
    hall = s.ring([(-12.5, -.5), (-10.4, 3.5), (-10.4, 34.6), (-10.4, 40.5), (5.4, 40.5), (5.4, 3.7), (7.5, -.3), (6.6, 1), (.6, 1), (-6.3, 1), (-11.6, 1)])
    # The front from the lane: the pediment and the arch before the plain wall, the fins at the sides.
    mark = ['#.........#',
            '###########',
            '#....#....#',
            '#..#####..#',
            '#.#######.#',
            '#.........#',
            '#.#######.#',
            '#.##...##.#',
            '#.##...##.#',
            '#.##...##.#']
    return {'o': [hall, s.ring(store), s.ring(new)], 'p': p, 'v': 190, 'g': mark}
