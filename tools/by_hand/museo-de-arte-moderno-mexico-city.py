"""Museo de Arte Moderno, in Chapultepec, Mexico City: the long glass building of curves and the round gallery by the
gate (Pedro Ramirez Vazquez and Rafael Mijares, opened 1964, as architectuul.com gives it).

Plan: OpenStreetMap's outlines (ways 466794506 and 466795211), which an aerial photograph (Esri World Imagery) agrees
with to about a metre; the domes, the sunken middle roof and the entrance stair are measured on that aerial.

No published height was found. The heights are estimated from two photographs: the round gallery's entrance
(mymodernmet.com, "museo-arte-moderno-1"), scaled by a person at the door and the steps, gives a floor at 2.9 m and a
roof at 8.4 m; the main building (architectuul.com, "The Museum of Modern Art, Mexico City"), a glass upper floor
standing out over a recessed ground floor, about 9.4 m. The domes' rise, and the 7.5 m of the round-ended wing on the
north-west, are guesses: no photograph of either from the ground was found.

The frame is true north: `e` is metres east and `n` metres north of the site's point.
"""
import math


def draw(h):
    s = h.site(90, 19.42274, -99.17954)
    part = h.part

    def ring(pts):
        return s.ring([(e, -n) for e, n in pts])

    def disc(e, n, r, k=36):
        return s.circle(e, -n, r, k)

    def inset(pts, d):
        """The ring drawn in by d metres, corner by corner."""
        area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))
        sg = 1 if area > 0 else -1
        out = []
        for i, c in enumerate(pts):
            a, b = pts[i - 1], pts[(i + 1) % len(pts)]
            x, y = b[0] - a[0], b[1] - a[1]
            l = math.hypot(x, y)
            out.append((c[0] - sg * y / l * d, c[1] + sg * x / l * d))
        return out

    main = [(-29.6, 41.1), (-22.5, 37.7), (-10.7, 36.0), (-3.2, 36.4), (2.5, 36.6), (13.2, 39.4), (21.4, 35.5), (27.3, 29.0), (27.3, 19.4),
            (22.5, 10.7), (14.1, 7.3), (2.2, 9.6), (-9.6, 8.4), (-21.7, 5.1), (-33.0, -1.4), (-42.2, -7.0), (-49.3, -8.2), (-55.8, -5.4),
            (-61.7, 3.1), (-63.9, 11.0), (-64.8, 22.0), (-63.5, 36.0), (-58.6, 46.7), (-52.9, 47.9), (-45.3, 48.1), (-39.7, 47.9), (-34.9, 45.3)]
    wing = [(-64.8, 22.0), (-67.3, 29.0), (-71.8, 34.4), (-77.7, 35.5), (-82.0, 32.9), (-86.7, 32.9), (-90.4, 35.8), (-92.4, 42.0),
            (-90.7, 47.0), (-86.5, 51.0), (-79.7, 52.9), (-73.5, 52.4), (-65.6, 50.1), (-58.6, 46.7), (-63.5, 36.0)]
    well = [(-34.0, 36.0), (-22.0, 36.0), (-10.0, 34.6), (0.0, 31.5), (1.8, 23.0), (0.0, 13.5), (-9.6, 10.4), (-21.7, 7.3), (-33.0, 3.0)]
    # The main building: the ground floor set back, the glass floor over it, the middle roof lower than the rest.
    p = [part(ring(inset(main, 2.4)), 0, 3.7),
         [[ring(main), ring(well)], 3.7, 9.4, 0, '', None, 0],
         part(ring(well), 3.7, 7.9)]
    # Its domes: a large one on a drum over the middle, three small ones over the galleries.
    p += [part(disc(-17.6, 22.4, 10.2), 7.9, 9.6),
          part(disc(-17.6, 22.4, 9.4), 9.6, 12.6, 3.0, 'dome')]
    for e, n in ((-48.0, 32.6), (-46.0, 8.2), (14.4, 25.0)):
        p += [part(disc(e, n, 5.3, 28), 9.4, 9.9),
              part(disc(e, n, 4.8, 28), 9.9, 11.6, 1.7, 'dome')]
    # The low wing with the round end.
    p += [part(ring(wing), 0, 7.5),
          part(disc(-82.5, 43.5, 3.6, 20), 7.5, 8.6)]
    # The round gallery at the gate, with its raised ring, its dome and the broad stair on the south.
    c = (5.5, -60.7)
    p += [part(disc(*c, 13.4), 0, 2.4),
          part(disc(*c, 14.7), 2.4, 8.4),
          part(disc(*c, 8.6), 8.4, 9.2),
          part(disc(*c, 4.9, 28), 9.2, 10.9, 1.7, 'dome')]
    t = math.radians(-70)          # the way the stair faces
    u, v = (math.cos(t), math.sin(t)), (-math.sin(t), math.cos(t))

    def by(r0, r1, w0, w1):
        return ring([(c[0] + r * u[0] + w * v[0], c[1] + r * u[1] + w * v[1]) for r, w in ((r0, w0), (r1, w0), (r1, w1), (r0, w1))])

    for i in range(6):
        p.append(part(by(13.5, 21.6 - i * 1.15, -4.2, 4.2), 0, 0.48 * (i + 1)))
    p += [part(by(13.0, 15.2, -2.9, -2.5), 2.9, 9.0), part(by(13.0, 15.2, 2.5, 2.9), 2.9, 9.0),
          part(by(13.0, 15.0, -2.5, 2.5), 7.4, 8.8)]
    # Its mark: the round gallery's front, a dome over dark glass, and the stair spreading below.
    mark = ['....###....',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '...#####...',
            '..#######..',
            '.#########.']
    # From the gate, south of the round gallery, the long building behind it.
    return {'o': [ring(main[:21] + wing[1:-1] + main[23:]), disc(*c, 14.7)], 'p': p, 'v': 345, 'g': mark}
