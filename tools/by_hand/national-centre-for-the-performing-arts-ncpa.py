"""National Centre for the Performing Arts (the "Giant Egg"), West Chang'an Avenue, Beijing (Paul Andreu, ADP;
built December 2001 to July 2007, opened December 2007).

One shell over the opera house, concert hall and theatre: half an ellipsoid of titanium panels split from north to
south by a band of glass that widens towards the water, standing in a lake and entered by an 80 m passage under it, so
nothing else stands above ground. Sources: the building's Wikipedia article (long axis 212.20 m east-west, short axis
143.64 m north-south, height 46.285 m: published) and the photographs on it (Wikimedia Commons: "National Centre for the
Performing Arts.jpg", from the lake's edge, and "National Centre for the Performing Arts and Great Hall of the People.jpg",
at night), which show the shell rising almost upright out of the water for a few metres before it curves over; that
upright band (4 m) is estimated from them. The shell's middle is the middle of OpenStreetMap's outline, which is drawn
about 5 m wider than the published axes all round; the plan here keeps the published axes. `along` runs east along the
long axis from the shell's middle, `out` runs south.
"""
import math


def ellipse(s, a, b, n=48):
    return s.ring([(a * math.cos(2 * math.pi * i / n), b * math.sin(2 * math.pi * i / n)) for i in range(n)])


def draw(h):
    s = h.site(90, 39.903342, 116.383547)
    part = h.part
    a, b, top = 212.20 / 2, 143.64 / 2, 46.285
    ring = ellipse(s, a, b)
    p = []
    # The shell's foot, rising almost upright from the lake.
    p.append(part(ring, 0, 4.0))
    # The shell: one ellipsoidal dome over the whole plan, its crown at 46.285 m.
    p.append(part(ring, 4.0, top, top - 4.0, 'dome'))
    # Its mark: the egg on its reflection line, the glass band opening down the middle.
    mark = ['...#####...',
            '.####.####.',
            '####...####',
            '###.....###',
            '##.......##',
            '###########']
    # Seen from Chang'an Avenue to the north, across the lake, the long side with the glass band facing: looking south.
    return {'o': [ring], 'p': p, 'v': 180, 'g': mark}
