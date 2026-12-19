"""Houston Grand Opera: the Wortham Theater Center, Houston (Eugene Aubry of Morris Architects, opened 1987).

The opera's house, which it shares with Houston Ballet: a red-brick block of two halves. The north half (Brown and Cullen
Theaters) fills the block between Preston Street, Smith Street and Buffalo Bayou. A narrower neck crosses Prairie
Street, which runs through underneath, and ends in the front block on the Texas Avenue plaza. That block holds the
glass entry arch. OpenStreetMap maps the outline well (way 54044832, "Wortham Theatre Center", 33 m), and the outline is
kept as it is. The heights are set from photographs (Wikimedia Commons: the arch front from the plaza, the plaza and
Smith Street front from the corner, the bayou side from the Buffalo Bayou trail) and from Esri satellite imagery.
Published: the glass archway is 88 ft (27 m) tall (Wikipedia). Estimated: the main roof at 33 m (as OpenStreetMap
gives it, and as the arch photograph matches: the parapet sits about a fifth above the arch). The imagery shows a raised
stage house over the Brown Theater's stage, about 43 by 22 m, set in from the Preston Street side, with a roof estimated
at 42 m from its shadow. It also shows a sunken court in the north-west corner, about 20 by 18 m, its floor estimated
at 25 m. Prairie Street's opening under the neck is estimated at 7 m high. The arch frame's 1.5 m projection is also
an estimate.

`along` runs east-south-east (125.5 degrees) along Preston Street and the arch front. `out` runs south-south-west,
from Preston Street (out = -55) to the arch front on the Texas Avenue plaza (out = 75).
"""
import math


def draw(h):
    s = h.site(125.5)
    part = h.part
    # OpenStreetMap way 54044832, as mapped (there is no file for it in tools/by_hand/mapped/).
    o = [[[-95.365735, 29.76402], [-95.365027, 29.763591], [-95.364958, 29.763549], [-95.365463, 29.762942],
          [-95.365659, 29.763069], [-95.36567, 29.763056], [-95.365701, 29.763019], [-95.36577, 29.762936],
          [-95.365775, 29.76293], [-95.365798, 29.762903], [-95.36577, 29.762825], [-95.365884, 29.762682],
          [-95.36634, 29.762968], [-95.36624, 29.763102], [-95.366164, 29.763116], [-95.366149, 29.763135],
          [-95.366087, 29.763214], [-95.366038, 29.763276], [-95.366023, 29.763296], [-95.366219, 29.763405],
          [-95.365735, 29.76402]]]
    top = 33.0
    p = []
    # The north half, around the sunken court in its north-west corner.
    p.append(part(s.box(-52.3, 39.0, -55.0, -30.0), 0, top))
    p.append(part(s.box(-52.3, 39.0, -12.0, 28.4), 0, top))
    p.append(part(s.box(-52.3, -49.0, -30.0, -12.0), 0, top))
    p.append(part(s.box(-29.0, 39.0, -30.0, -12.0), 0, top))
    p.append(part(s.box(-49.0, -29.0, -30.0, -12.0), 0, 25.0))
    # The Brown Theater's stage house, rising over the roof.
    p.append(part(s.box(-10.0, 33.0, -43.0, -21.0), top, 42.0))
    # The neck: over Prairie Street on a 7 m opening, then down to the ground.
    p.append(part(s.box(-28.0, 15.0, 28.4, 44.0), 7.0, top))
    p.append(part(s.box(-28.0, 15.0, 44.0, 52.0), 0, top))
    # The front block on the plaza.
    p.append(part(s.box(-32.3, 22.3, 52.0, 75.0), 0, top))
    # The arch frame standing 1.5 m proud of the front: two piers, then the arch itself in steps.
    c, r_out, r_in, spring = -4.8, 12.8, 8.8, 15.2
    p.append(part(s.box(c - r_out, c - r_in, 75.0, 76.5), 0, spring))
    p.append(part(s.box(c + r_in, c + r_out, 75.0, 76.5), 0, spring))
    steps = 6
    for i in range(steps):
        z0 = spring + (28.0 - spring) * i / steps
        z1 = spring + (28.0 - spring) * (i + 1) / steps
        zm = (z0 + z1) / 2 - spring
        w_out = math.sqrt(max(0.0, r_out ** 2 - zm ** 2))
        w_in = math.sqrt(r_in ** 2 - zm ** 2) if zm < r_in else 0.0
        if w_in > 0.3:
            p.append(part(s.box(c - w_out, c - w_in, 75.0, 76.5), round(z0, 2), round(z1, 2)))
            p.append(part(s.box(c + w_in, c + w_out, 75.0, 76.5), round(z0, 2), round(z1, 2)))
        else:
            p.append(part(s.box(c - w_out, c + w_out, 75.0, 76.5), round(z0, 2), round(z1, 2)))
    # Its mark: the brick front with the great arch in it.
    mark = ['###########',
            '####...####',
            '###.....###',
            '###.....###',
            '###.....###',
            '###.....###',
            '###.....###']
    # Seen from the corner of Texas Avenue and Smith Street: the arch front and the long Smith Street side.
    return {'o': o, 'p': p, 'v': 15, 'g': mark}
