"""Fenimore Art Museum, 5798 State Highway 80, Cooperstown, New York: the stone Colonial Revival mansion that Edward Severin
Clark had built above Otsego Lake about 1930, designed by the architect Zogbaum (the museum's own blog, fenimoreartmuseum.blogspot.com).

A tall gabled house with a white four-columned portico on the drive, between two lower wings that end in hipped pavilions; porches
on columns along the front of the wings, a glazed bay in the middle of the garden side.

Measured, from the USGS laser scan of 2015 (USGS_LPC_NY_MadisonOtsegoCo_2015), in metres above the drive at the portico: main ridge
13.9 and eaves 7.9, portico ridge 9.9, wing ridges 9.7 and eaves 6.8, porches and end rooms 4.0, bay 4.2, and every plan line. The scan lies
1.8 m west of OpenStreetMap's outline (way 449137984), whose shape agrees with it; the drawing follows the map. Estimated from
photographs: the columns, the undersides of portico and porches, the dormers' widths. The wing of 1995 lies under the garden
terrace, which falls away to the lake, and is not drawn; nor are the awnings on the garden side.

`along` runs south (bearing 175.9), `out` runs west, out of the front.
"""


def draw(h):
    s = h.site(175.9, 42.7157, -74.927078)
    part, box = h.part, s.box
    p = [
        # The main house and its portico.
        part(box(-12.7, 11.3, -12.6, 3.3), 0, 13.9, 6, 'gabled'),
        part(box(-6, 5.3, -4, 8.3), 6.3, 9.9, 2.1, 'gabled'),
        part(box(-6, 5.3, 3.3, 8.3), 0, .2),
        # The garden side: a shallow pedimented middle and the glazed bay.
        part(box(-4.2, 3.6, -13.1, -4), 0, 9.5, 1.6, 'gabled'),
        part(s.ring([(-4, -13.1), (3.2, -13.1), (3.2, -15.6), (2.1, -18), (-2.9, -18), (-4, -15.6)]), 0, 4.2),
        # The wings and their end pavilions.
        part(box(-25, -12.7, -9.5, .2), 0, 9.7, 2.9, 'gabled'),
        part(box(11.3, 24.4, -9.5, .2), 0, 9.7, 2.9, 'gabled'),
        part(box(-29.1, -21, -12.2, 3.1), 0, 9.5, 2.7, 'hipped'),
        part(box(20.5, 28.4, -12.2, 3.1), 0, 9.5, 2.7, 'hipped'),
        part(box(-21, -12.7, -12.2, -9.5), 0, 4),
        part(box(11.3, 20.5, -12.2, -9.5), 0, 4),
        # Porches along the front, the open one at the north end, the glazed room at the south end.
        part(box(-21, -12.7, .2, 3.2), 3.4, 4),
        part(box(11.3, 20.5, .2, 3.2), 3.4, 4),
        part(box(-32.1, -29.1, -8.5, .1), 3.3, 4),
        part(box(28.4, 31.6, -10.6, 2.3), 0, 4),
    ]
    p += [part(s.circle(a, 7.6, .45, 12), .2, 6.3) for a in (-5.4, -2.1, 1.4, 4.7)]
    post = lambda a, o: part(box(a - .2, a + .2, o - .2, o + .2), 0, 3.4)
    p += [post(a, 2.8) for a in (-20.5, -18.7, -16.9, -15.1, -13.3, 11.9, 13.9, 15.9, 17.9, 19.9)]
    p += [post(-31.7, o) for o in (-8.1, -5.6, -2.9, -.3)]
    p += [part(box(a - .75, a + .75, -.2, 1.9), 8.6, 10.4, .6, 'gabled') for a in (-10.4, -7.4, 6.7, 9)]
    p += [part(box(a - .75, a + .75, -11.3, -9.2), 8.6, 10.4, .6, 'gabled') for a in (-10.1, -6.4, 5.2, 8.4)]
    outline = s.ring([(-32.1, -8.5), (-29.1, -8.5), (-29.1, -12.2), (-12.7, -12.2), (-12.7, -12.6), (-4, -12.6), (-4, -15.6), (-2.9, -18), (2.1, -18),
                      (3.2, -15.6), (3.2, -12.6), (11.3, -12.6), (11.3, -12.2), (28.4, -12.2), (28.4, -10.6), (31.6, -10.6), (31.6, 2.3), (28.4, 2.3),
                      (28.4, 3.2), (5.3, 3.2), (5.3, 8.3), (-6, 8.3), (-6, 3.2), (-29.1, 3.2), (-29.1, .1), (-32.1, .1)])
    # The pediment on its four columns before the house.
    mark = ['.....#.....',
            '...##.##...',
            '.##.....##.',
            '###########',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '###########']
    return {'o': [outline], 'p': p, 'v': 72, 'g': mark}
