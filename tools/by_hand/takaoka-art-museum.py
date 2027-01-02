"""Takaoka Art Museum: brick blocks gathered round a drum with a wide round lid, a hall with a winding glass front, and a
covered walk of small tent roofs that bends round the sunken court in front of it.

Plan and heights are measured: Japan's PLATEAU city model of Takaoka (2024 edition, roofs at their own levels), laid
over the aerial picture of the mapping agency, which it fits. The model measures from the floor of the sunken court
(8.7 m above the sea); the drawing measures from the street and the forecourt, 12.0 m (the agency's 1 m laser ground
heights), so the glass front, two storeys high from the court, stands one storey high here.
Read from photographs (museum.or.jp, japan.mania.cx, takaoka.or.jp): how the drum narrows upwards, the ring of openings
under the lid, and the points of the tent roofs. Posts of the walk are estimated. The walk runs on to the civic hall
next door; that stretch and the hall are left out, and so is the tall cone of cables over the round skylight in the garden.
`along` runs north-west (324 degrees), `out` runs north-east to the forecourt and the lawn.
"""
import math


def draw(h):
    s = h.site(324, 36.751264, 137.026533)
    a, o = .7, 10
    def round_(r, z0, z1):
        return h.part(s.circle(a, o, r), z0, z1)
    p = [
        # The blocks of galleries behind, from south to north.
        h.part(s.ring([(-29, -17), (-21.7, -17), (-21.7, -22.6), (-6.6, -22.5), (-4, -4.4), (-2.4, 3.8), (-5.6, 4.4), (-6.6, 3.5), (-6.6, -11.4), (-29, -11.5)]), 0, 11.4),
        h.part(s.box(-32.4, -21.7, -22.6, -17), 0, 6.7),
        h.part(s.box(-32.4, -29, -17, -11.5), 0, 6.7),
        h.part(s.ring([(-29, -11.5), (-6.6, -11.4), (-6.6, 3.5), (-5.6, 4.4), (-7.7, 10.9), (-29, 10.8)]), 0, 8),
        h.part(s.circle(-17.3, -.7, 5), 8, 10.9),
        h.part(s.box(-6.6, 7.4, -24.3, -17.4), 0, 6.4),
        h.part(s.ring([(-6.6, -17.4), (7.4, -17.3), (5.1, -4.6), (-4, -4.4)]), 0, 11.8),
        h.part(s.box(-4.3, .8, -14.5, -11.7), 11.8, 14.4),
        h.part(s.ring([(-4, -4.4), (5.1, -4.6), (3.6, 4.5), (-2.4, 4.5)]), 0, 14.9),
        h.part(s.ring([(7.4, -22.9), (22.7, -22.8), (22.7, -11.1), (15.2, -11.1), (15.2, -5), (7.4, -5), (7.4, 4.5), (3.6, 4.5), (5.1, -4.6)]), 0, 11.4),
        h.part(s.box(15.2, 22.7, -11.1, -4.9), 0, 6.3),
        h.part(s.ring([(7.4, -5), (22.7, -4.9), (22.7, 17.6), (7.4, 17.6), (5, 15), (4.7, 4.4), (7.4, 1.6)]), 0, 12.7),
        # The drum: a ledge, brick walls that narrow upwards, the ring of openings and the lid.
        h.part(s.circle(1, 9.6, 8.6), 0, 10.1),
    ]
    p += [round_(6.2 - .3 * i, 10.1 + 1.8 * i, 11.9 + 1.8 * i) for i in range(3)]
    p += [round_(5, 15.5, 16.9), round_(5.4, 16.9, 17.1), round_(6.2, 17.1, 17.4), round_(7, 17.4, 17.8)]
    # The small round tower beside it, and the wall that ties it to the drum.
    p += [h.part(s.circle(.75, 21.95, 1.8, 20), 0, 12), h.part(s.ring([(-2.2, 16.4), (3.6, 16.3), (1.9, 20.9), (-.4, 20.9)]), 0, 11.1)]
    # The hall with the winding glass front, its northern end, and the small round room at the corner.
    p += [
        h.part(s.ring([(-19.7, 10.9), (-19.8, 13.2), (-19.7, 15.3), (-18.9, 17.9), (-17.6, 19.8), (-15.9, 21.1), (-14.1, 21.9), (-12.4, 22.1), (-10.7, 22.8),
                       (-8.1, 24.7), (-8, 16), (-7.7, 10.9)]), 0, 6.1),
        h.part(s.ring([(-7.7, 10.9), (-8, 16), (-8.1, 24.7), (-6.3, 27), (-4.3, 28.8), (-2.5, 29.9), (0, 30.3), (1.8, 29.9), (10.9, 26.5), (23.6, 24.8),
                       (26.1, 23.9), (27.4, 22.6), (28.3, 21), (28.6, 19.2), (28.3, 17.4), (27.5, 15.8), (26.2, 14.4), (24.6, 13.6), (22.7, 13.3), (7.4, 13.3)]), 0, 6.7),
        h.part(s.ring([(11.4, 27.7), (9.7, 23.8), (12.9, 21.3), (18.4, 19.3), (21, 18.8), (25.1, 28.5), (27.3, 33.7), (23.6, 33.1), (20.7, 33.6), (18.1, 34.9), (15.5, 37.4)]), 0, 7.6),
        h.part(s.ring([(8.9, 28.8), (11.4, 27.7), (15.5, 37.4), (18.1, 34.9), (20.7, 33.6), (23.6, 33.1), (27.3, 33.7), (25.1, 28.5), (27.3, 27.6), (29.8, 33.5),
                       (28, 36.4), (25.2, 35.5), (22.1, 35.6), (19.9, 36.6), (18.1, 38.4), (16.8, 40.7), (13.5, 39.5)]), 0, 5.4),
        # The flat porch roof from the walk to the door.
        h.part(s.ring([(-35.7, 9.3), (-29.5, 9.3), (-29.5, 11.4), (-20.2, 11.4), (-20.3, 13.3), (-34.2, 13.2)]), 2.7, 3.1),
    ]
    # The covered walk: one tent roof a bay, on posts.
    def bays(far, step, wide, n, low, top):
        f = lambda k, w: (far[0] + step[0] * k + wide[0] * w, far[1] + step[1] * k + wide[1] * w)
        for k in range(n):
            tent([f(k, 0), f(k + 1, 0), f(k + 1, 1), f(k, 1)], low, top)
            post(f(k, .5), low)
        post(f(n, .5), low)
    def tent(q, low, top):
        p.append(h.part(s.ring(q), low, top, round(top - low - .15, 2), 'pyramidal'))
        post((sum(c[0] for c in q) / len(q), sum(c[1] for c in q) / len(q)), low)
    def post(c, low):
        p.append(h.part(s.circle(c[0], c[1], .35, 8), 0, low))
    tent([(-39.8, 8.9), (-36.1, 7.6), (-34.2, 11.4), (-38.1, 12.8)], 2.55, 3.55)
    bays((-38.1, 12.8), (2.84, 7.74), (3.9, -1.4), 4, 2.55, 3.55)
    bays((-22.8, 42.4), (7.75, -2.75), (-1.3, -3.9), 2, 2.55, 3.55)
    p.append(h.part(s.circle(-6.2, 40.4, 2.9, 8), 2.8, 3.8, .85, 'pyramidal'))     # the bend between the two stretches
    post((-6.2, 40.4), 2.8)
    bays((-4.1, 44.6), (8.25, -3.2), (-1.5, -3.8), 2, 3.5, 4.35)
    outer = [(-32.4, -22.6), (-6.6, -22.6), (-6.6, -24.3), (7.4, -24.3), (7.4, -22.9), (22.7, -22.8), (22.7, 13.3), (26.2, 14.4), (28.3, 17.4), (28.3, 21), (26.1, 23.9),
             (23.6, 24.8), (25.1, 28.5), (27.3, 27.6), (29.8, 33.5), (28, 36.4), (25.2, 35.5), (22.1, 35.6), (19.9, 36.6), (18.1, 38.4), (16.8, 40.7), (13.5, 39.5), (8.9, 28.8),
             (10.9, 26.5), (1.8, 29.9), (-2.5, 29.9), (-6.3, 27), (-8.1, 24.7), (-12.4, 22.1), (-15.9, 21.1), (-18.9, 17.9), (-19.8, 13.2), (-19.7, 10.9), (-29, 10.8), (-29, -11.5), (-32.4, -11.5)]
    mark = ['....#####..',
            '.....#.#...',
            '....#####..',
            '....#####..',
            '.##########',
            '.##########',
            '###########',
            '#.#.#.#.#.#']
    return {'o': [s.ring(outer)], 'p': p, 'v': 280, 'g': mark}
