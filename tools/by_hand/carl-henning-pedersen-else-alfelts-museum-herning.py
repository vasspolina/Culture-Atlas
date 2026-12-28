"""Carl-Henning Pedersen and Else Alfelt Museum, Birk, Herning: C.F. Moller Architects (cfmoller.com). A round building
faced with painted tiles, set in a ring-shaped ditch, and the blue-tiled three-sided pyramid added beside it in 1993
(chpeamuseum.dk).

The drum is one storey above the ditch. Its wall opens to the south for a narrow glazed entrance, reached by a
platform and a long ramp. The pyramid leans: its point stands near the western corner, so one long face falls east.

From the map: both outlines. Published: 12 m for the pyramid (the museum's visitor page calls it an obelisk). Estimated
from the architects' photographs: the drum's height, the entrance, the ramp, and where the pyramid's point stands.
Left out: the ditch, the roof lights, the railings, the passages below ground (2015), and the ring-shaped Angli
factory to the south, which the museum only shares.

`along` runs east, `out` runs south, from the middle of the lawn round the drum.
"""
import math


def draw(h):
    s = h.site(90, 56.133385, 9.022395)
    part = h.part
    ca, co, r = 0.8, 0.4, 15.4
    # The drum, open to the south from a0 to a1.
    a0, a1, back = 1.6, 5.2, 10.4
    t0 = math.acos((a1 - ca) / r)
    t1 = math.acos((a0 - ca) / r)
    n = 44
    wall = [(ca + r * math.cos(t1 + (2 * math.pi - t1 + t0) * i / n), co + r * math.sin(t1 + (2 * math.pi - t1 + t0) * i / n))
            for i in range(n + 1)]
    drum = s.ring(wall + [(a1, back), (a0, back)])
    p = [part(drum, 0, 7.4),
         part(s.box(a0, a1, back, 13.6), 0, 6.6),                                   # the glazed entrance
         part(s.ring([(1.8, 13.6), (5.0, 13.6), (7.2, 22.0), (1.8, 22.0)]), 0, 0.9),  # the platform before it
         [[s.ring([(3.9, 22.0), (7.2, 22.0), (16.6, 39.5), (13.2, 39.5)])], 0, 0.9, 0.8, 'skillion', 152, 0]]   # the ramp
    # The pyramid: three faces that meet over a point near the western corner.
    A, B, C, P = (28.7, 15.2), (27.9, 33.9), (19.2, 26.1), (20.9, 25.7)
    for q, w in ((A, B), (B, C), (C, A)):
        dx, dy = w[0] - q[0], w[1] - q[1]
        nx, ny = dy, -dx                                     # square to the foot of the face
        if (P[0] - q[0]) * nx + (P[1] - q[1]) * ny > 0:
            nx, ny = -nx, -ny                                # pointing away from the point
        p.append([[s.ring([q, w, P])], 0, 12.0, 12.0, 'skillion', round(math.degrees(math.atan2(nx, -ny)) % 360, 1), 0])
    # Its mark: the round wall with its gap, and the pyramid.
    mark = ['.......#...',
            '.......##..',
            '.......##..',
            '.......###.',
            '###.##.###.',
            '###.##.####',
            '###.##.####',
            '###.##.####']
    # From the ramp, to the south-east.
    return {'o': [s.circle(ca, co, r), s.ring([A, B, C])], 'p': p, 'v': 345, 'g': mark}
