"""Mestrovic Pavilion, Trg zrtava fasizma 16, Zagreb: the home of the Croatian Society of Fine Artists (Ivan Mestrovic,
built 1934 to 1938).

A round white building: a stepped plinth, a ring of plain square pillars, a smooth stone drum resting on them with the
gallery wall set back behind, and a shallow roof with a low glass dome that hides behind the drum's edge.

Measured: the outer circle, 20 m in radius, from OpenStreetMap (way 587748701); the roof's edge and the dome's width (about
10.5 m in radius), from satellite imagery. OpenStreetMap's 16.75 m for the top is marked there as a guess; the photographs
bear it out. Estimated from the straight view up the southern path: the pillars to 9.8 m, the drum's edge at 14.2 m, 36
pillars (from their spacing of about 3.4 m), the gallery wall at 16 m. The roof's slope and the dome's rise are read off two
photographs of a detailed scale model. Seen: the south front, the model from the side and above, satellite.

`along` runs north, `out` runs east, from the centre of the circle.
"""
import math


def draw(h):
    s = h.site(0, h.pin[0], h.pin[1] - 1.05 / (111320 * math.cos(math.radians(h.pin[0]))))
    part = h.part
    p = [part(s.circle(0, 0, 22.6, 48), 0, .6), part(s.circle(0, 0, 21.4, 48), .6, 1.2)]
    # The gallery wall behind the pillars.
    p.append(part(s.circle(0, 0, 16, 48), 1.2, 9.8))
    # The pillars, none on the axis.
    for i in range(36):
        t = math.radians(10 * i + 5)
        c, d = math.cos(t), math.sin(t)
        p.append(part(s.ring([(r * c - w * d, r * d + w * c) for r, w in ((18.7, -.5), (19.8, -.5), (19.8, .5), (18.7, .5))]), 1.2, 9.8))
    # The drum and its rim, then the roof inside it rising to the dome and its cap.
    p.append(part(s.circle(0, 0, 20, 60), 9.8, 13.3))
    p.append([[s.circle(0, 0, 20, 60), s.circle(0, 0, 18.6, 60)], 13.3, 14.2, 0, '', None, 0])
    p.append(part(s.circle(0, 0, 14.5, 48), 13.3, 13.9))
    p.append(part(s.circle(0, 0, 11.3, 48), 13.9, 14.4))
    p.append(part(s.circle(0, 0, 10.5, 48), 14.4, 16.3, 1.9, 'dome'))
    p.append(part(s.circle(0, 0, 1.7, 20), 16.1, 16.75, .4, 'cone'))
    # The drum on its pillars.
    mark = ['....###....',
            '.#########.',
            '###########',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [s.circle(0, 0, 22.6, 48)], 'p': p, 'v': 0, 'g': mark}
