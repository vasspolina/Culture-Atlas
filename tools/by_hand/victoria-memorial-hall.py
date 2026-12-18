"""Victoria Memorial Hall, Kolkata (William Emerson with Vincent Esch, 1906 to 1921; Angel of Victory by Esch).

OpenStreetMap maps it as one crude two-storey ring that sits about 7 m north-west of the building (the garden paths
and ponds around it line up with the imagery; the building does not) and runs 79 m deep where the hall is 69 m. So
the plan here is taken from Esri World Imagery at zoom 19, turned to the building's axis, with the lean of the tall
parts (about 0.06 m east and 0.1 m north per metre of height) taken out. Heights from the north view on Wikipedia
("Victoria Memorial situated in Kolkata.jpg", Wikimedia Commons), scaled from the dome's width in the imagery.

Published: 103 by 69 m on plan, 56 m to the top of the Angel of Victory, the figure 4.9 m. Estimated: everything else,
from the photograph and the imagery: the stone terrace 1.5 m; the wings to their parapet at 18.5 m; the north and south
portals 21 m with an attic to 25 m; the octagon round the dome 23 m and its attic 28.5 m; the colonnaded drum to
36.3 m and the dome (21 m across) to 45.5 m; the lantern to 51.5 m; the four corner towers 10 m square to 25 m, an
open octagonal stage to 31 m and their domes to about 38 m; four chhatris round the drum; low domes on three wing roofs
(the south-west wing has a flat white roof in the imagery); a curved colonnade closing each side court, 10 m high.
The plan is not symmetric north to south: the north wings are 12.5 m deep, the south ones 24 m, as the imagery shows.

`along` runs along the long front, from west to east (bearing 100); `out` runs square to it, to the south-south-west:
the north front (the entrance from Queen's Way) is at out = -27.5, the north portal reaches out = -38.7, the
south portal out = 41.3. The origin is the middle of the terrace, under the dome.
"""
import math


def draw(h):
    s = h.site(100, 22.544886, 88.342581)
    part = h.part
    p = []

    # The terrace the hall stands on: rounded corners, a bow at each end opposite the side courts, the north steps.
    t = []
    for a, o, d0 in ((61, 43, 0), (-61, 43, 90), (-61, -43, 180), (61, -43, 270)):
        for i in range(4):
            x = math.radians(d0 + 30 * i)
            t.append((a - 6 * (1 if a > 0 else -1) + 6 * math.cos(x), o - 6 * (1 if o > 0 else -1) + 6 * math.sin(x)))
        if (a, o) == (-61, 43):     # west side, going north: the bow
            t += [(-61, 13), (-64.5, 9), (-66, 0), (-64.5, -9), (-61, -13)]
        if (a, o) == (-61, -43):    # north side, going east: the steps
            t += [(-13, -43), (-13, -59), (13, -59), (13, -43)]
        if (a, o) == (61, -43):     # east side, going south: the bow
            t += [(61, -13), (64.5, -9), (66, 0), (64.5, 9), (61, 13)]
    terrace = s.ring(t)
    p.append(part(terrace, 0, 1.5))
    p.append(part(s.box(-13, 13, -59, -43), 0, 0.8))

    # The wings: north and south ranges with the side courts between them, west and east.
    for a0, a1 in ((-45.5, -15), (15, 45.5)):
        p.append(part(s.box(a0, a1, -27.5, -15), 0, 18.5))
        p.append(part(s.box(a0, a1, 9.5, 33.5), 0, 18.5))
    # The arms on the north-south axis and the crossing under the dome.
    p.append(part(s.box(-9, 9, -27.5, 33.5), 0, 21))
    p.append(part(s.box(-15, 15, -15, 9.5), 0, 18.5))
    # The portals: the great arches north and south, each with an attic.
    p.append(part(s.box(-12.5, 12.5, -38.7, -27.5), 0, 21))
    p.append(part(s.box(-8, 8, -38, -30), 21, 25))
    p.append(part(s.box(-12.5, 12.5, 30, 41.3), 0, 21))
    p.append(part(s.box(-8, 8, 33, 40.6), 21, 25))
    # The curved colonnades that close the side courts.
    for ca, d0 in ((-37.2, 180), (37.2, 0)):
        p.append(part(s.arc(ca, -2.75, 11.8, 14.8, d0 - 56, d0 + 56, 16), 0, 10))

    # The corner towers: a square shaft, an open octagonal stage, a dome and its finial.
    for a in (-47.5, 47.5):
        for o in (-29.3, 29.3):
            p.append(part(s.box(a - 5, a + 5, o - 5, o + 5), 0, 25))
            p.append(part(s.circle(a, o, 4.2, 8), 25, 31))
            p.append(part(s.circle(a, o, 3.6, 16), 31, 36.5, 5.5, 'dome'))
            p.append(part(s.circle(a, o, 0.6, 8), 36.5, 38))

    # Low domes on the wing roofs (north-west, north-east, south-east).
    for a, o in ((-30.5, -21.2), (30.5, -21.2), (30.5, 21.5)):
        p.append(part(s.circle(a, o, 4.2, 16), 18.5, 21))
        p.append(part(s.circle(a, o, 4.0, 16), 21, 26, 5, 'dome'))

    # The central dome: an octagon, its sculptured attic, the colonnaded drum, the dome, the lantern, the angel.
    p.append(part(s.circle(0, 0, 17, 8), 0, 23))
    p.append(part(s.circle(0, 0, 14.5, 8), 23, 28.5))
    p.append(part(s.circle(0, 0, 12.8, 24), 28.5, 36.3))
    p.append(part(s.circle(0, 0, 10.5, 24), 36.3, 45.5, 9.2, 'dome'))
    p.append(part(s.circle(0, 0, 2.2, 12), 45.5, 51.5, 2.0, 'dome'))
    p.append(part(s.box(-0.8, 0.8, -0.8, 0.8), 51.5, 56))
    # The four chhatris on the diagonals round the drum.
    for a in (-13, 13):
        for o in (-12.6, 12.6):
            p.append(part(s.circle(a, o, 2.8, 8), 23, 26))
            p.append(part(s.circle(a, o, 2.6, 12), 26, 29.5, 3.5, 'dome'))

    # Its mark: the north front, the angel on the dome between the corner towers, the great arch below.
    mark = ['.....#.....',
            '.....#.....',
            '#...###...#',
            '#..#####..#',
            '##.#####.##',
            '##.#####.##',
            '###########',
            '##.#...#.##',
            '####...####',
            '####...####',
            '###########']
    # Seen from the north gardens and Queen's Way: the camera looks south-south-west at the entrance front.
    return {'o': [terrace], 'p': p, 'v': 190, 'g': mark}
