"""MACBA, Museu d'Art Contemporani de Barcelona, Placa dels Angels 1 (Richard Meier, 1987 to 1995; opened 28 November
1995).

The museum's own page on the Meier building gives its base, 120 by 35 m, and its height, 23 m. The offices fill
seven levels behind the west front, and a cylinder runs through every floor. OpenStreetMap outlines the building well
(way 36930946, matched to an Esri aerial): a long gallery block, the drum standing in an open recess on the back
(north-west) side, the west office wing, the glass front pushed forward towards the square and the curved tower at the
north-east end. OSM gives it only three levels. The outline is kept, simplified to about 0.5 m. Sources: Wikimedia
Commons photographs of the square front ("Barcelona - Museu d'Art Contemporani de Barcelona (MACBA).jpg" and
"Barcelona Museum of Contemporary Art Exterior.jpg") and of the back from the Placa de Joan Coromines (the drum, with
the gridded west wing beside it), plus the aerial for the fins over the ramp hall and the drum's place. Published:
23 m, 120 by 35 m. Estimated from the photographs: the glass ramp hall 18.5 m with its fins rising to 21 m, the low
south-west front block 19.5 m, the drum 21.5 m, the curved tower standing on pilotis from 4 m and reaching 23 m, with
a lower lobe of 21.5 m on its south-west side.

The extension by HArquitectes and Christ & Gantenbein, beside the Convent dels Angels, is still being built and is
not drawn. The CCCB, drawn in its own file, stands about 12 m to the north and does not touch this building.

`along` runs north-east along the square front, from the building's south corner (0, 0); `out` runs square to it,
positive south-east towards the Placa dels Angels, negative north-west to the back. The gallery block lies between
out -10 and -32, the ramp hall between out -10 and 0 (its glass pushed out to 3.8).
"""

# The ground the building covers, as OSM outlines it, in (along, out).
OUTLINE = [
    (0.0, 0.0), (0.0, -10.3), (-1.8, -10.4), (-1.8, -11.3), (0.0, -11.5), (0.2, -37.3), (20.6, -37.3),
    (23.6, -39.2), (18.5, -25.3), (18.1, -19.1), (19.8, -10.7), (29.1, -10.7), (29.1, -13.9), (25.2, -15.0),
    (23.4, -18.0), (22.7, -21.1), (23.3, -25.6), (25.3, -29.2), (29.1, -32.3), (32.3, -33.4), (35.7, -33.5),
    (40.9, -31.2), (43.9, -29.8), (45.7, -26.3), (46.4, -23.1), (46.4, -21.3), (45.1, -20.4), (47.4, -20.3),
    (48.0, -32.3), (100.1, -32.2), (100.1, -25.6), (107.0, -25.5), (107.0, -10.2), (103.7, -10.2), (103.7, -0.3),
    (102.2, 2.8), (102.9, 6.0), (101.8, 7.9), (99.7, 10.4), (97.9, 11.4), (96.0, 11.1), (94.1, 8.9), (92.1, 8.5),
    (90.9, 6.4), (91.4, 4.9), (93.5, 2.2), (93.7, 0.5), (94.0, -0.1), (86.7, -0.1), (86.6, 3.8), (43.8, 3.8),
    (43.2, 5.4), (41.0, 6.4), (38.8, 5.6), (38.1, 3.3), (38.8, 1.5), (40.8, 0.6), (40.8, -0.1), (37.3, -0.1),
    (37.2, 9.0), (34.5, 9.0), (34.6, 6.3), (26.2, 6.3), (26.3, 0.0),
]


def draw(h):
    s = h.site(53.3, 41.3827172, 2.1663617)
    part = h.part
    p = []
    top = 23.0
    # The gallery block behind the ramp hall, its gridded wall the backdrop of the square front.
    p.append(part(s.ring([(47.5, -10.0), (103.7, -10.0), (107.0, -10.2), (107.0, -25.5), (100.1, -25.6),
                          (100.1, -32.2), (48.0, -32.3), (47.4, -20.3)]), 0, top))
    p.append(part(s.box(29.1, 47.5, -10.0, -20.4), 0, top))
    # Behind the curved tower the block comes forward to the front line.
    p.append(part(s.box(86.7, 103.7, -10.0, -0.2), 0, top))
    # The west wing: offices on seven levels, with a slanted inner side towards the drum.
    p.append(part(s.ring([(0.0, -10.0), (19.8, -10.0), (18.1, -19.1), (18.5, -25.3), (23.6, -39.2),
                          (20.6, -37.3), (0.2, -37.3)]), 0, top))
    # The drum in its open recess on the back, through all floors.
    p.append(part(s.circle(34.6, -21.8, 11.8), 0, 21.5))
    # The low south-west front block, in the plane of the ramp hall.
    p.append(part(s.box(0.0, 26.3, -10.0, 0.0), 0, 19.5))
    # The ramp hall: glass, its middle pushed forward to the square.
    hall = 18.5
    p.append(part(s.box(26.3, 86.7, -10.0, 0.0), 0, hall))
    p.append(part(s.box(43.8, 86.6, 0.0, 3.8), 0, hall))
    # The fins over the ramp hall, standing across it.
    for i in range(9):
        a = 39.0 + 5.8 * i
        p.append(part(s.box(a, a + 0.6, -9.5, 2.0), hall, 21.0))
    # The small round entrance drum and the low wall before the front block, as the aerial shows them.
    p.append(part(s.circle(41.0, 3.4, 3.0, 20), 0, 4.0))
    p.append(part(s.box(26.2, 37.2, 6.3, 9.0), 0, 4.0))
    # The curved tower at the north-east end, standing on pilotis over the square front.
    tower = [(103.7, -0.3), (102.2, 2.8), (102.9, 6.0), (101.8, 7.9), (99.7, 10.4), (97.9, 11.4), (96.0, 11.1),
             (94.1, 8.9), (92.1, 8.5), (90.9, 6.4), (91.4, 4.9), (93.5, 2.2), (93.7, 0.5), (94.0, -0.3)]
    p.append(part(s.ring(tower), 4.0, top))
    p.append(part(s.ring([(103.7 + 0.6, -0.3), (102.8, 2.8), (103.6, 6.2), (102.3, 8.5), (100.0, 11.1),
                          (97.9, 12.1), (95.6, 11.8), (93.6, 9.5), (91.6, 9.2), (90.2, 6.5), (90.8, 4.6),
                          (92.9, 2.0), (93.1, -0.3)]), 4.0, 4.8))
    p.append(part(s.circle(91.0, 3.0, 3.6, 20), 4.0, 21.5))   # the lower lobe on its south-west side
    p.append(part(s.box(93.0, 101.0, -0.2, 4.5), 0, 4.0))     # the glazed ground floor under it
    for a, o in ((95.0, 9.0), (100.0, 8.5), (90.5, 5.5)):
        p.append(part(s.circle(a, o, 0.5, 12), 0, 4.0))
    o = s.ring(OUTLINE)
    # Its mark: the square front, the low block, the glass ramp hall with its fins, the curved tower on pilotis.
    mark = ['.......###.',
            '..#.#.#####',
            '###########',
            '##.....####',
            '###########',
            '##.....####',
            '###########',
            '##.....#.#.',
            '###########']
    # Seen from the Placa dels Angels, looking north-west at the front.
    return {'o': [o], 'p': p, 'v': 323, 'g': mark}
