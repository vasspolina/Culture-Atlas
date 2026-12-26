"""Lowe Art Museum, University of Miami, Coral Gables, Florida (1996 expansion by Charles Harrison Pawley; Palley Pavilion by
Mateu Architecture, 2008).

Plan: OpenStreetMap's outline, with the parts inside it read from an aerial photograph (Esri World Imagery). Photographs
from the city of Coral Gables and the Miami visitors' bureau show the entrance: a quarter-round lobby under a wide green
metal canopy, with pairs of white fins standing up through it, highest in the middle, before a low white drum. One in
Metal Architecture shows the Palley Pavilion, a plain white box. No height is published. OpenStreetMap gives 12.1 m
for the museum and 8.3 m for the pavilion, which the photographs do not bear out: by the doors the canopy is about 5 m
high, the drum 7 m and the fins up to 9.6 m, and the pavilion about 6 m by its own length. The galleries (4.6 m) and the
large east gallery (8 m) are estimated from their shadows on the aerial. The rows of metal louvres on the west roofs
are drawn as two low blocks. The architects are as named by the museum and the trade press. `e` runs east and `n` north of
the middle of the building.
"""
import math


def draw(h):
    s = h.site(90, 25.71929, -80.275557)

    def q(*pts):
        return s.ring([(e, -n) for e, n in pts])

    part = h.part
    ce, cn = -24.0, -4.0            # the centre of the quarter-round lobby

    def polar(r, deg, w=0):         # deg from east round by south; w metres to the side
        a = math.radians(deg)
        return (ce + r * math.cos(a) - w * math.sin(a), cn - r * math.sin(a) - w * math.cos(a))

    def sector(r, d0, d1):
        return q((ce, cn), *[polar(r, d0 + (d1 - d0) * i / 14) for i in range(15)])

    court = q((18.2, 15.3), (15.6, 27.3), (5.7, 25.2), (8.3, 13.2))
    body = q((5.9, 34.7), (7.0, 28.2), (15.4, 29.6), (18.5, 29.6), (20.0, 20.5), (23.5, -1.0), (26.0, -5.2), (15.4, -6.7), (-3.4, -10.0), (-22.0, -7.0),
             (-37.8, -7.4), (-39.4, -1.4), (-40.7, -1.4), (-41.8, 5.4), (-45.6, 12.4), (-36.0, 14.1), (-39.3, 30.2), (-14.3, 34.4), (-13.3, 27.8), (-8.5, 28.4),
             (-9.7, 33.4), (1.2, 34.6))
    p = [[[body, court], 0, 4.6, 0, '', None, 0]]
    # The large gallery on the east, a stair block beside it, and a small porch.
    p.append(part(q((20.0, 20.5), (39.3, 24.0), (42.6, 2.0), (23.5, -1.0)), 0, 8.0))
    p.append(part(q((14.6, 4.6), (21.6, 5.6), (22.6, -1.0), (15.6, -2.2)), 0, 6.4))
    p.append(part(q((40.8, 17.8), (43.6, 18.2), (45.6, 9.6), (41.8, 9.0)), 0, 3.4))
    # The white front to the street, and the block on the north.
    p.append(part(q((-22.0, -5.8), (-3.4, -3.4), (15.0, -2.0), (26.4, -1.2), (25.4, -5.4), (15.4, -6.7), (15.2, -11.2), (-3.4, -14.9), (-22.3, -14.2)), 0, 5.8))
    p.append(part(q((-11.4, 40.7), (0.6, 42.9), (1.2, 33.9), (1.8, 30.2), (-8.9, 29.0)), 0, 5.2))
    # The louvred roofs.
    p.append(part(q((-37.6, 29.4), (-14.8, 33.2), (-13.8, 26.6), (-6.4, 26.6), (-7.6, 9.6), (-34.2, 8.0)), 4.6, 5.6))
    p.append(part(q((-5.0, 25.6), (4.6, 26.6), (7.8, 13.0), (8.0, 2.6), (-3.4, 0.4)), 4.6, 5.6))
    # The lobby: a quarter of a drum, the canopy round it stepping down outwards, and the higher drum in the middle.
    p.append(part(sector(14.0, 84, 168), 0, 5.0))
    p.append(part(s.arc(ce, -cn, 11.0, 14.6, 82, 168, 14), 5.0, 5.4))
    p.append(part(s.arc(ce, -cn, 13.6, 17.4, 82, 168, 14), 4.4, 5.0))
    p.append(part(s.arc(ce, -cn, 14.0, 20.1, 82, 168, 14), 3.8, 4.4))
    p.append(part(sector(9.4, 84, 168), 5.0, 7.0))
    # White fins in pairs, standing out from the drum through the canopy.
    for d, top in ((89, 8.4), (103, 9.1), (117, 9.6), (131, 9.6), (145, 9.1), (160, 8.4)):
        for w in (-.75, .75):
            p.append(part(q(polar(10.8, d, w - .17), polar(13.0, d, w - .17), polar(13.0, d, w + .17), polar(10.8, d, w + .17)), 0, top))
    # The Palley Pavilion for glass, and the passage to it.
    pavilion = ((-8.5, -16.3), (-4.3, -21.2), (-1.8, -23.9), (9.9, -37.1), (0.1, -45.9), (-18.5, -25.1), (-15.7, -22.6), (-18.1, -20.0), (-14.1, -16.4), (-11.6, -19.1))
    p.append(part(q(*pavilion), 0, 6.0))
    p.append(part(q((-3.4, -14.5), (-0.4, -14.5), (-0.3, -22.2), (-1.8, -23.9), (-3.4, -21.8)), 0, 4.0))
    outline = q((5.9, 34.7), (7.0, 28.2), (18.5, 29.6), (20.0, 20.5), (39.3, 24.0), (40.3, 17.7), (43.6, 18.2), (45.6, 9.6), (41.5, 9.0), (42.6, 2.0), (39.0, 1.4), (25.2, -5.2),
                (15.4, -6.7), (15.2, -11.2), (-0.4, -14.5), (-0.3, -22.2), (-1.8, -23.9), (9.9, -37.1), (0.1, -45.9), (-18.5, -25.1), (-15.7, -22.6), (-18.1, -20.0),
                (-14.1, -16.4), (-11.6, -19.1), (-8.5, -16.3), (-4.3, -21.2), (-3.4, -20.3), (-3.4, -14.9), (-21.8, -14.2), (-21.1, -23.8), (-27.8, -23.8), (-31.5, -22.6), (-36.0, -20.2),
                (-39.3, -17.1), (-41.9, -13.2), (-43.5, -8.2), (-38.4, -7.4), (-39.4, -1.4), (-40.7, -1.4), (-41.8, 5.4), (-45.6, 12.4), (-36.0, 14.1), (-39.3, 30.2), (-14.3, 34.4),
                (-13.3, 27.8), (-8.5, 28.4), (-11.4, 40.7), (0.6, 42.9), (1.2, 33.9))
    # The fins above the round canopy and its glass front.
    mark = ['...#...#...',
            '.#.#...#.#.',
            '.#.#####.#.',
            '.#.#####.#.',
            '.#########.',
            '###########',
            '...........',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '..#.#.#.#..']
    return {'o': [outline, court], 'p': p, 'v': 35, 'g': mark}
