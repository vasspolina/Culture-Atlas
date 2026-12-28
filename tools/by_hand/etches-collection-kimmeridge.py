"""The Etches Collection, Museum of Jurassic Marine Life, Kimmeridge: Kennedy O'Callaghan Architects, October 2016.

Two gabled stone barns set in the hillside: the long fossil gallery at right angles to the lane, in two lengths with
the rear one a little wider and higher, and the learning centre (also the village hall) behind it, with flat roofs
round its pitched one and a veranda to the south-west. A low flat link joins them, over the entrance hall and a terrace.
Measured: the outline (OpenStreetMap, matching the aerial photograph) and the roofs (Environment Agency 1 m lidar),
from the forecourt at the entrance. The hill rises about 3 m behind the building; the model stands on flat ground.
From the architects' sheet and drawings: the veranda, the terrace level and the outside stair; these are estimates.

`along` runs south-east towards the lane and `out` south-west towards the forecourt, in metres.
"""


def draw(h):
    s = h.site(121, 50.61855, -2.11938)
    part = h.part
    DECK, FLAT = 3.2, 6.3

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        return part(s.box(a0, a1, o0, o1), base, top, roof, shape)

    p = [
        # The gallery: rear and front lengths, and the small cross gable towards the link.
        box(5.0, 14.1, -9.6, 9.0, 0, 10.0, 4.1, 'gabled'),
        box(5.0, 12.5, 9.0, 18.8, 0, 9.4, 3.8, 'gabled'),
        box(4.0, 9.5, -1.8, 3.2, FLAT, 9.0, 2.6, 'gabled'),
        # The learning centre, its flat roofs and its pitched roof.
        box(-20.0, 5.0, -5.2, 5.4, 0, FLAT - .4),
        box(-20.0, 5.0, 5.4, 7.3, 0, DECK),
        box(-20.2, 5.0, -5.4, 7.6, FLAT - .4, FLAT),
        box(-20.0, -2.6, -3.5, 4.6, FLAT - .4, 9.9, 3.6, 'gabled'),
        # The terrace over the entrance, open below at the front, and the wall beside the forecourt.
        box(-4.0, 5.0, 7.3, 9.6, 0, DECK),
        box(-4.0, 5.0, 9.6, 12.6, DECK - .8, DECK),
        box(-4.4, -4.0, 7.3, 18.8, 0, 2.1),
    ]
    # Posts of the veranda.
    p += [box(a, a + .25, 6.95, 7.2, DECK, FLAT - .4) for a in (-19.9, -16.4, -12.9, -9.4, -5.9, -2.4, 1.1)]
    # The outside stair on the lane.
    p += [box(12.5, 14.0, 9.0, 10.6, 0, DECK)]
    p += [box(12.5, 14.0, 10.6 + i * .7, 11.3 + i * .7, 0, DECK - .4 * (i + 1)) for i in range(4)]
    mark = ['.......#...',
            '......###..',
            '.....#####.',
            '....#######',
            '....###.###',
            '....###.###',
            '#######.###',
            '....###.###',
            '#.#.#######',
            '#.#.#..####',
            '###########']
    outline = [(-20.0, -5.2), (5.0, -5.2), (5.0, -9.5), (14.1, -9.6), (14.1, 9.0), (12.5, 9.0), (12.5, 18.8),
               (5.0, 18.8), (5.0, 12.5), (-4.0, 12.6), (-4.0, 9.0), (-20.0, 9.0)]
    # From the car park side: the entrance between the two barns.
    return {'o': [s.ring(outline)], 'p': p, 'v': 45, 'g': mark}
