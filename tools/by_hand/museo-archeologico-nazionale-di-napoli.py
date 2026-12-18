"""Museo Archeologico Nazionale di Napoli: the Palazzo degli Studi, Naples (cavalry barracks begun 1586; made the
university by Giulio Cesare Fontana, 1612 to 1615; roof of the Gran Salone by Giovanni Antonio Medrano from 1735;
turned into the museum by Ferdinando Fuga from 1777 and Pompeo Schiantarelli from 1780; east wing finished 1920).

OpenStreetMap (relation 3824019, tagged with the museum's name) outlines the palace well, about 150 m along Piazza Museo
and 74 m deep, with its two courts, but gives it only "3 levels" and no roofs. The outline is kept here (taken to
0.1 m in the frame below). Sources: an Esri World Imagery aerial (z19) laid over the OpenStreetMap rings, which shows the
courts where they are mapped, hipped tile roofs on the west and front wings, flat terraces on the rear wings, and down
the middle, between the courts, one long roof from a pediment on the front to a hip at the back; and the Commons
photograph "Natmuseumnaples.jpg" (the front from the west along Piazza Museo), which shows three tall storeys under a
plain cornice, the central three bays standing forward under a pediment with a clock and a bell frame, and behind
them the block of the Gran Salone (Salone della Meridiana) rising above the wings under its own roof.
Published: the plan from OpenStreetMap; the Gran Salone, 54 x 20 x 27 m (it.wikipedia, Palazzo degli Studi), which
fixes that the middle block stands well above the wings. Estimated from the photograph: the cornice of the wings, 23 m
(three storeys of about 8, 8 and 7 m); their roofs, 3 m; the eaves of the Salone block, 28 m, and its ridge, 37 m
(floor of the Salone at the first floor, about 9 m, plus its 27 m, under Medrano's raised truss roof); the pediment,
30.5 m at its apex, and the bell frame on it, 33.5 m.
`along` runs east-north-east along the front, from the west corner on Via Santa Teresa degli Scalzi (along 0) to the
east corner (along 150); `out` runs south-south-east, toward Piazza Museo: the front is at out 0, the central bays
stand forward to out 3.4, the back is at out -74.
"""

OUTLINE = [(-0.5, -74.1), (-0.4, -65.9), (-0.3, -50.8), (-0.2, -40.4), (-0.1, -32.0), (-0.1, -24.1), (-0.1, -15.9),
           (0.0, 0.0), (16.2, 0.0), (19.9, 0.1), (23.4, 0.1), (40.2, 0.1), (54.6, -0.1), (62.1, -0.2), (62.2, 3.4),
           (74.5, 3.4), (87.6, 3.5), (87.6, 0.4), (132.4, 0.2), (143.6, 0.1), (148.9, 0.1), (149.6, -33.1),
           (149.7, -40.2), (149.9, -48.5), (150.1, -57.1), (150.4, -74.3), (134.6, -74.3), (126.7, -74.3),
           (116.9, -74.3), (110.0, -74.2), (103.0, -74.1)]


def draw(h):
    s = h.site(72, 40.8530801, 14.2497591)
    part = h.part
    p = []
    CORNICE, WING = 23.0, 26.0
    # West half, round the west court (court: along 24.4 to 62, out -49.5 to -26).
    p.append(part(s.box(-0.3, 24.4, -74.1, 0), 0, WING, WING - CORNICE, 'hipped'))       # west wing, on the side street
    p.append(part(s.box(24.4, 62.1, -26.0, 0), 0, WING, WING - CORNICE, 'hipped'))       # front wing
    p.append(part(s.box(24.4, 62.1, -74.1, -49.5), 0, 24.5))                             # rear wing, terrace
    # East half, round the east court (court: along 89.6 to 124.8, out -49.5 to -26).
    p.append(part(s.ring([(124.8, 0.1), (148.9, 0.1), (150.4, -74.3), (124.8, -74.3)]), 0, WING, WING - CORNICE, 'hipped'))
    p.append(part(s.box(89.6, 124.8, -26.0, 0.2), 0, WING, WING - CORNICE, 'hipped'))   # front wing
    p.append(part(s.box(89.6, 124.8, -74.3, -49.5), 0, 24.5))                            # rear wing, terrace
    # The middle block between the courts: atrium and stair at the front, the Gran Salone over them, hipped at the back.
    p.append(part(s.box(62.1, 89.6, -74.2, -2.0), 0, 37.0, 9.0, 'hipped'))
    # The central bays standing forward on the front, and their pediment (ridge running back from the front).
    p.append(part(s.box(62.2, 87.6, -2.0, 3.4), 0, CORNICE + 1.0))
    p.append([[s.box(62.2, 87.6, -8.0, 3.4)], CORNICE + 1.0, 30.5, 6.5, 'gabled', None, 1])
    # The bell frame on the apex of the pediment.
    p.append(part(s.box(73.4, 76.4, 1.6, 3.4), 29.0, 33.5))
    mark = ['.....#.....',
            '....###....',
            '...##.##...',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '###########']
    # The front faces south-south-east onto Piazza Museo: the camera looks north-north-west at it.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 342, 'g': mark}
