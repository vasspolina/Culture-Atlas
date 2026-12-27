"""Goodman Gallery, 163 Jan Smuts Avenue, Parkwood, Johannesburg: a white two-storey building of three wings meeting in a
star, on the point between Jan Smuts Avenue and Chester Road, where Linda Givon relaunched the gallery in 1997 (Ocula).
No architect was found in a source.

Seen: a Flickr photograph of a wing's end at dusk (a rounded bay with windows on two floors under a deep roof that rises
to a point over it, lower glazed sides and a steel pergola) and two of Esri's satellite views, from which the roof was
traced: three folded wings, each with a ridge running out from the middle, a lens-shaped volume at the entrance on the
west, and pergolas over low strips in the angles toward both streets. OpenStreetMap's outline (way 407944661) follows
the walls loosely.

Measured: the roof plan. Estimated: the walls, set back 1.5 to 2 m under the roof; the soffit (7 m) and the ridges (9 m),
from the two floors and the windows in the photograph; the lens (6.4 m) and the pergolas (3.4 m).

`along` runs east, `out` runs south; the origin is the record's pin.
"""

import math

# The roof's corners in metres (east, south), from the satellite view.
MID = (3.0, -1.6)
V_N, V_SE, V_SW = (0.8, -8.6), (9.7, 1.9), (-4.4, 4.7)          # the three valleys, where the wings meet
NE = [(17.6, -18.1), (19.2, -16.1), (21.3, -13.5), (17.7, -4.9)]     # tip, ridge end, tip, shoulder
W = [(-9.9, 4.7), (-18.8, 0.0), (-18.6, -2.9), (-18.6, -6.1), (-8.3, -9.2)]
S = [(9.1, 10.9), (4.6, 20.5), (1.4, 20.4), (-1.8, 20.2), (-4.7, 10.4)]


def draw(h):
    s = h.site(90)
    part = h.part
    p = []

    def half(ring, end, side):
        """Half a wing's roof: highest on the ridge from the middle to `end`, falling to the given side (1 right, -1 left)."""
        b = math.degrees(math.atan2(end[0] - MID[0], -(end[1] - MID[1])))
        p.append([[s.ring(ring)], 7.0, 9.0, 1.7, 'skillion', round((b + 90 * side) % 360, 1), 0])

    half([MID, V_N, NE[0], NE[1]], NE[1], -1)
    half([MID, NE[1], NE[2], NE[3], V_SE], NE[1], 1)
    half([MID, V_SW, W[0], W[1], W[2]], W[2], -1)
    half([MID, W[2], W[3], W[4], V_N], W[2], 1)
    half([MID, V_SE, S[0], S[1], S[2]], S[2], -1)
    half([MID, S[2], S[3], S[4], V_SW], S[2], 1)

    # The walls of each wing under it, ending in a rounded bay.
    for end, width, back in ((NE[1], 4.6, 6.0), (W[2], 4.4, 6.0), (S[2], 4.6, 6.0)):
        dx, dy = end[0] - MID[0], end[1] - MID[1]
        n = math.hypot(dx, dy)
        ux, uy = dx / n, dy / n
        vx, vy = -uy, ux
        far = n - 6.2
        at = lambda a, o: (MID[0] + ux * a + vx * o, MID[1] + uy * a + vy * o)
        p.append(part(s.ring([at(-2.0, -width), at(far - 1.5, -width), at(far - 1.5, width), at(-2.0, width)]), 0, 7.0))
        bay = [at(far - 1.5, -3.7)] + [at(far + 1.0 + 3.7 * math.cos(math.radians(t)), 3.7 * math.sin(math.radians(t)))
                                        for t in range(-90, 91, 12)] + [at(far - 1.5, 3.7)]
        p.append(part(s.ring(bay), 0, 7.0))

    # The entrance on the west: the lens between two wings, and the long wall leading to it.
    c, u, v = (-8.0, 8.4), (0.76, -0.65), (0.65, 0.76)
    lens = []
    for i in range(12):
        t = -1 + 2 * i / 12
        lens.append((t * 4.7, -1.9 * (1 - t * t)))
    for i in range(12):
        t = 1 - 2 * i / 12
        lens.append((t * 4.7, 1.9 * (1 - t * t)))
    p.append(part(s.ring([(c[0] + a * u[0] + b * v[0], c[1] + a * u[1] + b * v[1]) for a, b in lens]), 0, 6.4))
    p.append(part(s.ring([(-26.0, 10.2), (-11.6, 11.0), (-11.6, 11.4), (-26.0, 10.6)]), 0, 2.6))

    # The low strips and pergolas in the angles toward Chester Road and Jan Smuts Avenue.
    p.append(part(s.ring([(-8.2, -11.0), (6.2, -15.6), (6.6, -14.2), (-7.6, -9.4)]), 0, 3.4))
    p.append(part(s.ring([(16.4, -3.2), (17.4, -1.4), (11.4, 11.2), (9.8, 10.0)]), 0, 3.4))
    for a, b in (((-5.2, -10.2), (-4.6, -8.9)), ((-2.6, -11.0), (-2.0, -8.8)), ((-0.4, -12.0), (0.9, -8.6)), ((2.2, -12.8), (2.9, -10.4)),
                 ((14.6, 1.0), (12.2, -0.4)), ((13.2, 4.0), (9.8, 2.2)), ((12.0, 6.4), (9.6, 5.0)), ((11.0, 8.6), (9.4, 7.6))):
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = math.hypot(dx, dy)
        ox, oy = -dy / n * 0.12, dx / n * 0.12
        p.append(part(s.ring([(a[0] - ox, a[1] - oy), (b[0] - ox, b[1] - oy), (b[0] + ox, b[1] + oy), (a[0] + ox, a[1] + oy)]), 3.1, 3.4))

    # The mark: the three wings from above.
    mark = ['.......##..',
            '......####.',
            '......####.',
            '####.####..',
            '#########..',
            '########...',
            '..######...',
            '....####...',
            '....####...',
            '....####...',
            '.....##....']
    outline = s.ring([V_N, NE[0], NE[1], NE[2], NE[3], V_SE, S[0], S[1], S[3], S[4], V_SW, W[0], W[1], W[3], W[4]])
    # From the crossing on the north-east, at the point of the wing over Jan Smuts Avenue.
    return {'o': [outline], 'p': p, 'v': 215, 'g': mark}
