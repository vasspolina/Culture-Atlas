"""Musee Yves Saint Laurent Marrakech, Rue Yves Saint Laurent (Studio KO: Karl Fournier and Olivier Marty; opened 2017).

Sources: OpenStreetMap's footprint of the museum (way 672043449), which the Esri satellite view confirms, including the
round courtyard and the funnel-shaped entrance from the street; photographs of the street front (Wikimedia Commons,
"Architetti studio ko, museo YSL a Marrakech.jpg") and of the round courtyard ("YSL 01 Eingangsportal.jpg"); Dezeen's
photographs of 20 October 2017 (the street front, and the north corner from the junction); Architectural Record's
description. Published: two storeys, the most the local rules allow; about 4,000 m2 of floor; a blind perimeter wall
on a terrazzo base 2.3 m (7 1/2 ft) high with terracotta brick above. Estimated from the photographs, scaled by that
base: the big lace-brick cube on the north-west side 7.7 m; the low lace bands along the street and the curved
corner wing 5 m; the tall plain block south-east of the entrance about 10 m, its street face set about 3 m back and
swept down to the base in a concave curve at its south-east end; the walls round the courtyard about 7.5 m, leaning
out as they rise (about 5.3 m radius at the ground, 6.5 m at the top). The heights of the blocks at the back (7 m)
are guesses; no photograph shows them. The open court south of the round one (trees in the satellite view) is left
open. `along` runs south-south-east down Rue Yves Saint Laurent from the north corner of the street front; `out`
runs from the street front into the building, to the west-south-west. The street front is at out = 0.
"""
import math


def draw(h):
    s = h.site(152, 31.6427875, -8.0031664)      # the north corner of the street front
    part = h.part
    p = []

    def poly(pts, base, top):
        p.append(part(s.ring(pts), base, top))

    def arc(ca, co, r, th0, th1, n=10):
        return [(ca + r * math.cos(math.radians(th0 + (th1 - th0) * i / n)),
                 co + r * math.sin(math.radians(th0 + (th1 - th0) * i / n))) for i in range(n + 1)]

    # The curved corner wing at the north corner: a lace-brick band to 5 m, rounded where the street turns.
    poly([(13, 0), (13, 9.6), (0.3, 9.6)] + arc(6, 6, 6, 180, 270), 0, 5.0)
    # The lace-brick step behind it, and the big lace-brick cube on the north-west side.
    p.append(part(s.box(8, 13, 3, 9.6), 0, 6.3))
    poly([(-3.4, 9.7), (9, 9.7), (9, 42.8), (-1.7, 43.1)], 0, 7.7)
    # The entrance: a funnel from the street to the round courtyard, the lace band carried over its mouth.
    poly([(13, 0.3), (13.9, 4.4), (16.1, 6.5), (16.1, 7.5), (13, 7.5)], 0, 5.0)
    poly([(22.3, 0.3), (22.3, 7.5), (17.9, 7.5), (17.8, 6.6), (20.6, 4.8)], 0, 5.0)
    p.append(part(s.box(13, 22.3, 0.3, 2.2), 2.9, 5.0))
    # South-east of the entrance: the low lace band in front, the tall plain block behind it.
    p.append(part(s.box(22.3, 30, 0.3, 3.2), 0, 5.0))
    p.append(part(s.box(22.3, 39.6, 3, 37), 0, 10.0))
    # At its south-east end the tall block's face sweeps down to the base in a concave curve (centre at 5.6 m).
    p.append(part(s.box(30, 39.6, 0.3, 3.2), 0, 2.6))
    for z0, z1 in ((2.6, 3.2), (3.2, 3.8), (3.8, 4.4), (4.4, 5.0), (5.0, 5.6)):
        front = math.sqrt(max(0.0, 9 - (5.6 - (z0 + z1) / 2) ** 2))
        p.append(part(s.box(30, 39.6, round(front, 2), 3.2), z0, z1))
    # Round the courtyard: three pieces (the entrance passage between the first two), in four bands whose inner
    # radius widens as they rise, as the brick walls lean outward.
    ca, co = 16.7, 20.0
    a0, a1, o0, o1 = 9, 22.3, 7.5, 28
    for z0, z1, r in ((0, 3.0, 5.3), (3.0, 4.5, 5.6), (4.5, 6.0, 6.0), (6.0, 7.5, 6.5)):
        tl = 180 + math.degrees(math.acos((ca - 16) / r))     # where the circle meets the passage's sides
        tr = 360 - math.degrees(math.acos((18 - ca) / r))
        poly([(a0, o0), (16, o0)] + arc(ca, co, r, tl, 180) + [(a0, co)], z0, z1)
        poly([(18, o0), (a1, o0), (a1, co)] + arc(ca, co, r, 360, tr), z0, z1)
        poly([(a1, co), (a1, o1), (a0, o1), (a0, co)] + arc(ca, co, r, 180, 0, 16), z0, z1)
    # The back: a strip beside the cube and one along the south-west side; the court between is open.
    p.append(part(s.box(9, 12, 28, 37), 0, 7.0))
    poly([(9, 37), (36.7, 37), (36.7, 41.9), (9, 42.8)], 0, 7.0)
    # The ground, as OpenStreetMap outlines it (the entrance funnel and the courtyard left open on one side).
    o = [[-8.0035761, 31.6426192], [-8.0032734, 31.6427732], [-8.0032495, 31.6427459], [-8.0031664, 31.6427875],
         [-8.0031044, 31.6426831], [-8.0031387, 31.6426589], [-8.0031476, 31.6426325], [-8.0032064, 31.642607],
         [-8.0032462, 31.6426256], [-8.0032822, 31.6426278], [-8.0033102, 31.6426071], [-8.0033285, 31.642573],
         [-8.0033091, 31.6425333], [-8.003266, 31.6425188], [-8.0032168, 31.6425276], [-8.0032001, 31.6425533],
         [-8.0031968, 31.6425916], [-8.0031396, 31.642619], [-8.0031087, 31.6426042], [-8.0030583, 31.6426093],
         [-8.0029726, 31.6424723], [-8.0033127, 31.6423148], [-8.0033282, 31.6423403], [-8.0033749, 31.6423199],
         [-8.0035761, 31.6426192]]
    # Its mark: the street front, the tall block at the left, the low lace band, the entrance and the curved wing.
    mark = ['######.....',
            '######.....',
            '######.....',
            '#########..',
            '##########.',
            '###########',
            '########..#',
            '########..#']
    # Seen from Rue Yves Saint Laurent: the camera looks south-west at the street front.
    return {'o': [o], 'p': p, 'v': 235, 'g': mark}
