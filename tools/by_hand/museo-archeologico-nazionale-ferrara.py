"""Museo Archeologico Nazionale di Ferrara, Palazzo Costabili ("di Ludovico il Moro"), Via XX Settembre, Ferrara: a palace of about 1500 by
Biagio Rossetti, left unfinished: only two sides of its great court have the arcade and the row of windows above. Low ranges close the court on the street.

Measured: the region's building survey, read through EUBUCCO, gives 18 m for the palace (it agrees with the ridges), 14 m for the lower block in the
court's corner and 6 m for the low ranges. Plan from OpenStreetMap, corrected on two Esri aerials (2023 and 2025), roofs moved back by their lean:
OpenStreetMap sets the garden front about 7 m too far south.
Scaled from two photographs taken square to the court (ferrarainfo.com, ersumc.it), by the court's 19.4 m width: palace eaves 15.6, gable 18.6, eaves of the
lower block 11.2, arches 5.7 to their crowns. From the aerials: every ridge, the small inner court, the gable ends on the court.
Estimated: eaves of the low ranges (5.5), the gate's top (8), the loggia's depth (4.3), the lower south end of the garden wing.
Left out: the arches on the garden side, the battered foot of the east end, chimneys, wells, the garden.

Frame: `along` runs east-south-east with Via XX Settembre (bearing 118), `out` south-south-west into the garden.
"""


def draw(h):
    s = h.site(118, 44.8272, 11.6271)
    r, b, part = s.ring, s.box, h.part
    E, R, A = 15.6, 18.5, 6.3                    # eaves, ridges, floor over the arcade
    ps = [
        part(b(14.3, 29.8, -15, 14), 0, E),                                 # east wing, behind its arcade
        part(b(10, 14.3, -15, 12.3), A, E),
        part(r([(11.2, -20), (29.8, -20), (29.8, 14), (10, 14), (10, -15), (11.2, -15)]), E, R, R - E, 'gabled'),
        part(b(11.2, 29.8, -26.3, -15), 0, R, R - E, 'gabled'),             # its head on the street
        part(b(-9, 17.2, 12.3, 29.7), 0, E),                                # garden wing, behind its arcade
        part(b(-9, 14.3, 8, 12.3), A, E),
        part(b(-13, 17.2, 8, 29.7), E, R, R - E, 'gabled'),
        part(b(17.2, 28, 20.8, 29.7), 0, 17.1, 1.5, 'gabled'),              # narrow piece beside the inner court
        part(b(27.7, 48, 10.7, 29.7), 0, R, R - E, 'gabled'),               # east return
        part(r([(-19.3, 8), (-6.2, 8), (-6.2, 12.3), (-7.4, 55), (-16, 55), (-17, 38)]), 0, R, R - E, 'gabled'),   # west wing
        part(r([(-16, 55), (-7.4, 55), (-7, 60.3), (-15.5, 60.3)]), 0, 15.2),
        part(b(-19.8, -9, 1.2, 8), 0, 13.6, 2.4, 'hipped'),                 # lower block in the corner
        part(r([(-21.7, -26.3), (-9.5, -26.3), (-9, 1.2), (-19.9, 1.2)]), 0, 7.6, 2.1, 'gabled'),                  # low ranges
        part(b(-21.7, -.5, -26.3, -18.5), 0, 7.1, 1.6, 'gabled'),
        part(b(-.5, 11.2, -26.3, -25.6), 0, 5.5),                           # wall on the street, and its gate
    ]
    ps[-1:] = [part(b(-.5, 1.7, -26.3, -25.6), 0, 5.5), part(b(4.7, 11.2, -26.3, -25.6), 0, 5.5), part(b(.7, 1.7, -26.6, -25.4), 0, 8),
               part(b(4.7, 5.7, -26.6, -25.4), 0, 8), part(b(1.7, 4.7, -26.6, -25.4), 5, 8)]
    bay = 16.4 / 5
    for i in range(6):                           # arcade of the garden wing: columns and stepped arches
        a = 10 - i * bay
        for w, z0, z1 in ((.3, 0, 4.6), (.75, 4.6, 5.4), (bay / 2, 5.4, A)):
            ps.append(part(b(max(a - w, -9), min(a + w, 10.3), 8, 8.6), z0, z1))
    ps.append(part(b(-9, -8.6, 8, 12.3), 0, A))
    for i in range(1, 8):                        # arcade of the east wing
        o = 8 - i * 23 / 7
        for w, z0, z1 in ((.3, 0, 4.6), (.75, 4.6, 5.4), (23 / 14, 5.4, A)):
            ps.append(part(b(10, 10.6, max(o - w, -15), o + w), z0, z1))
    o = [r([(-21.7, -26.3), (29.8, -26.3), (29.8, 10.7), (48, 10.7), (48, 29.7), (-6.7, 29.7), (-7, 60.3), (-15.5, 60.3), (-17, 38), (-19.8, 1.2)]),
         r([(-9.5, -18.5), (-.5, -18.5), (-.5, -25.6), (11.2, -25.6), (11.2, -15), (10, -15), (10, 8), (-9, 8)]),
         b(17.2, 27.7, 14, 20.8)]
    mark = ['###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#...#...#..',
            '#...#...#..',
            '#...#...#..']
    return {'o': o, 'p': ps, 'v': 165, 'g': mark}
