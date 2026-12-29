"""Heckscher Museum of Art, 2 Prime Avenue, Huntington, New York, by Julius Franke of Maynicke and Franke, opened in 1920
(Wikipedia; heckscher.org).

A long low limestone box in Heckscher Park: a front almost without windows, its middle set a little forward under a stepped
parapet, wide steps up to a terrace; at the back a round-ended room between two low wings.

Measured, from the USGS laser scan of 2014 (USGS_LPC_NY_LongIsland_Z18_2014_LAS_2015), in metres above the path at the foot of the
front steps: parapet 8.3, roof 7.5, middle 8.4 and its raised tablet 8.9, terrace 1.1, round room 6.6, rear wings 4.9; and every
plan line. OpenStreetMap's outline (way 470230334) agrees with the scan on the front; the aerial lies about 4 m further west.
The scan gives the rear wings only in patches; photographs of the back show them. Estimated from photographs: the number of
steps. Left out: cornices, the entrance arch, urns, lamps, the low planting walls, machines and vents on the roof.

`along` runs south-south-east with the front (bearing 155), `out` runs to the back, towards Prime Avenue.
"""
import math


def draw(h):
    s = h.site(155, 40.8749, -73.4218)
    part, box, ring = h.part, s.box, s.ring
    N, S, F, B = -7.9, 26.9, -6.2, 7.9
    t = [math.radians(180 - 180 * i / 18) for i in range(19)]
    apse = [(9.6 + 4.8 * math.cos(x), B + 4.8 * math.sin(x)) for x in t]
    p = [
        part(box(N, S, F, B), 0, 7.5),
        # The parapet round the roof.
        part(box(N, S, F, F + .8), 7.5, 8.3),
        part(box(N, S, B - .8, B), 7.5, 8.3),
        part(box(N, N + .8, F, B), 7.5, 8.3),
        part(box(S - .8, S, F, B), 7.5, 8.3),
        # The middle of the front and its raised tablet.
        part(box(4.8, 14.5, -7.4, -5.4), 0, 8.4),
        part(box(6.6, 12.7, -7.2, -6), 8.4, 8.9),
        # The back.
        part(ring(apse), 0, 6.6),
        part(box(-.2, 9.6, B, 11.1), 0, 4.9),
        part(box(9.6, 19.4, B, 11.1), 0, 4.9),
        # The terrace and its steps.
        part(box(4.6, 14.7, -15.5, F), 0, 1.1),
    ]
    p += [part(box(4.6, 14.7, -15.5 - .4 * i, -15.5), 0, round(1.1 - .22 * i, 2)) for i in range(1, 5)]
    outline = ring([(N, F), (4.6, F), (4.6, -17.1), (14.7, -17.1), (14.7, F), (S, F), (S, B), (19.4, B), (19.4, 11.1), (13.1, 11.1),
                    (12, 12.1), (9.6, 12.7), (7.2, 12.1), (6.1, 11.1), (-.2, 11.1), (-.2, B), (N, B)])
    # The long front, the raised middle with its arched door, the steps.
    mark = ['....###....',
            '...#####...',
            '###########',
            '#..#...#..#',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '####.#.####',
            '..#######..',
            '.#########.']
    return {'o': [outline], 'p': p, 'v': 225, 'g': mark}
