"""Ranga Shankara, 8th Cross, J P Nagar II Phase, Bengaluru: the theatre by Mistry Architects (Sharukh Mistry), opened in
October 2004. A bowed yellow wall stands over a strip of windows and an open entrance, under a roof edge that swings out
beyond it; a glass stair and a blue tower stand to the left.

Sources: the whole street front and close views of it on rangashankara.org and in the Deccan Herald (2019); Esri from
above; OpenStreetMap (way 350578014, a plain 29 x 30 m rectangle of 3 levels; the aerial view shows the real outline).
Measured, to about 1 m: the plan, from the aerial view moved 1 m south to fit the neighbours in OpenStreetMap. The round
wall is a circle fitted to the two curved edges of the roof. Estimated: all heights, from the storeys and the display
boards in the street photograph (roof 15 m). The rooms on the east side are pale flat roofs from above, hidden by trees
from the street, and their height is a guess; the tent in the yard beside them is left out.

`along` runs east, `out` south from the pin, so the street front is at the largest `out`.
"""
import math


def draw(h):
    s = h.site(90)
    part = h.part
    p = []
    ca, co = -6.4, 8.4                 # middle of the round wall

    def c(r):
        """The round wall, cut off where the building's straight east side runs, as the roof is from above."""
        t = [2 * math.pi * i / 40 for i in range(40)]
        return s.ring([(min(2.7, ca + r * math.cos(x)), co + r * math.sin(x)) for x in t if co + r * math.sin(x) > 0])

    # The auditorium behind, square; its roof runs on over the round front.
    p.append(part(s.box(-16.0, 2.7, -10.2, 6.5), 0, 15.0))
    # The open entrance: a set-back core and round columns, then the band with the name, the windows, the bowed wall.
    p.append(part(c(8.0), 0, 4.0))
    for deg in (20, 50, 78, 106, 134, 160):
        t = math.radians(deg)
        p.append(part(s.circle(ca + 10.6 * math.cos(t), co + 10.6 * math.sin(t), 0.4, 12), 0, 4.0))
    p.append(part(c(11.4), 4.0, 5.3))
    p.append(part(c(10.9), 5.3, 7.6))
    p.append(part(c(11.4), 7.6, 13.7))
    # The roof edge, swinging out over the wall on the street side and to the west, and its railing.
    rim = [(-16.4, 4.0)] + [(ca + 13.2 * math.cos(math.radians(d)), co + 11.8 * math.sin(math.radians(d))) for d in range(176, 60, -8)] + [(2.9, 19.4), (2.9, 4.0)]
    p.append(part(s.ring(rim), 13.7, 15.2))
    inner = [(ca + (a - ca) * 0.97, co + (o - co) * 0.97) for a, o in rim]
    p.append(part(s.ring(rim[1:-1] + inner[-2:0:-1]), 15.2, 16.0))
    # The glass stair, and the six-sided blue tower at the street corner.
    p.append(part(s.ring([(-19.6, 9.0), (-15.5, 9.0), (-13.0, 17.5), (-16.0, 18.0), (-19.6, 14.0)]), 0, 13.2))
    p.append(part(s.ring([(-20.0, 14.8), (-17.4, 12.9), (-14.9, 15.0), (-14.6, 18.0), (-17.0, 19.8), (-19.8, 18.2)]), 0, 14.4))
    p.append(part(s.ring([(-19.8, 1.5), (-16.0, -1.0), (-16.0, 9.0), (-19.8, 9.0)]), 0, 9.0))
    # The slim blue tower at the right end of the round wall, and the low rooms on the east side.
    p.append(part(s.box(2.7, 5.2, 9.0, 13.5), 0, 13.7))
    p.append(part(s.box(2.7, 9.3, 1.2, 9.0), 0, 5.0))
    p.append(part(s.box(5.2, 9.3, 9.0, 18.6), 0, 5.0))
    p.append(part(s.box(9.3, 15.2, 3.6, 19.8), 0, 4.0))
    mark = ['...########',
            '.##########',
            '##..######.',
            '##.########',
            '##.########',
            '##.########',
            '##.#.#.#.#.',
            '##.########',
            '##.########',
            '##..#...#..',
            '##..#...#..']
    o = [(-16.0, -10.2), (2.7, -10.2), (2.7, 1.2), (9.3, 1.2), (9.3, 3.6), (15.2, 3.6), (15.2, 19.8), (-17.0, 19.8), (-20.0, 18.2), (-19.8, 1.5), (-16.0, -1.0)]
    # From 8th Cross, looking north.
    return {'o': [s.ring(o)], 'p': p, 'v': 8, 'g': mark}
