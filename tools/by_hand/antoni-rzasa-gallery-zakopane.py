"""Antoni Rzasa Gallery, ul. Bogdanskiego 16A, Zakopane: the house and gallery the sculptor built for his work.

A steep gabled house runs back from the entrance; against its west side stands the gallery hall under a shallow roof.
At the front the steep roof runs on down past the hall to the top of the door.
Sources: Poland's open lidar surface (0.5 m cells), the OpenStreetMap outline, and photographs of the entrance front and
the west side (mojeurlopy.pl, wesolowski.co and tatry-przewodnik.com.pl by way of an image search; odtur.pl).
Measured, from the ground at the door: ridge 11.4 m, both slopes of the house, the hall's roof (6.1 to 8.2 m), the roof
edges, the low flat part at the back (5 m).
Estimated: how far the walls stand behind the roof edges (mapped outline and photographs), and the roof over the door.
The back was not seen in a photograph, only from above. Ground to the west is about a metre higher. The chimney,
windows, timber stacks and sculpture are left out.

`along` runs across the front towards the east-north-east (bearing 67.7), `out` towards the back.
"""

E, W, N = 67.7, 247.7, 337.7


def draw(h):
    s = h.site(67.7, 49.284088, 19.93839)
    p = []

    def slope(a0, a1, o0, o1, base, low, high, down):
        q = h.part(s.box(a0, a1, o0, o1), base, high, high - low, 'skillion')
        q[5] = down
        p.append(q)

    def eave(a0, a1, o0, o1, z0, z1, n):
        """A thin overhanging roof from height z0 at a0 to z1 at a1, in n pieces."""
        for i in range(n):
            b0, b1 = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n
            y0, y1 = z0 + (z1 - z0) * i / n, z0 + (z1 - z0) * (i + 1) / n
            slope(b0, b1, o0, o1, min(y0, y1) - .3, min(y0, y1), max(y0, y1), W if y1 > y0 else E)

    R, TOP, J = 3.05, 11.45, .6        # ridge line, its height, where the hall's roof meets the steep one
    FRONT, BACK = -5.0, 8.0

    # the steep house
    slope(J, R, FRONT, BACK, 0, 8.2, TOP, W)
    slope(R, 6.8, FRONT, BACK, 0, 5.55, TOP, E)
    eave(6.8, 7.6, FRONT, BACK, 5.55, 4.3, 2)
    for o0, o1 in ((-6.6, FRONT), (BACK, 8.4)):
        eave(J, R, o0, o1, 8.2, TOP, 5)
        eave(R, 7.6, o0, o1, TOP, 4.3, 9)
    # its roof running down in front of the hall
    eave(-2.6, J, -6.6, -5.5, 2.7, 8.2, 8)

    # the gallery hall
    slope(-5.3, J, FRONT, 7.2, 0, 6.3, 8.15, W)
    eave(-6.0, -5.3, FRONT, 7.35, 6.1, 6.3, 1)
    eave(-6.0, J, -5.5, FRONT, 6.1, 8.15, 2)
    p.append(h.part(s.box(-5.7, -.7, 7.2, 9.6), 0, 5.0))

    # the entrance: a small roof on a brick pier and a stone wall
    slope(-5.8, -2.4, -6.5, FRONT, 2.6, 2.75, 3.7, N)
    p.append(h.part(s.box(-5.6, -5.1, -6.2, FRONT), 0, 2.6))
    p.append(h.part(s.box(-2.5, -2.0, -6.2, FRONT), 0, 2.6))

    outline = [(-6.0, -6.5), (7.6, -6.6), (7.6, 8.4), (-.7, 8.4), (-.7, 9.6), (-5.7, 9.6), (-5.7, 7.35), (-6.0, 7.35)]
    return {
        'o': [s.ring(outline)],
        'p': p,
        'v': 130,
        'g': ['...#.......',
              '..###......',
              '..###......',
              '.##.#######',
              '.##.#######',
              '###.#######',
              '######.....',
              '#########.#',
              '#.#.##...##',
              '#.#.##...##',
              '######...##'],
    }
