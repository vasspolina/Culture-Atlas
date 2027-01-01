"""Mémorial Pierre Savorgnan de Brazza, Brazzaville (opened 2006): a white marble rotunda under a flat roof with a
glass dome in the middle, ringed by tall columns, and a pedimented portico on columns facing the statue to the
north-north-west.

The plan is OpenStreetMap's (way 370986946, named for the memorial): a circle of 34 m across with the portico, 12 m
wide there and drawn 14 m as the photographs show it, on its north side; an Esri aerial picture shows the same and the dome, about 12 m across. Photographs of the
front and the east side (image search: the memorial's own site, adiac-congo.com, iStock, travel pages) give the rest.
No height is published: the wall was read from the entrance, whose glass door stands under an arched window about six
doors high, and from the width of the drum in a square-on picture: about 13 m to the top of the columns, 16 m to the
top of the two roof bands, the pediment about 18 m, the dome about 20.5 m. The number of columns round the drum (20)
is an estimate. The back was not seen and is drawn like the sides.
`along` runs east-north-east with the portico front (78 degrees), `out` runs south-south-east, to the back.
"""
import math


def draw(h):
    s = h.site(78, -4.278512, 15.27938)
    part = h.part
    p = [
        # The steps, the drum behind the columns, the two roof bands.
        part(s.circle(0, 0, 17.6), 0, 0.8),
        part(s.circle(0, 0, 14.2), 0.8, 13),
        part(s.circle(0, 0, 17), 13, 14.6),
        part(s.circle(0, 0, 16.2), 14.6, 16),
        # The glass dome on its low ring.
        part(s.circle(0, 0, 6.4, 24), 16, 16.6),
        part(s.circle(0, 0, 6, 24), 16.6, 20.5, 3.9, 'dome'),
        # The portico: steps, entablature, pediment.
        part(s.box(-8, 8, -25, -14), 0, 0.4),
        part(s.box(-7, 7, -23, -14), 0.4, 0.8),
        part(s.box(-7, 7, -21, -12), 13, 15),
        [[s.box(-7.5, 7.5, -21.5, -12)], 15, 18, 3, 'gabled', None, 1],
    ]
    # The columns round the drum, left out where the portico stands.
    for k in range(20):
        t = math.radians(k * 18 + 9)
        a, o = 15.9 * math.cos(t), 15.9 * math.sin(t)
        if o < -13 and abs(a) < 8:
            continue
        p.append(part(s.circle(a, o, 0.5, 8), 0.8, 13))
    # The portico's columns: pairs at the corners, two between, a pair each side behind.
    for a, o in [(-6.4, -20.4), (-5, -20.4), (5, -20.4), (6.4, -20.4), (-2, -20.4), (2, -20.4),
                 (-6.4, -17.6), (6.4, -17.6)]:
        p.append(part(s.circle(a, o, 0.5, 8), 0.8, 13))
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [s.circle(0, 0, 17), s.box(-7.5, 7.5, -21.5, -12)], 'p': p, 'v': 168, 'g': mark}
