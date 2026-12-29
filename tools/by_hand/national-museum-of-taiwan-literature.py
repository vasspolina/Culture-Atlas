"""National Museum of Taiwan Literature, Tainan: the former Tainan Prefectural Hall of 1916, on the park roundabout.

A V-shaped hall of brick and pale stone by Moriyama Matsunosuke: a tall middle pavilion under a curved mansard roof faces
the roundabout, with a porch of paired columns; a round domed turret stands on each side of it, and two long wings run
back from the turrets under slate and tile roofs. The space between the wings is filled by the museum's later building,
flat-roofed, with a curved front on the garden behind.

The architect and the year are from Tainan's tourism site. The plan is OpenStreetMap's outline, with the roofs read from
an Esri satellite picture. Photographs seen: the front from the ground and from the air; the wings' street sides at an
angle; the back only from above.
No height is published. The front was scaled from the mapped porch (7.9 m wide): cornice of the pavilion 16 m, its roof
22 m, porch 8.8 m, turrets 14.8 m to the cornice and 18.8 m to the dome, wings 12.7 m to the cornice and about 17 m to
the ridge. The later building's height (11.5 m) and the wings' ends are estimates.
`along` runs north-west with the front (313.5 degrees), `out` north-east to the roundabout.
"""


def draw(h):
    s = h.site(313.5, 22.992, 120.2046)
    part, box, ring = h.part, s.box, s.ring
    c = 0.35                                   # the middle of the front

    def slab(start, u, inward, s0, s1, t0, t1):
        """A box in a wing's own directions: s along the wing, t in from its street front."""
        return ring([(start[0] + a * u[0] + b * inward[0], start[1] + a * u[1] + b * inward[1])
                     for a, b in ((s0, t0), (s1, t0), (s1, t1), (s0, t1))])

    # The later building between the wings.
    p = [part(ring([(-25.4, -68.6), (-11.4, -50.3), (-6.5, -52.3), (0.5, -53.1), (4.5, -51.6), (11.0, -54.1), (10.3, -55.9),
                    (22.1, -60.3), (31.5, -49.4), (13.0, -17.0), (-9.0, -14.0), (-40.0, -57.5)]), 0, 11.5)]
    # The wings: walls, a steep slate slope in three steps, then the low tiled roof.
    wings = (((-19.3, -3.5), (-0.624, -0.781), (0.781, -0.624), 55.3, 17.0),
             ((23.5, -9.2), (0.504, -0.864), (-0.864, -0.504), 34.1, 15.0))
    for start, u, inward, long, deep in wings:
        p.append(part(slab(start, u, inward, 0, long, 0, deep), 0, 12.7))
        for k in range(3):
            d = 0.9 + 0.6 * k
            p.append(part(slab(start, u, inward, d, long - d, d, deep - d), 12.7 + k, 13.7 + k))
        p.append(part(slab(start, u, inward, 2.4, long - 2.4, 2.4, deep - 2.4), 15.7, 17.2, 1.5, 'hipped'))
    # The pavilions that close the wings on the street.
    p += [part(slab(*wings[0][:3], 34.0, 46.6, -2.4, 4.0), 0, 13.9), part(slab(*wings[1][:3], 27.0, 34.1, -0.9, 4.0), 0, 13.9)]
    # The front ranges between the turrets and the middle.
    for a0, a1 in ((-17.0, -6.0), (7.0, 21.0)):
        p.append(part(box(a0, a1, -16.0, -3.0), 0, 12.7))
        for k in range(3):
            d = 0.9 + 0.6 * k
            p.append(part(box(a0, a1, -16.0, -3.0 - d), 12.7 + k, 13.7 + k))
    # The middle pavilion, its mansard roof and flat crown.
    p += [part(box(c - 7.4, c + 7.4, -15.6, -2.2), 0, 16.0),
          part(box(c - 7.0, c + 7.0, -15.2, -2.6), 16.0, 21.4, 5.4, 'mansard'),
          part(box(c - 4.9, c + 4.9, -13.2, -4.6), 21.4, 22.0)]
    # The bay over the porch, with its pediment.
    p += [part(box(c - 3.3, c + 3.3, -3.0, -1.2), 0, 16.0), part(box(c - 3.5, c + 3.5, -9.0, -1.0), 16.0, 18.0, 2.0, 'gabled')]
    # The porch.
    p += [part(box(c - 4.0, c + 4.0, -1.2, 3.4), 6.4, 7.9), part(box(c - 3.9, c + 3.9, 2.9, 3.3), 7.9, 8.8),
          part(box(c - 3.9, c - 3.5, -1.2, 2.9), 7.9, 8.8), part(box(c + 3.5, c + 3.9, -1.2, 2.9), 7.9, 8.8)]
    for q in (-1, 1):
        p.append(part(box(c + q * 2.9 - 1.0, c + q * 2.9 + 1.0, 1.2, 3.4), 0, 1.3))
        p += [part(s.circle(c + q * a, 2.3, 0.42, 10), 1.3, 6.4) for a in (2.4, 3.4)]
    p += [part(box(c - 1.9, c + 1.9, -1.2 + k, -0.2 + k), 0, 1.2 - 0.4 * k) for k in range(3)]
    # The turrets.
    for a, o in ((-16.6, -2.3), (20.9, -5.4)):
        p += [part(s.circle(a, o, 3.5, 24), 0, 14.8), part(s.circle(a, o, 3.1, 24), 14.8, 18.8, 3.4, 'dome')]
    mark = ['....###....',
            '...#####...',
            '...#####...',
            '.#.#####.#.',
            '###########',
            '##.##.##.##',
            '###########',
            '##.#.#.#.##',
            '####.#.####',
            '####.#.####']
    outline = [ring([(-25.4, -68.6), (-11.4, -50.3), (-6.5, -52.3), (0.5, -53.1), (4.5, -51.6), (11.0, -54.1), (10.3, -55.9), (22.1, -60.3),
                     (32.7, -48.1), (40.7, -38.7), (23.5, -9.2), (25.2, -6.4), (24.2, -3.0), (21.3, -1.7), (18.1, -3.0), (4.3, -3.0),
                     (4.3, 3.4), (-3.6, 3.4), (-3.6, -2.9), (-12.9, -2.9), (-14.0, 0.5), (-16.8, 1.4), (-19.7, -0.3), (-19.3, -3.5),
                     (-37.2, -26.7), (-39.2, -25.2), (-46.9, -35.1), (-45.6, -36.1), (-53.8, -46.7)])]
    return {'o': outline, 'p': p, 'v': 223.5, 'g': mark}
