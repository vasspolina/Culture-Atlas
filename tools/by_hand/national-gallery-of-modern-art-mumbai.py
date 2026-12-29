"""National Gallery of Modern Art, Mumbai: the Sir Cowasji Jehangir Public Hall, opened as the gallery in 1996.

A round hall of dark stone under a shallow white dome with an open lantern. A square-shouldered portico with two tall
columns looks south-east to the Regal circle, and a flat-roofed pavilion stands at each side where the long wings of the
Institute of Science begin. The hall stands on its own as a volume; those wings are another institution and are left out.

The plan is read from four dated Esri satellite pictures (dome 24.5 m across, wall about 30 m, portico 10 m wide), set on
OpenStreetMap's curve for the hall. Photographs seen: the front from the Regal circle (two), and the dome among the roofs
from the tower blocks to the south. No published height was found: the parapet (15.5 m), dome (20.3 m) and lantern (22 m)
are estimated from the front photograph against the portico's width. The signboard and flagpole are left out.
`along` runs north-east (35 degrees), `out` south-east, towards the portico.
"""
import math


def draw(h):
    s = h.site(35, 18.925884, 72.831302)
    part, box = h.part, s.box
    p = [part(s.circle(0, 0, 15.6), 0, 4.6),             # the ground floor
         part(s.circle(0, 0, 15.0), 4.6, 14.2),
         part(s.circle(0, 0, 15.6), 14.2, 14.9),         # the cornice
         part(s.circle(0, 0, 14.8), 14.9, 16.0),
         part(s.circle(0, 0, 13.2), 16.0, 17.2),
         part(s.circle(0, 0, 12.3), 17.2, 20.3, 3.1, 'dome'),
         part(s.circle(0, 0, 2.7), 19.8, 21.6),
         part(s.circle(0, 0, 3.0), 21.6, 22.0)]
    # The portico: a base, two piers, two columns, and the block over them.
    p += [part(box(-5.2, 5.2, 10, 17.6), 0, 4.6),
          part(box(-5.2, 5.2, 10, 15.2), 4.6, 12.8),
          part(box(-5.2, -2.9, 15.2, 17.6), 4.6, 12.8),
          part(box(2.9, 5.2, 15.2, 17.6), 4.6, 12.8),
          part(s.circle(-1.1, 16.7, 0.5, 12), 4.6, 12.8),
          part(s.circle(1.1, 16.7, 0.5, 12), 4.6, 12.8),
          part(box(-5.2, 5.2, 10, 17.6), 12.8, 14.2),
          part(box(-5.6, 5.6, 10, 18.0), 14.2, 14.9),
          part(box(-5.0, 5.0, 10, 17.2), 14.9, 16.4),
          part(box(-3.2, 3.2, 17.6, 24.0), 0, 4.2)]      # the entrance porch

    # The side pavilions and their links, square to the wings behind them (98 and 65 degrees).
    def turned(a, o, bearing, w, d, z):
        t = math.radians(bearing - 35)
        c, n = math.cos(t), math.sin(t)
        return part(s.ring([(a + x * c - y * n, o + x * n + y * c) for x, y in
                            ((-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2))]), 0, z)

    p += [turned(-16.1, -7.3, 98, 6.8, 8.0, 16.0), turned(-10.6, -9.8, 98, 6.5, 5.6, 14.9),
          turned(16.5, -6.0, 65, 8.6, 5.8, 16.0), turned(10.6, -9.8, 65, 6.4, 5.6, 14.9)]
    mark = ['....###....',
            '..#######..',
            '.#########.',
            '###########',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '##.#...#.##']
    outline = [s.ring([(15.6 * math.cos(math.radians(t)), 15.6 * math.sin(math.radians(t))) for t in range(-150, -19, 10)]
                      + [(20.6, -5.5), (17.4, -0.9), (15.6, 0.0)]
                      + [(15.6 * math.cos(math.radians(t)), 15.6 * math.sin(math.radians(t))) for t in range(10, 71, 10)]
                      + [(5.2, 17.6), (3.2, 17.6), (3.2, 24), (-3.2, 24), (-3.2, 17.6), (-5.2, 17.6)]
                      + [(15.6 * math.cos(math.radians(t)), 15.6 * math.sin(math.radians(t))) for t in range(110, 161, 10)]
                      + [(-18.2, -2.4), (-21.2, -8.6), (-14.0, -12.2)])]
    return {'o': outline, 'p': p, 'v': 305, 'g': mark}
