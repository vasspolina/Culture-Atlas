"""Museo Chileno de Arte Precolombino, Bandera 361, Santiago: the royal customs house (Palacio de la Real Aduana) of
1805-1807, reworked by Smiljan Radic, who dug its new galleries under the two courts and put an air cushion over one.

The footprint and the south court are OpenStreetMap's; the wings and the north court are placed on an aerial photograph
(Esri World Imagery, 0.25 m to the pixel). The heights are read off the architect's long section on ArchDaily, which has
a scale bar: ground floor 6 m, ridges 13.3 m, balustrade 13.6 m, its urns 15 m. The roofs over the west, north and
middle wings, the balustrade on the two street fronts and the cushion come from that section and the axonometric beside
it; the front was checked on a photograph from the garden across the street (Wikimedia Commons, "Museo Chileno de Arte
Precolombino - 2020 - 10.jpg"). The slopes of the roofs on the east side are not known and are drawn flat.
`along` runs south down Bandera from the corner with Compania, `out` runs west, so the building lies at minus `out`.
"""


def draw(h):
    s = h.site(172.6, -33.438654, -70.652424)
    part, box, ring = h.part, s.box, s.ring
    outline = ring([(0, 0), (60.1, 0), (60, -35.2), (61, -35.2), (61, -43), (53.3, -42.8), (53.2, -38.2), (31.8, -38.4),
                    (31.8, -35.5), (30.7, -35.5), (30.7, -33.7), (27.3, -33.8), (27.3, -31.8), (0, -32.4)])
    north = box(9.5, 26, -24.6, -8)
    south = s.ring([(36.5, -9.6), (36.5, -22.8), (49.6, -22.8), (49.6, -9.6)])
    p = [
        # The body round its two courts, up to the eaves.
        [[outline, north, south], 0, 11.0, 0, '', None, 0],
        # The roofs behind the balustrade: along Bandera, along Compania, over the middle hall, and at the south end.
        part(box(0.8, 59.6, -7.8, -0.8), 11.0, 13.3, 2.3, 'gabled'),
        part(box(0.8, 7.8, -31.6, -4.3), 11.0, 13.3, 2.3, 'gabled'),
        part(box(26.8, 34.2, -33.5, -4.3), 11.0, 13.3, 2.3, 'gabled'),
        part(box(52.3, 59, -38, -4.3), 11.0, 13.3, 2.3, 'gabled'),
        part(box(8, 26.6, -31.6, -26), 11.0, 11.6),
        part(box(34.4, 52.2, -38, -25), 11.0, 11.6),
        # The raised rim of the open court.
        [[ring([(34.8, -8.7), (34.8, -24.5), (50.5, -24.5), (50.5, -8.7)]), south], 11.0, 11.7, 0, '', None, 0],
        # The air cushion over the north court.
        part(north, 0, 10.6),
        part(box(9.8, 25.7, -24.3, -8.3), 10.6, 13.5, 2.6, 'dome'),
        # The balustrade on the two fronts, turning the corner at each end.
        part(box(0, 60.1, -0.7, 0), 11.0, 13.6),
        part(box(0, 0.7, -32.4, -0.7), 11.0, 13.6),
        part(box(0.7, 5, -32.4, -31.7), 11.0, 13.6),
        part(box(59.4, 60.1, -6.5, -0.7), 11.0, 13.6),
        # The cornice between the floors and the one under the balustrade.
        part(box(-0.5, 60.4, -1, 0.5), 10.6, 11.2),
        part(box(-0.5, 1, -32.6, -1), 10.6, 11.2),
        part(box(-0.3, 60.3, -1, 0.3), 6.0, 6.5),
        part(box(-0.3, 1, -32.5, -1), 6.0, 6.5),
    ]
    # The urns, one over each pair of pilasters.
    for i in range(14):
        a = 0.4 + i * 59.3 / 13
        p.append(part(box(a - 0.35, a + 0.35, -0.7, 0), 13.6, 15.0))
    for i in range(1, 8):
        o = -0.4 - i * 31.6 / 7
        p.append(part(box(0, 0.7, o - 0.35, o + 0.35), 13.6, 15.0))
    # The long front: urns on the balustrade, two rows of windows, the door in the middle.
    mark = ['#.#.#.#.#.#',
            '###########',
            '#.........#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.........#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#...#.#...#']
    return {'o': [outline, south], 'p': p, 'v': 118, 'g': mark}
