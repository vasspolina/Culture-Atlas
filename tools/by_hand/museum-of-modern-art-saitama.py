"""The Museum of Modern Art, Saitama, in Kita-Urawa Park (Kisho Kurokawa, 1978 to 1982, says the architect's own site).

A three-storey block of one height, and a lattice of concrete columns and beams that carries on its shape past a waving glass
wall to a sharp corner in the north-east, where the two lattice walls stop short of each other and leave a slit. Overhead
the lattice is open to the sky. On the north front a rounded bay stands in a recess behind the same frame; on the east a
narrow cleft with an outdoor stair parts the lattice from a plain block.
Plan and height: the PLATEAU city model (Saitama, 2025), which names the building and maps the waving wall and the lattice:
13.9 m for all of it, 4.7 m for the small west annexe. The roof, the bay and the beams overhead are read off the aerial of the Geospatial
Information Authority. Off photographs: the count of columns on the east side, the beams at 4.4, 9.3 and 13.9 m, the tall
openings beside the corner. Estimated: the columns on the north side of the lattice (spaced as on the east), the stair.
Left out: the thin bars between the beams, the sculptures (one hangs out of the north wall), the sunken court and its gate.
`along` runs east (bearing 86) from the pin, `out` runs south.
"""
import math


def draw(h):
    s = h.site(86, 35.869611, 139.642917)
    p = []
    T = 13.9

    def add(ring, base, top):
        p.append(h.part(ring, base, top))

    def bar(a, b, w, base, top):
        """A beam from a to b, w wide."""
        n = math.hypot(b[0] - a[0], b[1] - a[1])
        x, y = -(b[1] - a[1]) / n * w / 2, (b[0] - a[0]) / n * w / 2
        add(s.ring([(a[0] + x, a[1] + y), (b[0] + x, b[1] + y), (b[0] - x, b[1] - y), (a[0] - x, a[1] - y)]), base, top)

    wave = [(24, -17.6), (25.1, -16.6), (27.4, -16.1), (28.8, -15.4), (29.8, -14.3), (32.1, -13.1), (34.4, -12.5), (36.3, -11.3), (37.5, -9.9), (39.3, -8.3),
            (41.2, -7.8), (43.2, -6.5), (45, -4.5), (47.1, -2.9), (48, -2.5)]
    # The block, cut by the recess on the north and by the cleft on the east.
    add(s.ring([(-22.6, -15.7), (-7.9, -15.9), (-7.9, -11.5), (9.8, -11.5), (9.8, -16.1), (15.3, -16.2)] + wave +
               [(48, -.9), (24, -.9), (24, 2.7), (48, 2.7), (48.2, 16.9), (7.3, 17.4), (7.4, 19.8), (-4.4, 19.9), (-4.6, 17.5), (-22.2, 17.8)]), 0, T)
    add(s.ring([(-3.6, -11.5)] + [(1 + 5 * math.cos(math.radians(d)), -9.4 + 5 * math.sin(math.radians(d))) for d in range(205, 336, 13)] + [(5.6, -11.5)]), 0, T)
    add(s.box(-4.6, 5.2, -1.6, 8.6), T, 14.7)
    add(s.box(-27, -22.5, -6.3, 6.7), 0, 4.7)
    # The stair in the cleft.
    for k in range(5):
        add(s.box(24, 47.4 - 2.4 * k, -.9, 2.7), k, k + 1)
    # The frame across the recess.
    for a in (-7.9, -3.8, .5, 4.8, 9):
        add(s.box(a, a + .8, -16, -15.2), 0, T)
    for z in (4.4, 9.3, T):
        add(s.box(-7.9, 9.8, -16, -15.2), z - .8, z)
    # The lattice: the north wall, the east wall.
    n0, n1, e0, e1 = (24.4, -17.4), (51.6, -21.8), (52.7, -20.6), (48, -3.2)
    on = lambda a, b, t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    for a, b, m in ((n1, n0, 6), (e0, e1, 4)):
        for k in range(m if m == 6 else m + 1):
            x, y = on(a, b, k / m)
            add(s.box(x - .55, x + .55, y - .55, y + .55), 0, T)
        bar(on(a, b, 1 / m), b, .8, 3.6, 4.4)
        bar(a, b, .8, 8.5, 9.3)
        bar(a, b, .8, T - .9, T)
    # Overhead: beams from the north wall to the glass, and across them from the east wall.
    for t, to in ((5 / 6, (29.4, -14.6)), (4 / 6, (33.4, -12.8)), (3 / 6, (37.9, -9.5)), (2 / 6, (42.4, -7.1)), (1 / 6, (46.9, -3))):
        bar(on(n0, n1, 1 - t), to, .7, T - .9, T)
    for t, to in ((.25, (28.6, -15.6)), (.5, (36.6, -11)), (.75, (43, -6.6))):
        bar(on(e0, e1, t), to, .7, T - .9, T)
    x, y = 46, -12.5   # the round column under the open roof
    add(s.circle(x, y, .6, 12), 0, T - .9)
    o = [(-22.6, -15.7), (15.3, -16.2), (24, -17.6), (52, -22.3), (53.3, -20.7), (48.4, -2.5), (48.2, 16.9), (7.3, 17.4), (7.4, 19.8), (-4.4, 19.9), (-4.6, 17.5),
         (-22.2, 17.8), (-22.4, 6.7), (-27, 6.7), (-27, -6.3), (-22.5, -6.3)]
    # The corner of the lattice and its slit.
    mark = ['....#.#....',
            '..###.###..',
            '###.#.#.###',
            '#.###.###.#',
            '###.#.#.###',
            '#.###.###.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [s.ring(o)], 'p': p, 'v': 230, 'g': mark}
