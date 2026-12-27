"""Ankara Aviation Museum (Hava Kuvvetleri Muzesi), Etimesgut, opened in 1998: the museum building at the south-east end of
the aircraft park. Two flat-roofed wings bent round the entrance, a hall behind them, and at the south-west end an upper
floor glazed under a sloping roof.

The outline is OpenStreetMap's, checked on Esri's satellite picture. The front was seen in an aerial photograph from the
park and one of the door (okuldisiogrenme.eba.gov.tr), and in one from the lawn (kulturportali.gov.tr). No height is
published: about 10 m for the entrance block and 9.5 m for the wings come from the aerial photograph, with the mapped
length of the front (58 m) as the scale. The hall behind was seen only from above, so its height is a guess. The aircraft
and the small separate halls in the park are left out.
Corners are given in metres east and north of the anchor; `wing` measures along the south wing (`t`, to the south-west)
and across it (`w`, to the north-west, the park side).
"""
import math


def draw(h):
    s = h.site(90, 39.948083, 32.70425)
    part = h.part

    def en(pts):
        return s.ring([(e, -n) for e, n in pts])

    b = math.radians(219.5)

    def wing(pts):
        return en([(-0.2 + t * math.sin(b) + w * math.cos(b), -6.8 + t * math.cos(b) - w * math.sin(b)) for t, w in pts])

    def bay(t0, t1, w0, w1):
        return wing([(t0, w0), (t1, w0), (t1, w1), (t0, w1)])

    north = [(-4.1, 23.8), (2.9, 22.6), (-2.6, -7.2), (-7.1, -5.2), (-6.8, -2.1), (-8.9, 2.6)]
    hall = [(-1.0, 4.7), (4, 6), (9.5, 4.8), (12.2, 2.7), (11.4, -5.6), (9.6, -8.5), (-2.4, -6.4)]
    p = [
        part(en(north), 0, 9.5),
        part(en(hall), 0, 9),
        part(en([(-10.9, 2.4), (-6, 3.2), (-5.4, -2.4), (-11.8, -1.2)]), 0, 9.8),      # the stair bay beside the entrance
        part(bay(0, 11.4, 0, 9.2), 0, 10.2),                                           # the entrance block
        part(bay(11.4, 17, 0, 7.6), 0, 9.5),                                           # the stepped bays of the south wing
        part(bay(17, 22.5, 0, 7.0), 0, 9.5),
        part(bay(22.5, 34.1, 0, 6.4), 0, 6.3),                                         # the end with the glazed upper floor
        part(bay(22.8, 33.8, 3.2, 6.1), 6.3, 8.2),
        part(bay(22.5, 34.1, 0, 6.6), 6.3, 9.0, 2.7, 'skillion'),
        # The dark canopy over the door, cut back at its corners.
        part(wing([(3.8, 9.2), (9.8, 9.2), (8.8, 11.4), (4.8, 11.4)]), 3.6, 5.1),
        part(bay(4.6, 9, 9.2, 9.5), 0, 3.6),
    ]
    p[8][5] = 129.5
    # Thin dark fins between the bays of the south wing.
    for t, w in ((11.4, 8.8), (17, 8.0), (22.5, 7.6), (28.3, 7.2)):
        p.append(part(bay(t - 0.4, t + 0.4, 5.6, w), 0, 9.5 if t < 25 else 6.3))
    outline = [(-10.9, 2.4), (-11.8, -1.2), (-6.8, -2.1), (-7.1, -5.2), (-9.3, -3.7), (-14.7, -9.6), (-12.9, -12.3),
               (-26.8, -29.0), (-21.9, -33.1), (-0.2, -6.8), (9.6, -8.5), (11.4, -5.6), (12.2, 2.7), (9.5, 4.8), (4.0, 6.0),
               (-0.5, 4.8), (2.7, 23.4), (-4.1, 23.8), (-8.0, 2.8)]
    # The entrance front: the tall block with its canopy, windowed bays stepping down to the right.
    mark = ['#####......',
            '########...',
            '########...',
            '#####.##.##',
            '#####.##.##',
            '#...#.##.##',
            '#####.##.##',
            '##.########',
            '##.########']
    return {'o': [en(outline)], 'p': p, 'v': 125, 'g': mark}
