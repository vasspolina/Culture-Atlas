"""Hiroshima Museum of Art by Nikken Sekkei (1978): a round main hall under a copper roof, inside a low white frame.

In the Central Park. From photographs of the hall from the south and of the whole from the air (the museum's own site;
the prefecture's page gives architect and date), two satellite pictures and the city's 3D model (Project PLATEAU, 2024),
whose measured roofs give the heights: hall wall 7.1 m, its shallow cone 8.8 m, the copper lantern 11.7 m at the rim and
12.6 m at the top, the frame 4 m, the links from it to the hall 3 m. The outline and the courts are OpenStreetMap's.
Estimated: the depth of the doorway and the steps.
`along` runs east-south-east (107 degrees), `out` runs south, to the entrance; the ground is drawn flat.
"""
import math


def draw(h):
    s = h.site(107, 34.398669444, 132.458061111)
    c = (3.8, -3.1)
    n = 48
    # The hall's wall, open at the door (south) in a slot 5 m wide and 3 m deep.
    wall = [(c[0] + 18 * math.sin(t), c[1] + 18 * math.cos(t)) for t in (math.asin(2.5 / 18) + (2 * math.pi - 2 * math.asin(2.5 / 18)) * i / n for i in range(n + 1))]
    wall += [(c[0] - 2.5, c[1] + 14.8), (c[0] + 2.5, c[1] + 14.8)]
    p = [
        # The frame: north and south wings and the two side passages.
        h.part(s.ring([(-21.8, -34.1), (-2.9, -34.4), (-2.9, -39.3), (28.7, -39.1), (28.7, -28.1), (-1.1, -28.1), (-1.1, -25.3), (-21.8, -25)]), 0, 4),
        h.part(s.ring([(-21, 33.5), (10.4, 33.6), (10.4, 27.6), (28.2, 27.6), (27.8, 39.9), (15.8, 40), (15.8, 47.9), (-20.9, 47.9)]), 0, 4),
        h.part(s.ring([(-21.7, -25), (-18.2, -25), (-18.1, 33.5), (-21.1, 33.5)]), 0, 4),
        h.part(s.ring([(25.6, -28.1), (28.6, -28.1), (28.2, 27.6), (25.3, 27.6)]), 0, 4),
        # Links from the frame to the hall, north, west and east.
        h.part(s.box(1.8, 4.9, -28.1, -20), 0, 3),
        h.part(s.box(-18.1, -13, -4.2, -1.3), 0, 3),
        h.part(s.box(20.5, 25.5, -3.8, -1.7), 0, 3),
        # The hall, its lintel over the door, the steps, the cone and the lantern.
        h.part(s.ring(wall), 0, 7.1),
        h.part(s.box(1.3, 6.3, 11.7, 14.6), 5.9, 7.1),
        h.part(s.box(-0.7, 8.3, 14, 17), 0, 0.6),
    ]
    p += [h.part(s.circle(*c, 17.4 - 2.2 * i, 40), 7.1 + 0.34 * i, 7.1 + 0.34 * (i + 1)) for i in range(5)]
    p += [h.part(s.circle(*c, 6.6 - 0.36 * i, 30), 8.8 + 0.58 * i, 8.8 + 0.58 * (i + 1)) for i in range(5)]
    p.append(h.part(s.circle(*c, 3, 8), 11.7, 12.6))                # the skylight on its flat top
    o = [(-2.9, -34.4), (-21.8, -34.1), (-20.9, 47.9), (15.8, 47.9), (15.8, 40), (27.8, 39.9), (28.7, -39.1), (-2.9, -39.3)]
    mark = ['....###....',
            '...#####...',
            '.#########.',
            '###########',
            '####...####',
            '####...####',
            '####...####']
    return {'o': [s.ring(o)], 'p': p, 'v': 17, 'g': mark}
