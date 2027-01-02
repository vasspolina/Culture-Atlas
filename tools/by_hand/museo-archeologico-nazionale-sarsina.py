"""Museo Archeologico Nazionale, Sarsina: a tiled two-storey palace round three sides of a yard, its short end on Via
Cesio Sabino, and behind it, across the garden, the hall of the 1980s with one wall all of glass, built for a Roman
tomb as tall as itself.

Plan: the region's building map as carried by OpenStreetMap, which fits the aerials (Esri, six dates from 2021 to 2026);
the roofs are read from the aerials. Heights from photographs: the street front from a woman at the door (eaves 10 m)
and again from the garden corner (10 m); the glass wall from a man walking up to it (12.6 m above its own ground, which
lies 0.8 m above the street). Photographs seen: street front, garden side and glass hall (whichmuseum.com). EUBUCCO
carries the region's figures, 18 m for the palace and 15 m for the hall, which the photographs do not bear out.
Estimated: the roof slopes, the height of the grey-roofed rooms behind the palace (9 m) and of the low flat room in the
yard (4 m).
`along` runs south-south-east from the back to the street; `out` runs west-south-west, away from the garden.
"""
B = 153


def draw(h):
    s = h.site(B, 43.91978, 12.14373)
    part = h.part

    def lean(pts, low, high, turn):        # a roof plane falling towards B + turn
        q = part(s.ring(pts), low, high, round(high - low, 2), 'skillion')
        q[5] = (B + turn) % 360
        return q

    def wing(a0, a1, o0, o1, e, top):      # a hipped wing lying across the building
        x, y, z = a0 - .4, a1 + .4, (a0 + a1) / 2
        u, v, d = o0 - .4, o1 + .4, (y - x) / 2
        return [part(s.box(a0, a1, o0, o1), 0, e),
                lean([(x, u), (z, u + d), (z, v - d), (x, v)], e, top, 180), lean([(y, u), (z, u + d), (z, v - d), (y, v)], e, top, 0),
                lean([(x, u), (z, u + d), (y, u)], e, top, 270), lean([(x, v), (z, v - d), (y, v)], e, top, 90)]

    p = wing(6, 19.6, -15.2, 2.5, 10, 12.7)                     # on the street
    p += wing(-15, -4.3, -15.2, 2, 10, 12.2)                    # across the yard
    p += [part(s.box(-4.3, 6, -15.2, -12), 0, 9.6),             # the narrow side along the garden
          lean([(-4.3, -15.6), (6, -15.6), (6, -12), (-4.3, -12)], 9.6, 10.9, 270),
          part(s.box(-4.3, .7, -2.5, 2.5), 0, 4),               # the low room in the yard
          part(s.box(-24.9, -15, -15.2, -1.2), 0, 9),           # the grey-roofed rooms behind
          part(s.box(-24.9, -11, -29.4, -15.3), 0, 13.4)]       # the hall with the glass wall
    outline = s.ring([(-24.9, -29.4), (-11, -29.4), (-11, -15.2), (19.6, -15.2), (19.6, 2.5), (-15, 2), (-15, -1.2), (-24.9, -1.2)])
    mark = ['.......####',
            '.#####.#..#',
            '########..#',
            '########..#',
            '#.#.#.##..#',
            '#.#.#.##..#',
            '########..#',
            '#.#.#.##..#',
            '#.#.#.##..#',
            '###########']
    # Seen from the corner of the garden on the street.
    return {'o': [outline], 'p': p, 'v': 303, 'g': mark}
