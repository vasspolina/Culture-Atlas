"""Ukrainian Institute of Modern Art, 2320 West Chicago Avenue, Chicago: two joined one-storey buildings behind one plain white front.
The entrance is a deep recess in the western half, under a straight band that stands on two round columns, between walls that curve inwards;
the eastern half is a closed wall with the institute's name cut into it.

Plan: OpenStreetMap (way 209389536, the named western half, and way 209389501, the eastern half with a low rear building). The front runs
unbroken over both, up to the brick apartments in the east, and carries the name on the eastern half, so both are drawn.
Heights: the USGS laser scan of 2017 (IL_4County_Cook_2017), in metres above the pavement: front 5.9; western roof 4.1 at the back rising to
5.1; eastern roof 3.9 to 4.7; wall between them 4.9 to 5.8; rear building 2.4.
The recess is read from photographs: its width, columns and the band's underside (3.75) from a straight view of the front, set against the
scanned height and width; its depth, about 1.9, from the size of the doors, is an estimate.
Photographs: westtownchamber.org, chicagostudies.uchicago.edu, ukrainianchi.com, and a film poster with the front.
Left out: the three round ornaments, lettering, roof machines. Seen: only the street front; the back from the air and in the scan.

`along` runs east along the front (bearing 88.5), `out` runs south to the street; 0, 0 is 41.896, -87.6851.
"""
import math


def draw(h):
    b = 88.5
    s = h.site(b, 41.896, -87.6851)
    part, box = h.part, s.box
    w, m, e, f = -13.0, 2.4, 17.4, 12.66      # west end, wall between the halves, east end, the front
    d, t = f - 1.9, .35                       # back of the recess, thickness of the raised walls

    def lean(a0, a1, o0, o1, low, high):
        q = part(box(a0, a1, o0, o1), 0, high, round(high - low, 2), 'skillion')
        q[5] = (b - 90) % 360
        return q

    def curve(a0, a1, o0, o1, n=10):
        """A quarter of an oval from (a0, o0) to (a1, o1), leaving a0 along `out`'s end and reaching o1 level with the front."""
        return [(a1 + (a0 - a1) * math.cos(math.pi / 2 * i / n), o0 + (o1 - o0) * math.sin(math.pi / 2 * i / n)) for i in range(n + 1)]

    under = 3.75
    p = [lean(w + t, m - t, -8.45 + t, d, 4.1, 5.05),
         part(box(w + t, m - t, d, f - t), under, 5.05),                                    # the roof over the recess
         part(box(w, m + t, f - t, f), under, 5.9),                                         # the band
         part(box(m + t, e, f - t, f), 0, 5.9),                                             # the closed wall
         lean(m + t, e, -7.1, f - t, 3.9, 4.7),
         lean(w, w + t, -8.45, f - t, 4.8, 5.9),
         lean(m - t, m + t, -8.45, f - t, 4.9, 5.8),
         part(box(w + t, m - t, -8.45, -8.45 + t), 0, 4.2),
         part(s.ring([(w, d), (w, f), (-12.0, f)] + curve(-9.6, -12.0, d + .4, f)[::-1] + [(-8.7, d + .4), (-8.7, d)]), 0, under),
         part(s.ring([(-7.2, d), (-7.2, f - .3), (-6.4, f - .3)] + curve(-4.5, -6.4, d, f - .3)[::-1]), 0, under),
         part(s.ring([(-1.3, d), (-1.3, d + .5)] + curve(-1.3, 1.0, d + .5, f)[1:] + [(m + t, f), (m + t, d)]), 0, under),
         part(s.circle(-8.1, f - .25, .24, 14), 0, under), part(s.circle(-3.15, f - .25, .24, 14), 0, under),
         part(s.ring([(8.6, -23.8), (17.5, -23.8), (17.4, -7.1), (13.5, -7.1), (13.6, -17.3), (8.6, -17.3)]), 0, 2.4)]
    o = [s.ring([(w, f), (w, -8.45), (m, -8.45), (m, -7.1), (13.5, -7.1), (13.6, -17.3), (8.6, -17.3), (8.6, -23.8), (17.5, -23.8), (e, f)])]
    # The front: a plain band over the entrance recess with its two columns, and the closed wall to the right.
    mark = ['###########',
            '###########',
            '###########',
            '#..#..#####',
            '#..#..#####',
            '#..#..#####',
            '#..#..#####']
    return {'o': o, 'p': p, 'v': 345, 'g': mark}
