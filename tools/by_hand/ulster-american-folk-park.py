"""Ulster American Folk Park, Omagh: the museum building at the gate of the open-air park, with the visitor centre and the Emigrants
exhibition, which holds the full-size ship and dockside.

The visitor centre is three round, flat-roofed pavilions run together; the middle one carries a glazed cone, and the entrance porch stands on
its west side. Behind them a long plain hall holds the exhibition, its south end cut at a slant to meet the pavilions.
Plan: OpenStreetMap's outlines and four dated aerials (Esri), which agree within a metre; the roofs also from a drone photograph (Gordon Dunn,
2017). Heights: the porch, 3.5 m, is scaled from its doors in a straight-on photograph, and the pavilions, 3.9 m, from the same.
A guess: the hall (eaves 6.6 m, ridge 8 m), which no photograph found shows from the ground; its shadow is about twice as long as the pavilions'.
Left out: the historic houses brought to the park, which stand along its paths, the sheds beside the centre and the plant on its roof.
`along` runs east (bearing 95), `out` south, from 54.65966 N, 7.3344 W; the record's pin lies about 55 m from the visitor centre.
"""
import math


def draw(h):
    s = h.site(95, 54.65966, -7.3344)
    ring = lambda pts, base, top, roof=0, shape='': h.part(s.ring(pts), base, top, roof, shape)
    disc = lambda a, o, r, base, top, roof=0, shape='': h.part(s.circle(a, o, r), base, top, roof, shape)

    # The three pavilions, the glazed cone, the porch
    p = [disc(-8.4, 9.9, 7.2, 0, 3.9), disc(-4.1, 28, 8.6, 0, 3.9), disc(-13.5, 43.2, 6.4, 0, 3.9)]
    p += [disc(-4.1, 28, 3.7, 3.9, 4.4), disc(-4.1, 28, 3.5, 4.4, 6, 1.6, 'cone'), h.part(s.box(-15.9, -11.5, 25.6, 30.4), 0, 3.5)]
    # What joins them: the roof between the first two and the hall, and the lower back rooms
    p.append(ring([(-6, 15), (-1.6, 9), (5.5, 14.3), (1.5, 20.6), (-5, 20.6)], 0, 3.6))
    p.append(ring([(1.5, 20.6), (5, 17.5), (6.2, 24), (4.6, 33), (.5, 38.4), (-8, 41), (-10, 35)], 0, 3.1))
    # The exhibition hall: the long shed, its slanted south end, the wider block at the north
    p += [ring([(-9, -45.3), (9.3, -45.3), (9, 1.3), (-8.6, 1.3)], 0, 8, 1.4, 'gabled'), ring([(-5.2, 1.3), (9, 1.3), (8.8, 9.5), (5.7, 14.4), (-1.6, 7.5)], 0, 6.8)]
    p += [h.part(s.box(9.3, 10.7, -45.3, -40.7), 0, 6), h.part(s.box(-6.8, 4.8, -47.7, -45.3), 0, 6)]

    arc = lambda a, o, r, d0, d1: [(a + r * math.cos(math.radians(d0 + (d1 - d0) * i / 10)), o + r * math.sin(math.radians(d0 + (d1 - d0) * i / 10))) for i in range(11)]
    o = [(-9, -45.3), (-6.8, -45.3), (-6.8, -47.7), (4.8, -47.7), (4.8, -45.3), (10.7, -45.3), (10.7, -40.7), (9.3, -40.7), (9, 1.3), (8.8, 9.5), (5.7, 14.4), (5, 17.5)]
    o += [(6.2, 24), (4.6, 33), (.5, 38.4)] + arc(-13.5, 43.2, 6.4, -20, 265) + [(-11.5, 34), (-11.8, 30.4), (-15.9, 30.4), (-15.9, 25.6), (-12, 25.6), (-9, 19)]
    o += arc(-8.4, 9.9, 7.2, 105, 268) + [(-8.6, 1.3)]
    # From above: the long hall and the three round pavilions, the middle one with its lantern.
    mark = ['######.....',
            '######.....',
            '######.....',
            '######.....',
            '.#####.....',
            '###.##.....',
            '####.......',
            '..####.....',
            '..#..#.....',
            '..####.....',
            '###........']
    return {'o': [s.ring(o)], 'p': p, 'v': 62, 'g': mark}
