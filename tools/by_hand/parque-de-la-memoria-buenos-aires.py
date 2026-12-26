"""Parque de la Memoria, Buenos Aires: the Monument to the Victims of State Terrorism, four long walls of names cut in a
zigzag through a grass hill by the river, and the park's exhibition hall, the Sala PAyS, set into the same cut.

By Baudizzone, Lestard and Varas with Claudio Ferrari and Daniel Becker; the monument opened in 2007 (parquedelamemoria.org.ar and
the national decree). OpenStreetMap maps neither walls nor hall, so the plan is traced from the Esri satellite view, to about a
metre. Shapes are from the park's own photographs (an aerial view from the south and the hall's front) and from Wikimedia
Commons. No height is published: the walls (2 to 5 m, the first tallest at the river end) and the hall (4 m to the eaves) are
scaled from people beside them and from the shadows. They are heights above the path at the foot of each wall: the grass
hill, up which the paths climb, is not drawn, nor are the sculptures, the paths' low kerbs and the glass gatehouse.
The pin lies about 500 m north-west of the monument. `along` runs east, `out` south.
"""
import math


def draw(h):
    s = h.site(90, -34.5412, -58.4362)
    p, outline = [], []

    def wall(e0, n0, h0, e1, n1, h1, t=1.2):      # from one end to the other, in metres east and north, with the height at each
        d = math.hypot(e1 - e0, n1 - n0)
        x, y = -(n1 - n0) / d * t / 2, (e1 - e0) / d * t / 2
        r = s.ring([(e0 + x, -(n0 + y)), (e1 + x, -(n1 + y)), (e1 - x, -(n1 - y)), (e0 - x, -(n0 - y))])
        lo, hi = min(h0, h1), max(h0, h1)
        if h0 == h1:
            p.append(h.part(r, 0, hi))
        else:
            de, dn = (e1 - e0, n1 - n0) if h1 < h0 else (e0 - e1, n0 - n1)
            p.append([[r], 0, hi, round(hi - lo, 2), 'skillion', round(math.degrees(math.atan2(de, dn)) % 360, 1), 0])
        outline.append(r)

    # The four walls of names, from the river to the avenue.
    wall(-84.8, 110.0, 5.0, -26.6, 42.5, 2.0)
    wall(-67.0, 26.9, 2.2, -5.8, -2.3, 3.6)
    wall(-28.9, -1.4, 2.4, -92.4, -25.4, 4.5)
    wall(-70.8, -36.1, 3.0, 13.0, -77.4, 3.0)
    # The wall that holds the hill back on the west side of the hall's forecourt.
    wall(-112.0, 117.0, 1.0, -80.5, 31.5, 3.6, 0.7)

    # The hall: a leaning four-sided plan, glass walls under a low metal roof that rises from its gutter.
    c = [(-88.3, 64.0), (-70.3, 78.0), (-42.3, 47.5), (-78.3, 34.0)]
    m = [sum(q[i] for q in c) / 4 for i in (0, 1)]
    for f, z0, z1 in ((0.97, 0, 3.5), (1.0, 3.5, 4.1), (0.86, 4.1, 4.7), (0.72, 4.7, 5.2)):
        p.append(h.part(s.ring([(m[0] + (e - m[0]) * f, -(m[1] + (n - m[1]) * f)) for e, n in c]), z0, z1))
    outline.append(s.ring([(e, -n) for e, n in c]))
    mark = ['##.........',
            '.##........',
            '..##.......',
            '...###.....',
            '......###..',
            '.......####',
            '....####...',
            '.####......',
            '..###......',
            '.....###...',
            '........###']
    # Seen from above the avenue, looking to the river, as in the park's own aerial photograph.
    return {'o': outline, 'p': p, 'v': 345, 'g': mark}
