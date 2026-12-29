"""Sjohistoriska museet, the Maritime Museum, Djurgardsbrunnsvagen, Stockholm (Ragnar Ostberg, built 1933 to 1936,
opened 1938).

One long white range bent in a shallow arc, its hollow side to the great lawn on the west, under a low copper roof; in
the middle of that side a round tower with the entrance, higher than the range, under a copper dome with a small flat
cap; behind it a wing to the east with a lower annexe.

Sources: OpenStreetMap way 10502251 (the outline, kept; no heights); Flickr photographs 49587481312 (the round tower from
the front), 13349159265 and 49586740968 (from the lawn), 3454267946 (from above) and 10460053326 (the south end from the
water); an aerial view (Esri World Imagery) for the ridge, which runs nearer the lawn side, and the wing behind.
Architect and dates: Swedish Wikipedia. Added to OpenStreetMap: all heights, roofs and the dome.

No height is published. Estimated with the round tower's mapped width (14 m) as the scale: range 12.5 m at the eaves and
15 m at the ridge, tower 16.2 m, dome 20.6 m (the photographs give 14.6 to 16.1 m for the tower and 18.6 to 20.8 m for the
dome); the annexe, 8 m, and the shed on the back, 3.5 m, are guesses.

`along` runs east, away from the lawn, and `out` runs south toward the water, both from the record's pin, which stands
on the building.
"""
import math


def draw(h):
    s = h.site(90)
    part = h.part
    EAVE, TOP = 12.5, 15.0

    def slope(low0, low1, up1, up0):
        """A roof piece that rises from the eave low0-low1 to the ridge up1-up0."""
        q = part(s.ring([low0, low1, up1, up0] if up0 != up1 else [low0, low1, up1]), 0, TOP, TOP - EAVE, 'skillion')
        dx, dy = low1[0] - low0[0], low1[1] - low0[1]
        nx, ny = dy, -dx                              # square to the eave, (east, south)
        if nx * (up0[0] - low0[0]) + ny * (up0[1] - low0[1]) > 0:
            nx, ny = -nx, -ny
        q[5] = round(math.degrees(math.atan2(nx, -ny)) % 360, 1)
        return q

    # The two sides of the range at ten stations from north to south, and the ridge between them.
    west = [(-28.4, -51.4), (-21.3, -38.7), (-16.9, -30.9), (-11.6, -16.3), (-9.6, -6.5), (-7.0, 6.9), (-5.2, 15.8),
            (-5.4, 27.1), (-5.7, 36.8), (-7.7, 55.3)]
    east = [(-15.9, -59.7), (-7.5, -46.2), (-2.9, -36.5), (2.8, -21.2), (6.4, -9.7), (8.9, 5.0), (9.8, 14.5),
            (9.9, 27.0), (9.9, 38.0), (6.9, 59.3)]
    ridge = [(w[0] + 0.42 * (e[0] - w[0]), w[1] + 0.42 * (e[1] - w[1])) for w, e in zip(west, east)]

    def toward(a, b, d):
        n = math.hypot(b[0] - a[0], b[1] - a[1])
        return (a[0] + (b[0] - a[0]) * d / n, a[1] + (b[1] - a[1]) * d / n)

    north, south = toward(ridge[0], ridge[1], 5.0), toward(ridge[-1], ridge[-2], 6.0)     # the hipped ends
    ridge[0], ridge[-1] = north, south
    p = []
    for i in range(9):
        p.append(slope(west[i], west[i + 1], ridge[i + 1], ridge[i]))
        p.append(slope(east[i], east[i + 1], ridge[i + 1], ridge[i]))
    p.append(slope(west[0], east[0], north, north))
    p.append(slope(west[-1], east[-1], south, south))
    # The wing to the east: two slopes from the main ridge and a hipped end.
    a, b, c, d = (3.0, -13.2), (13.9, -15.6), (17.6, 6.8), (6.0, 7.9)
    r0, r1 = (-1.5, -2.8), (8.5, -4.3)
    p += [slope(a, b, r1, r0), slope(b, c, r1, r1), slope(c, d, r0, r1)]
    p.append(part(s.ring([(14.6, -11.4), (23.0, -12.0), (25.7, -1.9), (17.4, 2.0)]), 0, 8.0))
    p.append(part(s.circle(19.8, -7.8, 1.7, 14), 8.0, 9.2))
    p.append(part(s.box(9.9, 15.4, 19.3, 23.8), 0, 3.5))
    # The round tower: wall, cornice, dome, cap; the chimney behind it; the entrance steps.
    a, o = -8.3, 0.2
    p += [part(s.circle(a, o, 7.0, 32), 0, 15.4), part(s.circle(a, o, 7.5, 32), 15.4, 16.2),
          part(s.circle(a, o, 6.5, 32), 16.2, 20.2, 4.0, 'dome'), part(s.circle(a, o, 1.6, 16), 19.9, 20.6),
          part(s.box(-1.9, -0.3, -7.0, -5.2), 12.5, 18.5)]
    p += [part(s.circle(a, o, 11.0, 32), 0, 0.6), part(s.circle(a, o, 9.6, 32), 0.6, 1.2)]
    outline = s.ring([(-28.4, -51.4), (-15.9, -59.7), (-12.4, -54.2), (-7.5, -46.2), (-1.4, -33.3), (2.8, -21.2), (5.2, -13.7),
                      (13.9, -15.6), (15.7, -11.5), (23.0, -12.0), (25.7, -1.9), (17.4, 2.0), (17.6, 6.8), (9.5, 7.6), (9.9, 17.3),
                      (9.9, 41.7), (6.9, 59.3), (-7.7, 55.3), (-5.7, 36.8), (-5.4, 27.1), (-5.2, 15.8), (-7.0, 6.9), (-9.1, 7.1),
                      (-11.4, 6.5), (-13.8, 4.7), (-15.4, 1.3), (-15.2, -1.5), (-14.3, -3.6), (-11.9, -5.7), (-9.6, -6.5),
                      (-11.6, -16.3), (-16.9, -30.9), (-21.3, -38.7)])
    # Its mark: the domed round tower in the middle of the long low range.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '...#####...',
            '###########',
            '#.##...##.#',
            '#####.#####',
            '#.###.###.#',
            '#.###.###.#']
    # From the lawn, looking east at the hollow of the arc.
    return {'o': [outline], 'p': p, 'v': 82, 'g': mark}
