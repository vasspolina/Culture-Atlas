"""Rudolph Tegner Museum, Dronningmoelle: the sculptor's windowless concrete museum on the heath (established 1938, renovated 2003,
Wikipedia; exposed in-situ concrete, an octagonal main hall about 11 m to its ceiling, danskindustri.dk/synligbeton.dk).

Seen in photographs: a drone view from the south-east (scanmagazine.co.uk), the entrance front from the north-east (synligbeton.dk), the
south-east corner (rudolphtegner.dk). An octagonal hall under a low glass pyramid; a lower block along its entrance side, reaching
round both its corners; a lower wing still behind the north corner; strips of glass roof on both.
Measured: the plan, OpenStreetMap's outline, checked on Esri's aerial. Heights solved from the drone view on that plan (camera fit to
within 5 pixels): lower block 9.3 m, hall 12.8, top of the glass 15.2. Estimated: the north wing (7.0, from its step below the block),
the glass roofs of the lower parts, the portal. The ground falls a little to the entrance and is drawn flat.
Left out: the sculptures and their brackets, the window over the portal.

`along` runs north with the entrance front (bearing 14.4); `out` runs east, away from it, to the approach.
"""
import math


def draw(h):
    B = 14.4
    s = h.site(B, 56.0864, 12.4008)
    part = h.part
    LOW, HALL, WING = 9.3, 12.8, 7.0

    def slope(pts, base, rise, a, o):
        """A glass roof falling towards (a, o)."""
        q = part(s.ring(pts), base, base + rise, rise, 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        return q

    def octagon(r):
        c = r / math.cos(math.pi / 8)
        return [(-1.6 + c * math.cos(math.pi / 8 * (2 * i + 1)), -5.3 + c * math.sin(math.pi / 8 * (2 * i + 1))) for i in range(8)]

    hall = octagon(11.35)
    p = [part(s.ring(hall), 0, HALL), part(s.ring(octagon(7.1)), HALL, 15.2, 2.2, 'pyramidal')]
    # The lower block along the front, round both corners of the hall; the portal cut into it, on two columns.
    d0, d1 = -4.7, -.2
    p += [part(s.ring([(-19.1, -.7), (-12.9, -.7), (-6.3, 6), (3.1, 6), (9.7, -.7), (17, -.7), (16.7, 15.6), (d1, 15.6), (d1, 13.8),
                       (d0, 13.8), (d0, 15.6), (-19.1, 15.6)]), 0, LOW), part(s.box(d0, d1, 13.8, 15.6), 3.3, LOW),
          part(s.box(d0, d1, 13.8, 15.6), 0, .5), part(s.box(d0 - .8, d1 + .8, 15.6, 16.4), 0, .5), part(s.box(d0 - 1.4, d1 + 1.4, 16.4, 17), 0, .25)]
    p += [part(s.circle(a, 15.2, .3, 12), .5, 3.3) for a in (-3.6, -1.3)]
    # Its glass roof: a hipped end over each corner, a strip between them.
    p += [slope([(-17.3, 2.1), (-12, 8.3), (-17.3, 13.6)], LOW, .8, -1, 0), slope([(-17.3, 13.6), (-12, 8.3), (-8.3, 8.3), (-8.3, 13.6)], LOW, .8, 0, 1),
          slope([(-8.3, 8.3), (5.2, 8.3), (5.2, 11.2), (-8.3, 11.2)], LOW, .8, 0, 1),
          slope([(5.2, 8.3), (9, 8.3), (14.3, 13.6), (5.2, 13.6)], LOW, .8, 0, 1), slope([(9, 8.3), (14.3, 2.1), (14.3, 13.6)], LOW, .8, 1, 0)]
    # The wing behind the north corner, lower, its glass roof rising to the hall.
    p += [part(s.ring([(9.7, -.7), (17, -.7), (17.5, -15.5), (8.5, -25.3), (3.3, -17.3), (3.1, -16.65), (9.75, -10)]), 0, WING),
          slope([(7, -22), (15.2, -13.5), (12.3, -10.3), (4.9, -16.6)], WING, 1.8, .72, -.69)]
    o = [s.ring([(16.7, 15.6), (17.5, -15.5), (8.5, -25.3), (3.3, -17.3), (3.1, -16.65), (-6.3, -16.65), (-12.95, -10), (-12.95, -.7), (-19.1, -.7), (-19.1, 15.6)])]
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '..#######..',
            '###########',
            '###########',
            '###########',
            '####...####',
            '####.#.####']
    # From the approach, south-east: the front, the hall behind it.
    return {'o': o, 'p': p, 'v': 325, 'g': mark}
