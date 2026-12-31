"""Lillie Art Gallery, Milngavie: a brick and concrete gallery by Michael Bowley, opened in March 1962 and paid for by
the bequest of Robert Lillie, a local banker and amateur painter. It stands beside the town hall and joined to it by a low link.

Two top-lit galleries stand side by side, a long one whose blank brick end faces the car park and a shorter one set back
behind a low glazed foyer. Each carries a pair of roof lights that face away from each other, so that the gable ends show
two steep teeth with a flat valley between. Low service rooms close the back.
Measured: the plan and all heights (Scottish Government open lidar, phase 5, 50 cm cells, above the car park in front,
50.9 m above sea), checked against the aerial photograph and OpenStreetMap: parapets 5.7, teeth 6.7 at the ends and 6.3
along the roof, falling half a metre before they step down to valleys at 5.4, foyer 4.3, rooms behind 4.1.
Seen: the front from the south, south-west and south-east in photographs of several years. The back and the east side are
known from above only.
Left out: the glazed porch and the link, which belong to the town hall, windows, lettering, lamps.

`along` runs east with the front and `out` south towards the car park and Station Road, in metres.
"""


def draw(h):
    s = h.site(90.8, 55.942005, -4.312775)

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', falls=None):
        q = h.part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = falls
        return q

    W, E = 270.8, 90.8                                   # the ways the glazed teeth's long slopes fall
    p = []
    # Each gallery: walls to the valley, parapet strips at the sides, two teeth, and end walls a little above them.
    for a0, a1, o0, o1, l0, l1, r0, r1 in ((20.8, 29.4, -28.0, -8.2, 21.8, 24.2, 26.0, 28.5),
                                           (13.6, 20.8, -20.5, -12.1, 14.6, 16.8, 18.3, 20.4)):
        p += [box(a0, a1, o0, o1, 0, 5.4),
              box(a0, l0, o0, o1, 5.4, 5.7), box(r1, a1, o0, o1, 5.4, 5.7),
              box(l0, l1, o0 + .4, o1 - .4, 5.4, 6.35, .5, 'skillion', E),
              box(r0, r1, o0 + .4, o1 - .4, 5.4, 6.35, .5, 'skillion', W)]
        for q0, q1 in ((o0, o0 + .4), (o1 - .4, o1)):
            p += [box(l1, r0, q0, q1, 5.4, 5.7),
                  box(l0, l1, q0, q1, 5.4, 6.75, .65, 'skillion', E), box(r0, r1, q0, q1, 5.4, 6.75, .65, 'skillion', W)]
    p += [
        # The glazed foyer in front and the low rooms behind.
        box(13.6, 20.8, -12.1, -8.4, 0, 4.3),
        box(17.0, 20.8, -32.0, -20.5, 0, 4.1), box(20.8, 29.6, -32.0, -28.0, 0, 4.1),
        box(13.6, 17.0, -25.0, -20.5, 0, 4.0), box(12.2, 17.0, -30.3, -27.4, 0, 2.8),
        box(29.6, 31.0, -32.0, -25.2, 0, 3.1),
    ]
    outline = [(13.6, -8.4), (20.8, -8.4), (20.8, -8.2), (29.4, -8.2), (29.4, -25.2), (31.0, -25.2), (31.0, -32.0),
               (17.0, -32.0), (17.0, -30.3), (12.2, -30.3), (12.2, -27.4), (17.0, -27.4), (17.0, -25.0), (13.6, -25.0)]
    mark = ['......#...#',
            '......##.##',
            '.....######',
            '#..#.######',
            '###########',
            '###########',
            '#.#.#.#####',
            '#.#.#.#####',
            '#.#.#.#####']
    # From the car park, a little from the west, as the photographs show it.
    return {'o': [s.ring(outline)], 'p': p, 'v': 22, 'g': mark}
