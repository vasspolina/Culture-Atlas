"""Eastern Southland Gallery, 14 Hokonui Drive, Gore, New Zealand: the brick Carnegie library of 1909 (the year stands over
its door), designed by the Invercargill architect E. R. Wilson, a gallery since 1984, with the wing added in 2002-03 for the
John Money and Ralph Hotere collections (esgallery.co.nz). The old library has a rounded entrance front on the north with a
gabled porch on two columns, a round east end, and a low hipped roof behind a parapet. The flat-roofed wing lies south of
it: a brick block on the street, a curved link beside the old wall, and a long tapering hall behind. The town's present
library, which touches the wing on the north-east, is a separate building and is left out.

Sources: the gallery's own photographs (the porch from the north, the street side from the west, and one of 1909 with the
builders); a photograph by Signal; OpenStreetMap way 749738223 for the old library's outline, moved 1 m west to fit;
Esri World Imagery; the open 1 m lidar surface of Southland, 2020-2023 (LINZ).

Measured from the lidar, above the ground around it: main roof ridge 7.9 m, its foot 5.8, parapets 6.8, the raised piece
behind the porch 7.5, the street block 6.2 with a parapet to 7.1, the hall 5.4, and the wing's edges (to about 1 m).
Estimates: the porch's depth and column size, and the exact east end of the wing, where it meets the library.

`along` runs east and `out` runs south, from the point -46.098, 168.946.
"""

# The old library, clockwise from its south-west corner.
OLD = [(-5.1, 9.5), (-7.5, -4.2), (-7.4, -5.1), (-7.0, -6.0), (-5.9, -6.9), (-4.9, -7.3), (0.6, -8.2), (2.1, -7.7), (2.7, -6.7),
       (5.1, -7.1), (5.4, -5.0), (8.1, -5.2), (10.6, -4.2), (11.8, -1.4), (11.9, 2.1), (10.6, 3.8), (9.2, 4.7), (7.5, 5.0), (7.8, 7.2)]


def inset(pts, t):
    """The same ring moved inwards by t."""
    import math
    n, out = len(pts), []
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = pts[i - 1], pts[i], pts[(i + 1) % n]
        d1, d2 = math.hypot(bx - ax, by - ay), math.hypot(cx - bx, cy - by)
        n1, n2 = (-(by - ay) / d1, (bx - ax) / d1), (-(cy - by) / d2, (cx - bx) / d2)
        k = t / (1 + n1[0] * n2[0] + n1[1] * n2[1])
        out.append((bx + (n1[0] + n2[0]) * k, by + (n1[1] + n2[1]) * k))
    return out


def draw(h):
    s = h.site(90, -46.098, 168.946)
    part = h.part
    p = []

    def rim(pts, t, lo, hi):
        q = inset(pts, t)
        p.append(part(s.ring(pts + [pts[0], q[0]] + q[:0:-1] + [q[0]]), lo, hi))

    # The old library: walls, parapet, hipped roof over the main room.
    p.append(part(s.ring(OLD), 0, 5.8))
    rim(OLD, 0.45, 5.8, 6.8)
    p.append(part(s.ring([(-5.0, 7.9), (-6.6, -1.6), (6.8, -4.0), (9.6, -2.8), (10.9, -0.6), (10.9, 1.5), (9.6, 3.2), (6.8, 4.2),
                          (6.8, 5.9)]), 5.8, 7.9, 2.1, 'hipped'))
    # The entrance: the raised piece over the door, the gabled porch and its two columns.
    p.append(part(s.ring([(-4.2, -5.9), (-4.5, -7.4), (-0.4, -8.0), (-0.1, -6.5)]), 5.8, 7.5))
    p.append(part(s.ring([(-4.2, -7.3), (-4.5, -9.0), (-0.7, -9.6), (-0.4, -7.9)]), 5.0, 7.1, 1.2, 'gabled'))
    p[-1][6] = 1    # the gable faces the front, across the porch's long side
    for a, o in ((-4.0, -8.6), (-1.2, -9.05)):
        p.append(part(s.circle(a, o, 0.32, 12), 0, 5.0))
    # The wing: the hall, the curved link, the street block with its parapet.
    p.append(part(s.ring([(-0.6, 9.0), (7.8, 7.4), (15.8, 6.4), (30.6, 14.6), (29.2, 18.7), (3.2, 23.2)]), 0, 5.4))
    p.append(part(s.ring([(-0.6, 9.0), (-4.2, 9.5), (-4.9, 10.3), (-5.0, 11.2), (-4.7, 12.2), (-4.2, 12.9), (0.4, 12.2)]), 0, 6.3))
    block = [(-1.9, 23.8), (-4.0, 12.9), (1.4, 12.0), (3.3, 22.9)]
    p.append(part(s.ring(block), 0, 6.1))
    rim(block, 0.35, 6.1, 7.0)
    return {
        'o': [s.ring(OLD[:-1] + [(7.8, 7.3), (15.8, 6.4), (30.6, 14.6), (29.2, 18.7), (3.3, 22.9), (-1.9, 23.8), (-4.0, 12.9), (-5.0, 11.2)])],
        'p': p,
        'v': 160,   # looking south-south-east at the porch
        'g': [
            '....###....',
            '...#####...',
            '..#######..',
            '###########',
            '.#########.',
            '.#.#...#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.###.#.###.',
            '.###.#.###.',
        ],
    }
