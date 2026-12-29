"""The Museum of African Art, Belgrade: a low concrete pavilion by Slobodan Ilić, opened in 1977 round an older studio, with
a glazed upper storey and a ribbed metal shell of a roof added over it later.

The painted ground-floor walls step forward of the glass; the roof bulges out over it and rounds down at the ends; a
white porch with curved cheeks stands in front of the east end, lettered with the name.

Measured: the outline from OpenStreetMap; the edge of the roof from Esri's aerial picture, which is soft and partly under
trees. Seen in photographs: the front and porch from two sides (beotura.rs, n1info.rs, the museum's own site), and the inside of the shell with
its ribs meeting at a skylight (dwp-balkan.org).
Estimated: every height, from the porch and doors in the photographs; the porch's place and depth, from the photographs
and a reddish patch in the aerial picture; the low roof at the north-west. The back is known from above only.

`along` runs with the front from west to east; `out` runs south, towards the street. The origin is the pin.
"""


def draw(h):
    s = h.site(101.8, 44.789054, 20.434974)
    part = h.part
    ground = [(-7.3, -32.3), (-7.2, -19.1), (-13.2, -11.9), (-13.2, 3.7), (20.8, 3.7), (20.8, -34.4), (25.4, -34.4), (25.4, -40.1), (13.9, -40.1), (13.9, -32.4)]
    shell = [(-7.6, -3.0), (-7.4, -6.0), (-3.6, -12.0), (0.0, -15.6), (4.6, -20.0), (8.0, -22.8), (11.0, -23.2), (15.6, -20.6), (18.9, -17.0), (20.2, -12.5),
             (20.4, -2.5), (19.4, 0.2), (17.0, 1.2), (4.0, 0.6), (-5.5, -0.8)]
    r0, r1 = (2.5, -8.0), (12.5, -9.5)    # the crown of the shell is a short line, not a point

    def inset(f):
        out = []
        for a, o in shell:
            dx, dy = r1[0] - r0[0], r1[1] - r0[1]
            t = min(1, max(0, ((a - r0[0]) * dx + (o - r0[1]) * dy) / (dx * dx + dy * dy)))
            ca, co = r0[0] + t * dx, r0[1] + t * dy
            out.append((ca + (a - ca) * f, co + (o - co) * f))
        return s.ring(out)

    p = [
        # The concrete ground floor, and the higher flat part at the north-west.
        part(s.ring(ground), 0, 3.3),
        part(s.box(-7.0, 0.5, -31.5, -17.0), 3.3, 5.0),
        # The glazed storey, set back.
        part(inset(0.9), 3.3, 5.8),
        # At the ends the shell comes down over the glass.
        part(s.ring([(17.6, 0.6), (19.2, -0.1), (20.1, -2.6), (19.9, -12.4), (18.7, -16.7), (17.6, -18.0)]), 3.3, 5.6),
        part(s.ring([(-7.2, -3.0), (-7.0, -5.9), (-4.8, -9.2), (-4.8, -1.0), (-5.4, -1.1)]), 3.3, 5.6),
    ]
    # The shell: steep at the edge, nearly flat on top.
    n = 8
    for i in range(n):
        lo, hi = i / n, (i + 1) / n
        p.append(part(inset((1 - ((lo + hi) / 2) ** 2.2) ** (1 / 2.2)), round(5.6 + 4.4 * lo, 2), round(5.6 + 4.4 * hi, 2)))
    p += [
        # The skylight where the ribs meet.
        part(s.box(6.0, 9.0, -10.4, -7.6), 10.0, 10.5),
        # The porch: two cheeks that spread at the foot and the top, the glass between, the lettered beam.
        part(s.box(12.6, 13.1, 3.7, 9.0), 0, 2.8),
        part(s.box(18.3, 18.8, 3.7, 9.0), 0, 2.8),
        part(s.box(12.2, 13.1, 3.7, 9.6), 0, 0.5),
        part(s.box(18.3, 19.2, 3.7, 9.6), 0, 0.5),
        part(s.box(13.1, 18.3, 3.7, 8.2), 0, 2.8),
        part(s.box(12.1, 19.3, 3.7, 9.8), 2.8, 3.5),
    ]
    # Its mark: the ribbed shell over the glass, and the porch.
    mark = ['..#######..',
            '.#########.',
            '##.#.#.#.##',
            '#.#.#.#.#.#',
            '###########',
            '.#..#..#..#',
            '.##########',
            '######...##',
            '#####.....#',
            '######...##',
            '#####.....#']
    # From the forecourt, looking north and a little west.
    return {'o': [s.ring(ground)], 'p': p, 'v': 350, 'g': mark}
