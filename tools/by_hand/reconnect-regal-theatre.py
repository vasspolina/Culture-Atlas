"""Reconnect Regal Theatre, Bathgate: the Regal cinema of 1938 by Andrew David Haxton, in the Art Deco manner, now a
community theatre.

The rendered front rises in steps to a broad centre with a very shallow gable; two lower blocks stand forward on either side
of the entrance, and a deep canopy with rounded corners spans between them over the steps. Behind lies the auditorium under a
large pitched roof, with the stage under a lower hipped roof at the back between two low wings.
Measured: the plan and heights (Scottish Government open lidar, phase 5, 50 cm cells, above the pavement at the entrance,
137.2 m above sea), checked against the aerial photograph; OpenStreetMap's outline lies 4 m too far east. Auditorium eaves 9.3
and ridge 15.0, front parapet 11.2, its centre 12.6, side blocks 8.7, canopy 4.4, stage eaves 9.6 and ridge 12.1.
Seen: the front head on and from both sides in many photographs, the east flank in two (one old).
Read off the photographs: the steps of the centre, the width of the side blocks, the canopy's thickness and corners, the stair.
Estimated: the shape of the small roof between front and auditorium. The back is known from above only; the ground falls about
a metre to the west, which is not shown. Left out: lettering, mouldings, windows, railings, the ventilator, roof plant.

`along` runs east with the front and `out` south towards North Bridge Street, in metres.
"""


def draw(h):
    s = h.site(72, 55.9023, -3.64484)

    def poly(pts, base, top, roof=0, shape='', falls=None):
        q = h.part(s.ring(pts), base, top, roof, shape)
        q[5] = falls
        return q

    def box(a0, a1, o0, o1, *more):
        return poly([(a0, o0), (a1, o0), (a1, o1), (a0, o1)], *more)

    E, W = 72, 252
    p = [
        # The auditorium; the low roof between it and the front; the stair on the east flank.
        box(-10.3, 10.7, 1.2, 21.7, 0, 15.0, 5.7, 'gabled', E),
        box(-10.3, 10.7, 21.7, 25.3, 0, 9.3),
        box(-7.0, 7.4, 21.7, 25.3, 9.3, 10.8),
        box(-10.3, -7.0, 21.7, 25.3, 9.3, 10.8, 1.5, 'skillion', W),
        box(7.4, 10.7, 21.7, 25.3, 9.3, 10.8, 1.5, 'skillion', E),
        box(10.7, 12.4, 15.4, 23.4, 0, 8.1, 2.4, 'skillion', 342),
        # The stage: its hipped roof runs on under the auditorium's; the low wings and the lower piece behind.
        box(-6.7, 6.7, -5.6, 8.0, 0, 12.1, 2.5, 'hipped'),
        box(-10.3, -6.7, -5.6, 1.2, 0, 3.8), box(6.7, 10.2, -5.4, 1.2, 0, 3.8),
        box(-2.8, 2.8, -7.4, -5.6, 0, 7.2),
        # The front: the wide block behind its parapet, then the centre in three steps.
        box(-10.6, 11.1, 25.3, 31.5, 0, 10.7),
        box(-10.6, 11.1, 31.0, 31.5, 10.7, 11.2),
        box(-10.6, -10.1, 25.3, 31.0, 10.7, 11.2), box(10.6, 11.1, 25.3, 31.0, 10.7, 11.2),
        box(-6.2, 6.7, 30.8, 31.6, 0, 11.8),
        box(-5.0, 5.5, 30.8, 31.8, 0, 12.6, .5, 'gabled', E),
        # The two blocks standing forward.
        box(-10.9, -4.7, 31.5, 33.6, 0, 8.7), box(5.2, 11.3, 31.5, 33.4, 0, 8.7),
        # The canopy with its rounded corners, and the steps under it.
        poly([(-5.8, 31.5), (6.3, 31.5), (6.3, 34.6), (6.0, 35.2), (5.4, 35.6), (4.6, 35.8), (-4.1, 35.8), (-4.9, 35.6),
              (-5.5, 35.2), (-5.8, 34.6)], 3.5, 4.4),
        box(-4.7, 5.2, 31.5, 33.8, 0, .75), box(-4.7, 1.6, 33.8, 34.3, 0, .5), box(-4.7, 1.6, 34.3, 34.8, 0, .25),
    ]
    outline = [(-10.9, 33.6), (-10.9, 25.3), (-10.3, 25.3), (-10.3, -5.6), (-2.8, -5.6), (-2.8, -7.4), (2.8, -7.4),
               (2.8, -5.6), (10.2, -5.4), (10.2, 1.2), (10.7, 1.2), (10.7, 15.4), (12.4, 15.4), (12.4, 23.4), (10.7, 23.4),
               (10.7, 25.3), (11.3, 25.3), (11.3, 33.4), (5.2, 33.4), (5.2, 34.8), (-4.7, 34.8), (-4.7, 33.6)]
    mark = ['...#####...',
            '..#######..',
            '###########',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '.#########.',
            '#.#.#.#.#.#',
            '###.#.#.###']
    # From the street corner on the south-east: the front, the canopy and the auditorium's flank.
    return {'o': [s.ring(outline)], 'p': p, 'v': 325, 'g': mark}
