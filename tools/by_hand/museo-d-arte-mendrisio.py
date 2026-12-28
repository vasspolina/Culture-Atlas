"""Museo d'arte Mendrisio, in the former Servite convent of San Giovanni: plastered two-storey ranges under tiled roofs round a square
cloister with an arcade on all four sides, a clock with a little bell gable over the north arcade, and a second, open court behind.

Measured: plan and every roof height, from swisstopo's lidar surface (2020) less its terrain model, above the cloister (362.2 m above sea):
eaves 8.2 to 9.2 m, ridges 10.2 to 10.9; the east end of the north range is lower, 7.4 to 8.7. The street on the west side lies
almost two metres lower, so the real wall shows that much more there. Photographs of the cloister from three corners and of the street side.
Estimated from the cloister photographs: the arcade (3.8 m to the top of the arches, five openings north, four south and east; the west
side's five and the depth of the walk, 3 m, are guesses) and the bell gable (12.2 m).
The museum's own site says it grew in two stages inside this complex but not into which rooms; the ranges are drawn whole. Not drawn: the
church of San Giovanni, which closes the cloister on the east behind the walk, its tower, and the oratory at the south-west corner.

`along` runs north with the street front (bearing 355.5), `out` east, away from the street.
"""
import math

B = 355.5


def draw(h):
    s = h.site(B, 45.872846, 8.98788)
    p = []

    def box(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]

    def wall(ring, top, base=0):
        p.append(h.part(s.ring(ring), base, top))

    def plane(ring, low, high, a, o):
        """A roof slope from `low` up to `high`, falling towards (a, o)."""
        q = h.part(s.ring(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)

    # walls: west range, south range, clock range, north range and its low end
    wall([(-29.4, -14.4), (0, -14.9), (23.6, -16.1), (23.6, -9), (10.9, -7.3), (-29.4, -7.3)], 8.2)
    wall(box(1, 11, -7.3, -3.2), 7.4)
    wall(box(-29.3, -28, -7.3, 10.9), 8.4)
    wall(box(-6.4, 1, -7.3, 9.3), 8.9)
    wall(box(20.2, 23.4, -9, -2.6), 7.8)
    wall([(11.1, -9), (20.2, -9), (20.6, -2.6), (21.8, 24), (13.6, 24), (11.3, -3.2)], 9)
    wall([(13.7, 24), (22.6, 24), (22.6, 36), (14, 36)], 7.4)
    # upper storey over the cloister walk, and its columns
    wall([(-28, -7.3), (-6.4, -7.3), (-9.4, -4.3), (-25, -4.3)], 8.2, 3.8)
    wall([(-28, -7.3), (-25, -4.3), (-25, 8.5), (-28, 10.9)], 8.2, 3.8)
    wall([(-6.4, -7.3), (-6.4, 10.9), (-9.4, 8.5), (-9.4, -4.3)], 8.2, 3.8)
    wall([(-28, 10.9), (-25, 8.5), (-9.4, 8.5), (-6.4, 10.9)], 8.2, 3.8)
    wall(box(-28, -6.4, 10.6, 10.9), 3.8)
    cols = [(-9.7, -4 + 12.2 * i / 5) for i in range(6)] + [(-24.7, -4 + 12.2 * i / 4) for i in range(5)]
    cols += [(-24.7 + 15 * i / 5, -4) for i in range(1, 5)] + [(-24.7 + 15 * i / 4, 8.2) for i in range(1, 4)]
    for a, o in cols:
        p.append(h.part(s.circle(a, o, .3, 8), 0, 3.8))
    # roofs
    plane([(-29.8, -14.7), (24, -16.6), (15.7, -9.2), (-29.8, -9.2)], 8.3, 10.3, -.035, -1)
    plane([(-29.6, -9.2), (-3.2, -9.2), (-9.8, -3.8), (-24.6, -3.8)], 8.2, 10.2, 0, 1)
    plane([(-3.2, -9.2), (15.7, -9.2), (11, -2.8), (1, -2.8)], 7.4, 10.3, 0, 1)
    plane(box(-22.4, -16.6, -14.8, -9.5), 9.6, 10.3, 0, -1)
    wall(box(-22.2, -16.8, -14.5, -10), 9.6, 8.2)
    plane([(-29.6, -9.2), (-24.6, -3.8), (-24.6, 11), (-29.6, 11)], 8.3, 10.1, 1, 0)
    plane(box(-24.6, -9.8, 8.1, 11), 8.2, 9, 0, -1)
    plane([(-3, -9.2), (-3, 9.6), (-9.8, 9.6), (-9.8, -3.8)], 8.3, 10.8, -1, 0)
    plane(box(-3, 1.4, -9.2, 9.6), 9, 10.8, 1, 0)
    plane([(10.9, -2.8), (15.6, -9.2), (17.3, 24.3), (13.2, 24.3)], 8.9, 10.9, -1, .06)
    plane([(15.6, -9.2), (21, -9.2), (22.3, 24.3), (17.3, 24.3)], 9, 10.9, 1, -.04)
    plane([(24, -16.6), (24, -2.2), (15.8, -2.2), (15.6, -9.2)], 7.8, 10.8, 1, 0)
    plane([(13.3, 24.3), (18, 24.3), (18.2, 36.3), (13.6, 36.3)], 7.4, 8.7, -1, 0)
    plane([(18, 24.3), (23, 24.3), (23, 36.3), (18.2, 36.3)], 7.4, 8.7, 1, 0)
    # the clock's bell gable
    wall(box(-9.8, -8.8, .9, 3.3), 9.5, 8.2)
    wall(box(-9.7, -8.9, 1.2, 1.7), 11.3, 9.5)
    wall(box(-9.7, -8.9, 2.5, 3), 11.3, 9.5)
    p.append(h.part(s.ring(box(-10, -8.6, .9, 3.3)), 11.3, 12.2, .8, 'pyramidal'))
    out = [(-29.4, -14.4), (0, -14.9), (23.6, -16.1), (23.4, -2.6), (20.7, -2.6), (21.8, 24), (22.6, 24), (22.6, 36), (14, 36), (13.6, 24),
           (11.3, -3.2), (1, -3.2), (1, 9.3), (-6.4, 9.3), (-6.4, 10.9), (-29.3, 10.9)]
    return {'o': [s.ring(out), s.ring(box(-25, -9.4, -4.3, 8.5))], 'p': p, 'v': 322,
            'g': ['.....#.....',
                  '....###....',
                  '....#.#....',
                  '....###....',
                  '###########',
                  '#.#.###.#.#',
                  '#.#.###.#.#',
                  '###########',
                  '#...#.#...#',
                  '#...#.#...#',
                  '#...#.#...#']}
