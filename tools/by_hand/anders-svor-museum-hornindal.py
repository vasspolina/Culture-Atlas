"""Anders Svor Museum, Grodas, Hornindal: a white hall with a temple-like gable front towards the road, opened in 1953 and enlarged in 1992
(two low side wings; which parts are of 1992 was not read in a source).

Plan: OpenStreetMap, which agrees with the national lidar. Measured (lidar, above the ground at the front, 55.7 m above sea): hall eaves 6 m,
ridge 9.7; north-east wing roof 3.8 to 5.8; south-west wing 4.3 to 5.6. Photographs show the front and both long sides.
Estimated from photographs: the front steps (1.3 m high, 4.6 m wide, 2.5 m deep). Left out: the small glass lean-to in the corner before the
south-west wing, the ridge skylight, the pilasters, and the sculptures around the building.

`along` runs south-east (bearing 133.4) from the front into the building, `out` south-west.
"""
import math

B = 133.4


def draw(h):
    s = h.site(B, 61.96539, 6.52397)
    p = []

    def wall(ring, top):
        p.append(h.part(s.ring(ring), 0, top))

    def plane(ring, low, high, a, o):
        """A roof slope from `low` up to `high`, falling towards (a, o)."""
        q = h.part(s.ring(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)

    def box(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]
    wall(box(-18.2, 6.1, 25.25, 35.6), 6)
    plane(box(-18.2, 6.1, 25.25, 30.4), 6, 9.7, 0, -1)
    plane(box(-18.2, 6.1, 30.4, 35.6), 6, 9.7, 0, 1)
    ne = [(-10, 21), (3.2, 22.9), (3.2, 25.25), (-10, 25.25)]
    wall(ne, 3.8)
    plane(ne, 3.8, 5.8, 0, -1)
    wall(box(-2.6, 3.2, 35.6, 40.7), 4.3)
    plane(box(-2.6, 3.2, 35.6, 40.7), 4.3, 5.6, 0, 1)
    for i in range(4):
        wall(box(-20.7 + i * .45, -18.2, 28.1, 32.7), round(1.3 * (i + 1) / 4, 2))
    o = [(-18.2, 25.25), (-10, 25.25), (-10, 21), (3.2, 22.9), (3.2, 25.25), (6.1, 25.25), (6.1, 35.6), (3.2, 35.6), (3.2, 40.7), (-2.6, 40.7),
         (-2.6, 35.6), (-18.2, 35.6), (-18.2, 32.7), (-20.7, 32.7), (-20.7, 28.1), (-18.2, 28.1)]
    return {'o': [s.ring(o)], 'p': p, 'v': 155,
            'g': ['.....#.....',
                  '...#####...',
                  '..###.###..',
                  '###########',
                  '.#.#.#.#.#.',
                  '.#.#####.#.',
                  '.#.#.#.#.#.',
                  '.#.#.#.#.#.',
                  '###########',
                  '...#####...']}
