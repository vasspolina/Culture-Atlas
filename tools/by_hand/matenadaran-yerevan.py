"""Matenadaran, the Mesrop Mashtots Institute of Ancient Manuscripts, Yerevan: the basalt block at the head of Mashtots
Avenue (Mark Grigorian, 1945 to 1957) and the research building beside it (Arthur Meschian, 2011).

Position and plan: OpenStreetMap relation 20960090 (ways 48277829 and 168360076), checked against the satellite view
(Esri World Imagery). Photographs seen (Wikimedia Commons): "Matenadaran aerial 2023.jpg" and "Matenadaran facade
2023.jpg" (the front, from the south-west), "Matenadaran new building aerial.jpg" (the new building, from the south).

Published: 22.4 m to the eaves of the old building (visityerevan.am); the new one has five storeys. Measured on the map:
all plans. Estimated from the photographs: the cornice to 24 m, the rooftop rooms, the arcades at 5.5 m, the steps, and
every height of the new building (long wing 18.5 m, rotunda 21.5 m, arcaded wing 13 m, garden roof 6 m).
Ground is taken as the paved court before the old front; the ramps and the statue of Mashtots lie below it, down the
slope, and are left out, as the map has no slope.

Two frames. a: `along` runs south-east (bearing 134.2) along the old front and `out` south-west to the avenue.
b: `along` runs east-north-east (bearing 63.5) along the new building and `out` south-south-east.
"""
import math


def draw(h):
    a = h.site(134.2, 40.1919, 44.52085)
    b = h.site(63.5, 40.1924614, 44.5222091)
    part = h.part
    p = []
    # The old building: a plain block, its cornice, the rooms along the back of the roof, the small glazed lantern.
    p.append(part(a.ring([(-25.1, -55.2), (-13, -55.2), (-13, -51.3), (12.4, -51.2), (12.4, -13.6), (-25.1, -13.6)]), 0, 22.4))
    p.append(part(a.box(-25.9, 13.2, -52, -12.8), 22.4, 24.0))
    for a0, a1 in ((-25, -19), (-14.5, 1.5), (6.4, 12.4)):
        p.append(part(a.box(a0, a1, -51.2, -46.5), 24.0, 27.0))
    p.append(part(a.circle(-6.3, -26, 2.2, 12), 24.0, 25.6, 1.4, 'cone'))
    # The steps to the door.
    for i in range(3):
        p.append(part(a.box(-10.5, -2.2, -13.6, -6.6 - 2 * i), 0, 0.8 + 0.8 * i))
    # The arcaded galleries on both sides of the court.
    p.append(part(a.ring([(-38.3, -21.2), (-25.1, -21.2), (-25.1, -13.6), (-33.4, -13.6), (-33.4, -3.6), (-38.3, -3.6)]), 0, 5.5))
    p.append(part(a.ring([(12.4, -23.2), (24.3, -23.2), (24.3, -3.8), (16.8, -3.8), (16.8, -13.6), (12.4, -13.6)]), 0, 5.5))
    # The new building: the long wing, with its top storey set back over the arcade, and the block at its far end.
    p.append(part(b.ring([(-4.7, -12.6), (53.6, -19.1), (53.5, 10.1), (-3.1, 16.4)]), 0, 14.0))
    p.append(part(b.ring([(-4.7, -12.6), (53.6, -19.1), (53.5, 8.6), (-3.2, 14.9)]), 14.0, 18.5))
    p.append(part(b.ring([(53.6, -17), (65.3, -17.8), (66.1, -6.6), (61.6, -6.3), (62.9, 5.9), (57.8, 6.5), (58.4, 12.1), (53.6, 12.7)]), 0, 16.5))
    # The middle: the block behind and the round tower with its colonnade and brim.
    p.append(part(b.ring([(-27, -15.3), (-14.2, -18.5), (-5.2, -18.8), (-4.7, 12), (-23.5, 12), (-25.8, -11)]), 0, 17.0))
    p.append(part(b.box(-17.5, -4.7, 4, 14), 17.0, 22.5))
    p.append(part(b.circle(-12.8, 14.6, 12.0, 32), 0, 4.0))
    p.append(part(b.circle(-12.8, 14.6, 9.0, 32), 4.0, 20.3))
    p.append(part(b.circle(-12.8, 14.6, 10.8, 32), 14.6, 15.6))
    p.append(part(b.circle(-12.8, 14.6, 11.4, 32), 20.3, 21.5))
    for d in range(5):
        t = math.radians(10 + 40 * d)
        p.append(part(b.circle(-12.8 + 10.1 * math.cos(t), 14.6 + 10.1 * math.sin(t), 0.6, 8), 4.0, 20.3))
    p.append(part(b.circle(-12.8, 17, 2.4, 8), 21.5, 23.0, 1.5, 'pyramidal'))
    # The arcaded wing towards the old building, the terrace before it and the garden roof.
    p.append(part(b.ring([(-70.4, -19.1), (-36.8, -3.3), (-25.8, -11), (-23.3, 15.3), (-66.8, -5.2)]), 0, 13.0))
    p.append(part(b.ring([(-66.8, -5.2), (-23.3, 15.3), (-21.4, 19.9), (-38.9, 15.6), (-64.6, 3.5)]), 0, 7.5))
    p.append(part(b.ring([(-79.9, -16.2), (-70.4, -19.1), (-66.8, -5.2), (-64.6, 3.5), (-38.9, 15.6), (-43.8, 25.9), (-70.9, 13.1)]), 0, 6.0))
    mark = ['###########',
            '.#########.',
            '.####.####.',
            '.###...###.',
            '.###...###.',
            '.###...###.',
            '.#########.',
            '.####.####.',
            '#####.#####',
            '#.#.#.#.#.#']
    o = [a.ring([(-38.3, -21.2), (-25.1, -21.2), (-25.1, -55.2), (-13, -55.2), (-13, -51.3), (12.4, -51.2), (12.4, -23.2), (24.3, -23.2),
                 (24.3, -3.8), (16.8, -3.8), (16.8, -13.6), (-33.4, -13.6), (-33.4, -3.6), (-38.3, -3.6)]),
         b.ring([(53.8, -17), (65.3, -17.8), (66.1, -6.6), (61.6, -6.3), (62.9, 5.9), (57.8, 6.5), (58.4, 12.1), (53.8, 12.7), (53.5, 10.1),
                 (-3.1, 16.4), (-4.1, 23.1), (-8.3, 25.3), (-13.2, 26.5), (-18.5, 25.3), (-21.4, 19.9), (-38.9, 15.6), (-43.8, 25.9),
                 (-70.9, 13.1), (-79.9, -16.2), (-70.4, -19.1), (-36.8, -3.3), (-25.8, -11), (-27, -15.3), (-14.2, -18.5), (-5.2, -18.8),
                 (-4.7, -12.6), (53.6, -19.1)])]
    # Seen up Mashtots Avenue, looking north-east at the old front.
    return {'o': o, 'p': p, 'v': 44, 'g': mark}
