"""Drammens Museum, Konnerudgata 7, Drammen: the museum building of 1930 (Christian Fredrik Arbo), a white three-storey block under a steep hipped
roof, and beside its garden the Lyche pavilion of 1990, a low exhibition building with a raised middle hall and a glazed bay towards the garden.

Plan: OpenStreetMap, which agrees with the national lidar. Measured (lidar, above the ground at the front, 2.4 m above sea): museum building eaves
12 m, ridge 19.7; pavilion side halls 7, middle hall eaves 8.6 and ridge 10.1, raised rooflight box 9.9 to 10.8, back bay 5.3. Counted and placed
from photographs: four dormers on each long side and one on the south end (the north end was not seen, so none is drawn there).
Estimated: how far the pavilion's glass bay stands out (1.4 m) and its height (7.2 m, just above the side halls in photographs), the dormers' size.
Chimneys, the garden and its terrace are left out. So are the old Marienlyst manor houses across the garden, which are separate buildings.

`along` runs north-north-west (bearing 346) with the garden front, `out` towards the garden (east).
"""
import math

B = 346


def draw(h):
    s = h.site(B, 59.7381, 10.1971)
    p = []

    def wall(ring, top, base=0):
        p.append(h.part(s.ring(ring), base, top))

    def plane(ring, low, high, a, o):
        """A roof slope from `low` up to `high`, falling towards (a, o)."""
        q = h.part(s.ring(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)

    def box(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]
    # museum building
    a0, a1, o0, o1, e, r = -20.5, 17.4, -4, 12.6, 12, 19.7
    m0, m1 = (-12.3, 4.3), (9.2, 4.3)
    main = box(a0, a1, o0, o1)
    wall(main, e)
    plane([(a0, o1), (a1, o1), m1, m0], e, r, 0, 1)
    plane([(a0, o0), (a1, o0), m1, m0], e, r, 0, -1)
    plane([(a0, o0), (a0, o1), m0], e, r, -1, 0)
    plane([(a1, o0), (a1, o1), m1], e, r, 1, 0)
    for a in (-10.9, -4.6, 1.6, 7.9):
        wall(box(a - .9, a + .9, 8.6, 11.3), 15.1, e)
        wall(box(a - .9, a + .9, -2.7, 0), 15.1, e)
    wall(box(-19.2, -16.5, 3.4, 5.2), 15.1, e)
    # Lyche pavilion
    pav = [(-50, 15.5), (-45.4, 15.5), (-45.4, 13.7), (-35.8, 13.7), (-35.8, 15.5), (-31.3, 15.5), (-31.3, 41.3), (-36.4, 41.3),
           (-36.4, 39.2), (-44.7, 39.2), (-44.7, 41.3), (-50, 41.3)]
    wall(box(-50, -45.1, 15.5, 41.3), 7)
    wall(box(-36.1, -31.3, 15.5, 41.3), 7)
    wall(box(-45.1, -36.1, 15.5, 39.2), 8.6)
    plane(box(-45.1, -40.6, 15.5, 39.2), 8.6, 10.1, -1, 0)
    plane(box(-40.6, -36.1, 15.5, 39.2), 8.6, 10.1, 1, 0)
    wall(box(-45.1, -36.1, 20, 23.4), 9.9)
    plane(box(-45.1, -36.1, 20, 21.7), 9.9, 10.8, 0, -1)
    plane(box(-45.1, -36.1, 21.7, 23.4), 9.9, 10.8, 0, 1)
    wall(box(-45.4, -35.8, 13.7, 15.5), 5.3)
    bay = [(-44.7, 41.5), (-42.6, 42.7), (-38.5, 42.7), (-36.4, 41.5)]
    wall([(-44.7, 39.2)] + bay + [(-36.4, 39.2)], 7.2)
    return {'o': [s.ring(main), s.ring(pav[:8] + bay[::-1] + pav[10:])], 'p': p, 'v': 256,
            'g': ['...#####...',
                  '..#######..',
                  '.#########.',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#####.#####']}
