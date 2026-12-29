"""The Mitchell Arts Centre, Broad Street, Hanley, Stoke-on-Trent: a brick theatre with a flat-roofed front block, a broad low
gable over the auditorium behind it, and a glazed foyer at the street under a leaf-shaped sloping roof.

Measured: plan and roof levels, from the Environment Agency's open 1 m laser survey (first return), checked against the Esri
aerial; both fit OpenStreetMap's outline (way 410930740) along its long sides, but that outline takes in part of the
forecourt and leaves out the front's true line, so the walls follow the survey. Heights are above the Broad Street pavement
at the entrance (143.1 m above sea level).
Estimated from photographs: the edge of the foyer roof, its thickness, and the glass line under it.
Seen: the street front and its two ends in photographs, and the roofs from the air. The back was seen only from the air.
Left out: plant, the round windows, the glass sheet over the doors, the sign post, and the hall that adjoins on the south-west.

`along` runs towards Broad Street (bearing 136), `out` runs south-west, metres from h.site's point.
"""


def draw(h):
    s = h.site(136, 53.023025, -2.179677)
    part, box, ring = h.part, s.box, s.ring
    p = [
        [[box(-11.3, 4.1, -8, 16.5)], 0, 10.1, 3.4, 'gabled', 136, 0],                  # auditorium
        part(ring([(1.5, -12.4), (10.5, -12.4), (10.5, -7), (12.3, -7), (12.3, -1), (11, -1), (11, 8.4), (5.6, 8.8), (5.4, 10.4), (1.5, 10.4)]), 0, 9.6),    # front block
        part(box(-7.6, 1.5, -12, -8), 0, 8.9),
        part(box(-11.3, -7.6, -12, -8), 0, 7),
        part(box(-15.4, -11.3, -12.4, 2), 0, 3.5),                                      # low rooms at the back
        part(box(-20, -15.4, -5, 8.4), 0, 4.3),
        [[box(-16.4, -11.3, 2, 16)], 0, 6.2, 2.9, 'skillion', 316, 0],
        part(ring([(11, -2), (14, -1.6), (15.8, 1.5), (16.6, 4.8), (16.2, 7.6), (14.5, 8.8), (11, 8.4)]), 0, 3.6),                                           # foyer
        [[ring([(11, -7), (12.3, -7), (14.4, -3.8), (16.6, .4), (18, 4.4), (18.3, 7.4), (17.6, 9.2), (16, 10), (13.4, 9.6), (11, 8.4)])], 3.2, 5.3, 1.5, 'skillion', 330, 0],
    ]
    outline = ring([(-15.4, -12.4), (10.5, -12.4), (10.5, -7), (12.3, -7), (14.4, -3.8), (16.6, .4), (18, 4.4), (18.3, 7.4), (17.6, 9.2), (16, 10), (13.4, 9.6), (11, 8.4), (5.6, 8.8),
                    (5.4, 10.4), (4.1, 10.4), (4.1, 16.5), (-11.3, 16.5), (-16.4, 16), (-16.4, 8.4), (-20, 8.4), (-20, -5), (-15.4, -5)])
    # The brick front with its tall window, and the foyer's sweeping roof across it.
    mark = ['......#####',
            '###########',
            '#######...#',
            '#.#.###...#',
            '#######...#',
            '####..#...#',
            '#######...#',
            '.##########',
            '.######.###',
            '.######.###']
    return {'o': [outline], 'p': p, 'v': 340, 'g': mark}
