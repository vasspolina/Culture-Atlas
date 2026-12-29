"""The Fralin Museum of Art, University of Virginia, 155 Rugby Road, Charlottesville: the Thomas H. Bayly Memorial Building (name cut over
its door).

One tall brick block with a deep pedimented porch in the middle of its front; behind, the roof opens in a U around a lower slope, and two
low rooms stand against the back.

Measured, from the USGS laser scan of 2015 (VA_ChesapeakeBaySouth_2015), in metres above the brick terrace at the foot of the front wall:
every wall line and roof below: main cornice 11.05, brick attic 12.75, ridges 15.55, porch cornice 11.1 and gable 13.05, porch floor 0.8,
back rooms 4.15 and 5.9 (parapet 6.8). The terrace itself stands 1.4 above the paved court in front, and the hillside rises behind; both
are left out. OpenStreetMap's outline (way 44528133) agrees with the scan within about 0.5 m.
Taken from two straight-on photographs: the porch's corner piers, columns, arches and their heights.
Left out: the dentils, roundels, windows, banners, railings, the sculpture and the garden steps.
Seen: the front from three sides; the back only in the scan and from the air.

`along` runs north-east (bearing 25.7), `out` runs south-east, to Rugby Road; 0, 0 is 38.038278, -78.50303.
"""


def draw(h):
    b = 25.7
    s = h.site(b, 38.038278, -78.50303)
    part, box = h.part, s.box
    c = -1.15                      # the middle of the front
    mid = part(box(c - 6.2, c + 6.2, -11.1, -4.4), 0, 12.75, 1.75, 'skillion')
    top = part(box(c - 6.2, c + 6.2, -4.4, .5), 0, 15.55, 2.8, 'skillion')
    mid[5] = top[5] = b - 90
    p = [
        # The brick block to its cornice, the attic set back above it, the hipped front range and the two hipped arms behind.
        part(box(-17.2, 14.9, -10.7, 6.4), 0, 11.05),
        part(box(-16.9, 14.6, -4.4, 5.8), 11.05, 15.55, 2.8, 'hipped'),
        part(box(-16.9, -7.2, -10, 5.8), 11.05, 15.55, 2.8, 'hipped'),
        part(box(4.9, 14.6, -10, 5.8), 11.05, 15.55, 2.8, 'hipped'),
        mid, top,
        # The low rooms at the back.
        part(box(-16.2, -7.2, -15.2, -10.7), 0, 4.15),
        part(box(-7.2, 4.6, -15.3, -10.7), 0, 5.9), part(box(-7.2, 4.6, -15.3, -14.8), 5.9, 6.8),
    ]
    # The porch: steps on three sides, floor, corner piers, two columns, walls over arches, gable.
    for d, z in ((1.3, .25), (.85, .5), (.4, .8)):
        p.append(part(box(c - 4.9 - d, c + 4.9 + d, 6.4, 10.9 + d), 0, z))
    x, y, r = 4.6, 10.9, 1.55       # half its width, its front, the arches' half width
    for k in (-1, 1):
        a = sorted
        def bx(u, v, o0, o1):
            u, v = a((c + k * u, c + k * v))
            return box(u, v, o0, o1)
        p += [part(bx(x - .95, x, y - .95, y), .8, 9.1), part(bx(x - .95, x, 6.4, 6.9), .8, 9.1),
              part(s.circle(c + k * 1.87, y - .5, .32, 14), .8, 5.9),
              part(bx(r, x - .95, y - .85, y - .1), 5.9, 9.1)]
        q = (6.9 + y - .95) / 2     # the side arch
        for z0, z1, w in ((6.4, 7.2, 1.45), (7.2, 7.7, 1.1), (7.7, 8.1, .6)):
            p.append(part(bx(w * r / 1.55, r, y - .85, y - .1), z0, z1))
            p.append(part(bx(x - .85, x - .1, 6.9, q - w), z0, z1))
            p.append(part(bx(x - .85, x - .1, q + w, y - .95), z0, z1))
        p.append(part(bx(x - .85, x - .1, 6.9, y - .95), 8.1, 9.1))
    p.append(part(box(c - r, c + r, y - .85, y - .1), 8.1, 9.1))
    p.append(part(box(c - x, c + x, 6.4, y), 9.1, 10.5))
    g = part(box(c - 5.4, c + 5.4, 5.8, 11.6), 10.5, 13.05, 1.95, 'gabled')
    g[6] = 1
    p.append(g)
    outline = s.ring([(-17.2, 6.4), (-17.2, -10.7), (-16.2, -10.7), (-16.2, -15.2), (4.6, -15.2), (4.6, -10.7), (14.9, -10.7), (14.9, 6.4),
                      (5.05, 6.4), (5.05, 12.2), (-7.35, 12.2), (-7.35, 6.4)])
    # The front: a gable over an arch between columns, a plain wall to each side.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '###########',
            '####...####',
            '###.....###',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '..#######..']
    return {'o': [outline], 'p': p, 'v': 325, 'g': mark}
