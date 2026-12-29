"""Amam Art Gallery, Gevgelija: a small Turkish bath, a plain whitewashed block with one large dome and smaller ones round it, and a
lower flat-topped wing beside it, joined by a short entrance link.

Measured: the plan from OpenStreetMap (ways 1132997539 and 1132997538), checked on Esri's aerials of 2023 to 2026, which show a dark
square roof and a red one beside it standing forward to the street, at the same places within 2 m.
Solved from two photographs of the street front (2004 and after the restoration) with that plan: block 4.3 m, wing 4.0 m, great dome
5.8 m wide, from 5.2 m to 6.9 m; the arched door then comes out 2.4 m high.
Estimated: how far back the great dome stands (5.7 m from the front). Only the three small domes seen from the street are drawn. The
wing is drawn flat, as its parapet shows it; the aerial shows low red tiles behind that. The back is known from above only.
`along` runs along the street front from the wing to the bath (north-north-west), `out` to the street, east-north-east.
"""


def draw(h):
    s = h.site(333.4, 41.140962, 22.501866)
    part = h.part
    p = [
        part(s.box(0, 8.6, -11.6, 0), 0, 4.3),              # the bath
        part(s.box(-8.3, -1.2, -6.7, 1.5), 0, 4.0),         # the wing
        part(s.box(-1.2, 0, -6.0, -0.4), 0, 4.1),           # the link with the entrance
        part(s.circle(4.6, -5.7, 3.2, 8), 4.3, 5.2),
        part(s.circle(4.6, -5.7, 2.9, 24), 5.2, 6.9, 1.7, 'dome'),
    ]
    for a in (2.3, 4.4, 6.5):
        p.append(part(s.circle(a, -1.7, 0.95, 16), 4.3, 5.1, 0.8, 'dome'))
    ring = s.ring([(-8.3, -6.7), (-1.2, -6.7), (-1.2, -6.0), (0, -6.0), (0, -11.6), (8.6, -11.6), (8.6, 0), (0, 0), (0, -0.4), (-1.2, -0.4),
                   (-1.2, 1.5), (-8.3, 1.5)])
    mark = ['.......#...',
            '.....#####.',
            '....#######',
            '....#######',
            '...........',
            '.....######',
            '####.######',
            '####.######',
            '####.##.###',
            '####.##.###']
    # From the street, east-north-east.
    return {'o': [ring], 'p': p, 'v': 225, 'g': mark}
