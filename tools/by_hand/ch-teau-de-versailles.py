"""Chateau de Versailles, Versailles (Louis XIII's hunting lodge, 1623 and 1631 to 1634; envelope Louis Le Vau, 1668
to 1670; Hall of Mirrors and the north and south wings Jules Hardouin-Mansart, 1678 to 1689; Royal Chapel Hardouin-Mansart
and Robert de Cotte, 1699 to 1710; Opera Ange-Jacques Gabriel, 1770; Gabriel wing 1771 to 1774; Pavillon Dufour 1814 to 1820).

OpenStreetMap outlines the palace well (relation 1149002, from the cadastre and IGN imagery): the central block with its
courts, the north and south wings with their light courts, the Gabriel wing and the Pavillon Dufour. It stands it at one
height, 9.6 m, and leaves out the Royal Chapel, whose ring is mapped as a separate outer (relation 9087585). Here the
outline is kept and the chapel's ring is added to it from OpenStreetMap. The whole stands to 15 m, the cornice of
the old brick and stone chateau. The garden ranges rise above it to 21 m: Le Vau's envelope, the wings, the Gabriel
wing and the Dufour pavilion, each with a low slate roof behind its balustrade. The old chateau round the Cour de
Marbre and the Vieille aile carry tall mansards. The chapel rises over the north wing under its steep roof, and the
Opera at the far north end of the wing has a big hipped roof. Sources: aerial photographs on Wikimedia Commons, one
from the west over the Hall of Mirrors (ToucanWings), one from the north-west over the north wing ("Vue aerienne de
Versailles"), and a drone view into the Cour de Marbre (ToucanWings, 20 August 2014). Published: the chapel's height, 43 m (fr.wikipedia); the Hall of Mirrors, 73 m long and about
12.3 m to its vault. Estimated from the photographs: the garden front, 21 m to the balustrade (three storeys,
roughly a quarter of the 85 m return facade); the old chateau's cornice, 15 m, and its mansards, 24 to 25 m; the chapel's
walls, 27 m; the Opera roof, 32 m. `along` runs NNE (bearing 22) along the garden front, from the south wing's end
(along -172) to the Opera (along 250); `out` runs ESE, from the garden (the Hall of Mirrors front is at out = -21)
towards the town and the Place d'Armes. The Cour de Marbre lies at out 5 to 34, the Cour Royale at out 60 to 125.
"""


import math


def draw(h):
    s = h.site(22, 48.804425, 2.120285)
    part = h.part
    # The outline as OpenStreetMap maps it: the outer ring and its seven courts, in (along, out).
    outer = [(124, 117), (126, 117), (127, 123), (218, 123), (218, 130), (246, 129), (246, 122), (250, 122), (250, 85),
             (246, 85), (246, 63), (223, 63), (223, 65), (183, 65), (183, 63), (164, 63), (164, 65), (124, 66),
             (124, 64), (103, 64), (103, 66), (91, 65), (91, 54), (89, 54), (89, 43), (91, 43), (91, 33), (92, 31),
             (92, 24), (90, 22), (90, 16), (92, 16), (92, 9), (90, 7), (90, -2), (92, -2), (91, -9), (90, -9),
             (90, -21), (78, -20), (78, -22), (70, -21), (70, -20), (49, -20), (49, -22), (31, -22), (31, -20),
             (10, -20), (10, -22), (1, -22), (1, -20), (-10, -20), (-11, -9), (-12, -8), (-12, 1), (-10, 1), (-11, 8),
             (-12, 9), (-12, 17), (-10, 18), (-10, 21), (-11, 21), (-12, 34), (-11, 34), (-11, 46), (-10, 46),
             (-10, 65), (-26, 65), (-27, 63), (-45, 63), (-46, 65), (-89, 65), (-90, 63), (-105, 63), (-106, 65),
             (-148, 65), (-148, 63), (-172, 62), (-172, 74), (-171, 74), (-171, 78), (-172, 78), (-172, 88),
             (-171, 89), (-171, 123), (-155, 123), (-154, 122), (-108, 122), (-107, 123), (-85, 123), (-85, 122),
             (-39, 122), (-39, 124), (-23, 124), (-23, 108), (-24, 106), (-24, 79), (-6, 79), (-5, 107), (-9, 107),
             (-9, 110), (-11, 110), (-12, 122), (-9, 122), (-9, 124), (-6, 124), (-6, 127), (5, 127), (6, 124),
             (8, 124), (8, 123), (10, 123), (9, 107), (6, 107), (6, 70), (9, 70), (9, 60), (20, 60), (19, 35),
             (27, 34), (27, 5), (50, 5), (51, 34), (58, 34), (59, 60), (68, 60), (68, 68), (71, 68), (71, 72),
             (68, 72), (68, 88), (70, 88), (70, 108), (69, 108), (69, 121), (71, 121), (71, 124), (73, 124),
             (73, 126), (88, 126), (88, 124), (89, 124), (89, 121), (92, 121), (91, 108), (89, 108), (89, 85),
             (124, 84), (161, 84), (161, 108), (124, 108)]
    courts = [[(-122, 89), (-122, 110), (-134, 109), (-134, 100), (-149, 100), (-148, 109), (-153, 109), (-153, 89)],
              [(-48, 89), (-48, 108), (-70, 108), (-70, 89)],
              [(15, 20), (15, 28), (6, 28), (6, 20)],
              [(16, 3), (16, 10), (6, 10), (6, -2), (13, -2), (13, 3)],
              [(72, 20), (72, 28), (67, 28), (67, 20)],
              [(74, -1), (74, 9), (66, 9), (66, -1)],
              [(214, 83), (214, 107), (185, 107), (185, 83)]]
    # The Royal Chapel, a separate outer in OpenStreetMap: nave, apse to the east, and its small north annex.
    chapel = [(102.0, 84.8), (101.8, 117.1), (102.2, 119.2), (103.1, 121.5), (105.4, 124.4), (108.6, 126.5),
              (112.5, 127.3), (115.6, 127.0), (118.4, 126.0), (120.6, 124.4), (122.4, 122.3), (123.6, 119.9),
              (124.2, 117.2), (123.9, 107.8), (123.9, 104.7), (130.5, 104.6), (130.4, 97.9), (123.8, 98.0),
              (123.7, 84.5)]
    palace = [s.ring(outer)] + [s.ring(c) for c in courts]
    outline = palace + [s.ring(chapel)]

    p = [[palace, 0, 15.0, 0, '', None, 0]]

    def garden(a0, a1, o0, o1, top=21.0, cap=3.5):
        """A range of the garden front: walls to the balustrade, and the low slate roof behind it."""
        p.append(part(s.box(a0, a1, o0, o1), 15.0, top))
        p.append(part(s.box(a0 + 2.5, a1 - 2.5, o0 + 2.5, o1 - 2.5), top, top + cap, cap, 'hipped'))

    def mansard(a0, a1, o0, o1, top=24.0):
        p.append(part(s.box(a0, a1, o0, o1), 15.0, top, top - 15.0, 'mansard'))

    # Le Vau's envelope: the Hall of Mirrors front and its two returns on the north and south parterres.
    garden(-11, 91, -21, -2)
    garden(-11, 6, -2, 63)
    garden(74, 91, -2, 64)
    # The south wing (Aile du Midi), round its two light courts; the Cour des Princes stays open.
    garden(-172, -11, 62, 89)
    garden(-172, -23, 110, 123)
    garden(-172, -153, 89, 110)
    garden(-122, -70, 89, 110)
    garden(-48, -24, 89, 110)
    # The north wing (Aile du Nord): the garden range, the town range and the piece between its courts.
    garden(91, 218, 64, 84)
    garden(124, 218, 108, 123)
    garden(161, 185, 84, 108)
    # The Opera at the north end, under its big hipped roof.
    p.append(part(s.box(214, 250, 63, 128), 15.0, 21.0))
    p.append(part(s.box(219, 247, 69, 123), 21.0, 32.0, 11.0, 'hipped'))
    # The old chateau round the Cour de Marbre: brick and stone under tall mansards; the King's pavilion at the back.
    p.append(part(s.box(27, 50, -2, 5), 15.0, 20.0))
    p.append(part(s.box(29, 48, -2, 3), 20.0, 23.0, 3.0, 'hipped'))
    mansard(16, 27, -2, 34, 25.0)
    mansard(50, 66, -2, 34, 25.0)
    mansard(8, 20, 28, 60)
    mansard(58, 74, 28, 60)
    # The Vieille aile on the south side of the Cour Royale, and the Pavillon Dufour at its end.
    mansard(-5, 8, 60, 107, 25.0)
    p.append(part(s.box(-12, 10, 107, 127), 15.0, 21.0))
    p.append(part(s.box(-9, 7, 110, 124), 21.0, 23.5, 2.5, 'hipped'))
    # The Gabriel wing on the north side of the Cour Royale.
    garden(68, 91, 60, 108)
    garden(69, 92, 108, 126)
    # The Royal Chapel: walls to 27 m, the steep nave roof to 42 m, the half-round apse roof.
    p.append(part(s.ring(chapel), 0, 27.0))
    p.append(part(s.box(102, 124, 84.5, 116), 27.0, 42.0, 15.0, 'hipped'))
    apse = [(113 + 11 * math.sin(math.radians(a)), 116 + 11 * math.cos(math.radians(a))) for a in range(-90, 91, 15)]
    p.append(part(s.ring(apse), 27.0, 38.0, 11.0, 'cone'))

    # Its mark: the Cour de Marbre seen from the gate: mansard wings either side, the King's pavilion between.
    mark = ['.....#.....',
            '....###....',
            '##..###..##',
            '###.###.###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '...........',
            '###########']
    # Seen from the Place d'Armes, looking WNW up the Cour Royale to the Cour de Marbre.
    return {'o': outline, 'p': p, 'v': 292, 'g': mark}
