"""Hastings Contemporary (opened 2012 as the Jerwood Gallery), Rock-a-Nore Road, on the Stade beside the net huts.

A low flat-roofed block along the street, wrapped round a court open to the east, with three rows of rooflights; behind it
an upper gallery with one long rooflight, a first-floor terrace on its beach side, and at the east end a taller block
under five parallel glazed ridges.

Measured: every roof from the Environment Agency's 1 m lidar surface, above the pavement (7.4 m above sea); the plan from
OpenStreetMap (way 187271820). The terrace is outside that outline and comes from the lidar and the aerial.
Estimated from photographs: the entrance canopy, the parapets' width, the exact ends of the rooflights.
Seen: the street front, west side, beach side, east side, and a high view from the north-east.

`along` runs east with the street front (bearing 87), `out` runs south to the beach; the front is at out = 5.6.
"""


def draw(h):
    s = h.site(87, 50.8561, 0.592772)
    part, box = h.part, s.box
    p = []
    # The low block: front range, west range round the court, south arm of the court.
    p.append(part(s.ring([(6.1, 5.6), (30.9, 5), (31.1, 13.5), (18.9, 13.8), (19.1, 19.6), (30.9, 19.4), (30.9, 25.4), (6.6, 25.4)]), 0, 4.5))
    for o0, o1 in ((8.8, 12.2), (14.8, 18.2), (20.8, 24.4)):
        p.append(part(box(8.8, 12.6, o0, o1), 4.5, 5.7))
        p.append(part(box(13.4, 17.2, o0, o1), 4.5, 5.7))
    # The canopy over the entrance.
    p.append(part(box(20.5, 28.6, 4.1, 5.6), 2.9, 3.6))
    # The upper gallery, its parapet and its long rooflight.
    p.append(part(box(6.5, 30.9, 25.4, 35.7), 0, 7.8))
    for a0, a1, o0, o1 in ((6.5, 30.9, 25.4, 25.8), (6.5, 30.9, 35.3, 35.7), (6.5, 6.9, 25.8, 35.3)):
        p.append(part(box(a0, a1, o0, o1), 7.8, 8.3))
    p.append(part(box(7.9, 24.5, 26.4, 29.4), 7.8, 8.9))
    # The terrace on the beach side, narrowing to the east.
    p.append(part(s.ring([(6.7, 35.7), (28, 35.7), (28, 36.4), (6.8, 39.5)]), 0, 4.2))
    # The east block and its five glazed ridges.
    p.append(part(box(30.9, 40.8, 19.3, 35.5), 0, 8.3))
    for i in range(5):
        o = 19.6 + 3.1 * i
        p.append([[box(31.3, 40.4, o, o + 3.1)], 8.3, 9.9, 1.6, 'gabled', None, 0])

    outline = s.ring([(6.1, 5.6), (30.9, 5), (31.1, 13.5), (18.9, 13.8), (19.1, 19.6), (30.9, 19.3), (40.8, 19.3), (40.8, 35.5),
                      (28, 35.7), (28, 36.4), (6.8, 39.5)])
    # The low street block with the ridged east block and upper gallery rising behind it.
    mark = ['.#.#.......',
            '####.......',
            '#######....',
            '##########.',
            '###########',
            '###########',
            '#....###..#',
            '#....###..#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 150, 'g': mark}
