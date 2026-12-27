"""Aboa Vetus Ars Nova, Itäinen Rantakatu 4-6, Turku: the Rettig palace and the museum's modern entrance wing.

The palace was finished in 1928 for Hans von Rettig, owner of the tobacco company; the museums opened in it in 1995
(Wikipedia, meer.com). It is a plastered block of four storeys with a flat, balustraded roof, a smaller top storey, a
round two-storey bay towards the river and lower terraces on the garden sides. The modern wing, low and flat-roofed, has a
concrete canopy on round columns beside the bay.

Sources: OpenStreetMap way 88509262 for the plan; the museum's own photograph from the river street (avan.fi), a
photograph of the gate side on Hämeenkatu (waymarking.com), Esri satellite imagery. No height is published: they are worked
out from the first photograph with the people in it and the mapped width of the bay as the scale, good to about 1 m. The
length of the top storey and the height of the short north-east wing are guesses. The ruins are below ground.

`along` runs north-east, `out` runs south-east, away from the river.
"""
import math


def draw(h):
    s = h.site(56.0, 60.449722, 22.273611)
    part, box = h.part, s.box
    p = []
    # The round bay: a plinth, the rusticated ground floor, the glazed floor over it, the roof's edge.
    ca, co, r = -6.6, -4.8, 7.1
    p.append(part(s.arc(ca, co, 0.0, r + 0.9, 180, 360), 0, 0.9))
    p.append(part(s.arc(ca, co, 0.0, r, 180, 360), 0, 5.9))
    p.append(part(s.arc(ca, co, 0.0, r - 0.4, 180, 360), 5.9, 10.3))
    p.append(part(s.arc(ca, co, 0.0, r + 0.3, 180, 360), 10.3, 10.8))
    # The two-storey base with roof terraces at both ends, behind the bay and towards Hämeenkatu.
    p.append(part(box(-15.7, 0.1, -4.9, 34.6), 0, 10.2))
    p.append(part(box(-15.7, 0.1, -4.9, -4.5), 10.2, 11.0))
    p.append(part(box(-15.7, 0.1, 34.2, 34.6), 10.2, 11.0))
    # The one-storey terrace on the garden side, and its corner that runs up to the bay.
    p.append(part(box(-19.7, -15.7, -0.7, 34.6), 0, 5.3))
    p.append(part(box(-21.9, -13.6, -5.2, -0.7), 0, 5.3))
    # The main block to its cornice, the parapet, the top storey and the chimney.
    p.append(part(box(-15.7, 0.1, 0.0, 30.0), 10.2, 14.2))
    p.append(part(box(-16.2, 0.6, -0.5, 30.5), 14.2, 14.7))
    p.append(part(box(-15.7, 0.1, 0.0, 30.0), 14.7, 15.6))
    p.append(part(box(-11.8, -3.8, 5.0, 25.0), 15.6, 18.2))
    p.append(part(box(-12.2, -3.4, 4.6, 25.4), 18.2, 18.5))
    p.append(part(box(-8.8, -6.8, 13.0, 15.5), 18.5, 19.8))
    # The short wing on the courtyard side.
    p.append(part(s.ring([(0.1, 12.6), (8.6, 12.6), (8.7, 27.5), (6.7, 27.5), (6.7, 30.0), (0.1, 30.0)]), 0, 7.5))
    # The modern wing: the hall that widens towards the courtyard.
    p.append(part(s.ring([(4.0, -15.8), (8.4, -15.8), (8.4, -20.0), (14.9, -20.0), (14.9, -14.8), (11.7, -12.8), (19.4, -0.5),
                          (22.2, 4.1), (8.6, 12.6), (0.6, -4.9), (4.0, -4.9)]), 0, 7.4))
    # The lower blank wall block on the street, with the museum's name.
    p.append(part(s.ring([(8.4, -20.0), (8.5, -27.7), (15.1, -31.3), (14.9, -20.0)]), 0, 5.3))
    # The canopy over the steps, on two round columns.
    p.append(part(box(2.9, 8.4, -24.8, -15.8), 6.5, 7.5))
    p.append(part(box(3.6, 8.4, -19.5, -15.8), 0, 1.3))
    p.append(part(s.circle(3.8, -23.6, 0.5, 12), 0, 6.5))
    p.append(part(s.circle(3.8, -19.2, 0.5, 12), 0, 6.5))
    bay = [(ca + r * math.cos(math.radians(d)), co + r * math.sin(math.radians(d))) for d in range(180, 361, 20)]
    outline = [(-21.9, -0.7), (-21.9, -5.2)] + bay + [(2.9, -4.9), (2.9, -24.8), (8.4, -24.8), (8.5, -27.7), (15.1, -31.3),
               (14.9, -14.8), (11.7, -12.8), (19.4, -0.5), (22.2, 4.1), (8.6, 12.6), (8.7, 27.5), (6.7, 27.5), (6.7, 30.0),
               (0.1, 30.0), (0.1, 34.6), (-19.7, 34.6), (-19.7, -0.7)]
    mark = ['......##...',
            '....#####..',
            '...#######.',
            '...#.#.#.#.',
            '...#######.',
            '..########.',
            '#####.#.#..',
            '#####.#.###',
            '#.#.#######',
            '#.#.##.#.##']
    # From the river street, as in the museum's photograph.
    return {'o': [s.ring(outline)], 'p': p, 'v': 168, 'g': mark}
