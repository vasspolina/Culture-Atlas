"""Schaezlerpalais, Maximilianstraße 46, Augsburg: a banker's palace of 1765 to 1770 by Karl Albert von Lespilliez, a short front of seven
bays with a gable towards the Hercules fountain and a wing over 100 m deep behind it, ending in the ballroom above an arcade on
the garden; three storeys under one mansard roof (kunstsammlungen-museen.augsburg.de, whose floor plans give the extent).

Measured: plan and roof planes, Bavaria's open LoD2 building model; heights checked on the state's 0.2 m surface model less its terrain:
cornice 15.5 m, break of the mansard 19.9, ridge 25.6 at the front, 21.9 along the middle and 23.3 over the ballroom wing, court
block with the glass roof 18.3, lift tower 14.4.
Seen: the front and the north side from the street, the garden side (museen-in-bayern.de, the museum's site), the roofs from above.
Estimated: the height, depth and bays of the garden arcade. The balcony, the dormers, the chimneys and the ornament are left out, as are
the church at the west end (State Gallery) and the neighbouring houses.

`along` runs from the garden end to the front on Maximilianstraße (bearing 81), `out` runs from the side street to the courts and garden.
"""
import math


def draw(h):
    B, G = 81, 1.1     # G: the street on the model's scale
    s = h.site(B, 48.36505, 10.89865)
    r, part = s.ring, h.part

    def face(*pts):
        """One roof plane from its corners (along, out, height above sea level less the state model's zero)."""
        nx = ny = nz = 0
        for (x, y, z), (X, Y, Z) in zip(pts, pts[1:] + pts[:1]):
            nx, ny, nz = nx + (y - Y) * (z + Z), ny + (z - Z) * (x + X), nz + (x - X) * (y + Y)
        if nz < 0:
            nx, ny = -nx, -ny
        lo, hi = min(p[2] for p in pts) - G, max(p[2] for p in pts) - G
        q = part(r([p[:2] for p in pts]), round(lo, 1), round(hi, 1), round(round(hi, 1) - round(lo, 1), 1), "skillion")
        q[5] = round(B + math.degrees(math.atan2(ny, nx))) % 360
        return q

    E, K = 16.6, 21.0     # cornice, break of the mansard
    e, k = lambda a, o: (a, o, E), lambda a, o: (a, o, K)
    A = 5.2               # the garden arcade
    # walls: the ground floor, set back behind the arcade, and the two storeys over it (a string course runs between them)
    front = [(-59.6, -4.4), (-52.9, 0.9), (46.8, -1.1), (47.8, 18.0), (28.7, 18.1), (28.2, 7.5), (-20.7, 8.5)]
    p = [part(r(front + [(-20.8, 10.0), (-59.75, 10.9)]), 0, A),
         part(r(front + [(-20.9, 13.0), (-59.8, 13.9)]), A, E - G)]
    n = 11
    for i in range(n + 1):     # piers of the arcade
        a = -59.75 + (38.8 - 1.1) * i / n
        o = 13.9 - 0.9 * i / n
        p.append(part(s.box(a, a + 1.1, o - 1.0, o), 0, A))
    # the steep lower slopes of the mansard
    p += [face(k(-59.7, -3.0), k(-52.8, 2.4), e(-52.9, 0.9), e(-59.6, -4.4)),
          face(k(-52.8, 2.4), k(44.9, 0.4), e(46.8, -1.1), e(-52.9, 0.9)),
          face(k(44.9, 0.4), k(45.9, 18.0), e(47.8, 18.0), e(46.8, -1.1)),
          face(k(30.8, 18.1), k(30.1, 6.0), e(28.2, 7.5), e(28.7, 18.1)),
          face(k(30.1, 6.0), k(8.6, 6.4), e(8.6, 7.9), e(28.2, 7.5)),
          face(k(8.6, 6.4), k(-22.5, 7.1), e(-20.7, 8.5), e(8.6, 7.9)),
          face(k(-22.5, 7.1), k(-22.6, 11.5), e(-20.9, 13.0), e(-20.7, 8.5)),
          face(k(-22.6, 11.5), k(-60.0, 12.3), e(-59.8, 13.9), e(-20.9, 13.0))]
    # what stands inside them
    p += [part(r([(-59.7, -2.6), (-52.8, 2.8), (-22.9, 2.2), (-23.0, 11.1), (-60.0, 11.9)]), E - G, K - G),
          part(r([(-22.9, 2.2), (30.4, 1.1), (30.4, 5.6), (-22.9, 6.7)]), E - G, K - G),
          part(r([(30.4, 1.1), (44.5, 0.8), (45.5, 18.0), (31.1, 18.1)]), E - G, K - G)]
    # the flatter upper slopes
    R, M, L = 26.7, 23.0, 24.4
    p += [face(k(44.9, 0.4), k(45.9, 18.0), (38.3, 18.1, R), (37.8, 8.7, R)),
          face(k(30.8, 18.1), (38.3, 18.1, R), (37.8, 8.7, R), (32.7, 3.6, M), k(30.1, 6.0)),
          face(k(44.9, 0.4), (37.8, 8.7, R), (32.7, 3.6, M), k(30.1, 0.7)),
          face(k(30.1, 0.7), (32.7, 3.6, M), (-25.5, 4.5, M), k(-25.5, 1.9)),
          face(k(30.1, 6.0), (32.7, 3.6, M), (-25.5, 4.5, M), k(-22.5, 7.1)),
          face(k(-25.5, 1.9), (-25.5, 4.5, M), (-27.7, 6.9, L), (-60.0, 7.4, L), k(-52.8, 2.4)),
          face(k(-52.8, 2.4), (-60.0, 7.4, L), k(-59.7, -3.0)),
          face(k(-22.5, 7.1), k(-22.6, 11.5), (-27.7, 6.9, L), (-25.5, 4.5, M)),
          face(k(-22.6, 11.5), k(-60.0, 12.3), (-60.0, 7.4, L), (-27.7, 6.9, L))]
    # the gable over the middle of the front
    p += [part(r([(46.3, 4.8), (47.2, 4.8), (47.6, 12.6), (46.7, 12.6)]), E - G - 0.2, E - G),
          face((46.3, 4.8, E), (47.3, 4.8, E), (47.5, 8.7, 18.6), (46.5, 8.7, 18.6)),
          face((46.7, 12.6, E), (47.7, 12.6, E), (47.5, 8.7, 18.6), (46.5, 8.7, 18.6))]
    # in the court: the glass-roofed block and the lift
    p += [part(r([(-2.1, 7.0), (8.5, 6.8), (8.7, 17.3), (-1.9, 16.8)]), 0, 18.3),
          part(r([(21.5, 7.6), (24.7, 7.5), (24.9, 15.8), (21.6, 15.9)]), 0, 14.4)]
    mark = ['.#########.',
            '###########',
            '####.#.####',
            '###.###.###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    o = r([(-59.6, -4.4), (-52.9, 0.9), (46.8, -1.1), (47.8, 18.0), (28.7, 18.1), (28.2, 7.5), (24.7, 7.5), (24.9, 15.8), (21.6, 15.9),
           (21.5, 7.6), (8.5, 7.9), (8.7, 17.3), (-1.9, 16.8), (-2.1, 8.0), (-20.7, 8.5), (-20.9, 13.0), (-59.8, 13.9)])
    # The front on Maximilianstraße with the long side behind it.
    return {'o': [o], 'p': p, 'v': 225, 'g': mark}
