"""The Hub (National Centre for Craft and Design), Navigation Wharf, Sleaford: the 1939 brick seed warehouse of Hubbard and
Phillips with a glazed gallery added on its flat roof, a round-ended viewing tower towards the river, a rendered stair and
lift block at the north end, and a low entrance and cafe wing on the waterfront side (added in the last refurbishment).

Measured: plan and levels of the warehouse, roof gallery, tower and north block, from the Environment Agency's open 1 m laser
survey (first return), moved 3.2 m along and 0.3 m across to fit OpenStreetMap's buildings. Heights are above the
paving of Navigation Wharf (14.4 m above sea level).
Estimated: the low wing, which is newer than the survey (plan from the Esri aerial, heights from photographs against its
doors); how far the gallery's glass stands back under its roof; the exact line between the parts of the north block.
Seen: all four sides in photographs, and the roofs from the air.
Left out: roof plant, the balconies and sun shades round the tower, terrace railings, the sign and the footbridge.

`along` runs south-south-east down the warehouse to the river (bearing 151), `out` runs west-south-west to the waterfront
terrace, metres from h.site's point.
"""
import math


def draw(h):
    s = h.site(151, 52.998679, -0.407356)
    part, box, ring = h.part, s.box, s.ring
    round_end = [(23.6 + 2.6 * math.cos(math.radians(t)), -1.3 + 3 * math.sin(math.radians(t))) for t in range(-90, 91, 15)]
    tower = [(17.5, -4.3)] + round_end + [(17.5, 1.7)]
    cafe = [(-3.5, 7), (8.2, 7), (7.8, 8.2), (6.6, 9.3), (4.8, 10.2), (2.6, 10.8), (.6, 11), (-3.5, 11)]
    p = [
        part(box(-1.7, 17.5, -6.2, 7.9), 0, 12.4),                        # brick warehouse
        part(box(1.4, 15.4, -3.8, 5.7), 12.4, 15.5),                      # roof gallery
        part(box(.3, 16.5, -5, 6.9), 15.5, 16),                           # its oversailing roof
        part(ring(tower), 0, 14.9),                                       # viewing tower
        part(ring([(17.2, -4.8)] + [(a + .35 * (a > 23.6), o * 1.12) for a, o in round_end] + [(17.2, 2.1)]), 14.9, 15.4),
        part(box(-16.4, -1.7, -6, 1), 0, 15.4),                           # stair block, east side
        part(box(-12.6, -3.2, .5, 7.7), 0, 16.2),                         # rendered block
        part(box(-3.2, -1.7, 1, 6), 0, 15.4),                             # glazed gap beside the warehouse
        part(box(-16.5, -11.6, -.2, 5.8), 0, 17.3),                       # lift tower
        part(box(-17, -11.2, -.7, 6.2), 17.3, 17.7),
        [[box(-20, -3.5, 5.8, 15)], 0, 4.4, .9, 'skillion', 61, 0],       # entrance wing
        part(ring(cafe), 0, 3.3),                                         # cafe
        [[box(-3.5, 1.4, 10, 15.4)], 0, 4.7, 1.6, 'skillion', 241, 0],    # entrance porch
    ]
    outline = ring([(-16.5, -6), (-1.7, -6), (-1.7, -6.2), (17.5, -6.2), (17.5, -4.3)] + round_end +
                   [(17.5, 1.7), (17.5, 7.9), (8, 7.9), (7.8, 8.2), (6.6, 9.3), (4.8, 10.2), (2.6, 10.8), (1.4, 11), (1.4, 15.4), (-3.5, 15.4), (-3.5, 15), (-20, 15), (-20, 5.8), (-16.5, 5.8)])
    # From the river: the round-ended tower on the right, the warehouse with its roof gallery beside it.
    mark = ['.......####',
            '.######...#',
            '........###',
            '#######.#.#',
            '#.#.#.#.###',
            '#######.#.#',
            '#.#.#.#.###',
            '#######.#.#',
            '#.#.#.#.###',
            '#######.###']
    return {'o': [outline], 'p': p, 'v': 25, 'g': mark}
