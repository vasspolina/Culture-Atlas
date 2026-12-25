"""Vatican Museums, Vatican City (Bramante's Belvedere Court from 1506, Pirro Ligorio's Nicchione 1565, Mascherino's
Tower of the Winds 1580, Fontana's Library wing 1589, Simonetti and Camporese's Museo Pio-Clementino 1771 to 1793,
Stern's Braccio Nuovo 1822, Beltrami's Pinacoteca and Momo's entrance ramp 1932, the Passarelli wing 1970).

Plan: OpenStreetMap (read again in December 2026): the Belvedere outline with its courts, the Casino del Belvedere
round its octagonal court, the Stanze, the Torre Borgia, the Sistine Chapel, the Braccio Nuovo, the Pinacoteca, the
Atrio dei Quattro Cancelli, the halls of the Pio-Clementino, the 1970 wing and the entrance building. Compared with
Esri's satellite picture, which places the Tower of the Winds, the Nicchione's true width (26 m across the front) and
the glass dome over Momo's spiral ramp (it is not in the entrance building on the Viale Vaticano).

Heights: measured from a photograph taken north from the dome of St Peter's, its camera solved from 20 or so mapped
corners and the horizon (about 2 m either way), and checked by eye against three more photographs from the dome, the
Pigna court and the Pinacoteca. Above the floor of the Cortile del Belvedere it gives, for the eaves: long galleries
37 to 43 (the east one 30 north of its green roofs, 35 along the Pigna), Library wing 29, Braccio Nuovo 35, Stanze 40,
Torre Borgia 49, Sistine Chapel 39 at the wall walk, 43 at the attic and 48 at the ridge, Tower of the Winds 52,
Nicchione 50 and 56 with its loggia, Pinacoteca 37. The ground comes out at 14 beside the Library, 26 in the Cortile
della Pigna and 17 before the Pinacoteca. (The tower's published 73 m can only be above the sea; it puts the court's
floor at about 21 m.) So the roofs run nearly level while the ground climbs.

The map is flat, so each stretch stands on its own ground and the level roofs step down northward: south of along = -30
heights are above the Cortile del Belvedere's floor (the Sistine Chapel too, though it stands on higher ground and
shows only about 37 m to the west), from -30 to 38 they are above ground 14 m higher, north of that above the Pigna's.

Still estimated: the entrance building, the Casino del Belvedere, the 1970 wing, the roofs round the spiral ramp and its
dome (in shadow or hidden in the pictures), and the halls behind the Nicchione. Published: the Sala Rotonda 21.6 m
across; the Sistine Chapel 40.9 by 13.4 m and 20.7 m high inside.

`along` runs north (bearing 356.7) from the Sistine Chapel up the two galleries to the Nicchione; `out` runs east.
"""
import math


def draw(h):
    s = h.site(356.7)
    part = h.part
    p = []

    def block(a0, a1, o0, o1, top, roof=0, shape='', base=0):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    def ring(pts, top, roof=0, shape='', base=0):
        p.append(part(s.ring(pts), base, top, roof, shape))

    # South: above the floor of the Cortile del Belvedere. The west gallery (Maps), and the east one, lower to the
    # north, raised under green roofs to the south.
    block(-162, -30, -46, -36, 40.5, 2.5, 'hipped')
    block(-88, -30, 36, 46, 32.5, 2.5, 'hipped')
    block(-165, -88, 34, 46, 39, 2.5, 'hipped')
    # The Library wing (Salone Sistino) across the court.
    block(-30, -7, -36, 36, 32.5, 3.5, 'hipped')
    # The Stanze block, the Torre Borgia with its smaller top storey, the range that runs slantwise from it to the
    # east gallery, and the narrow link from the tower to the Sistine Chapel, with an open court either side.
    ring([(-197, -46), (-162, -46), (-162, -26), (-169, -24), (-182, -24), (-195, -22)], 45, 5, 'hipped')
    ring([(-182, -24), (-200, -21), (-197, -2), (-179, -5)], 45)
    ring([(-183.5, -22.2), (-198.3, -19.8), (-195.6, -3.8), (-180.7, -6.3)], 53, 4, 'pyramidal', 45)
    ring([(-197, -2), (-193, -3), (-190, 6), (-193, 7), (-186, 26), (-181, 41), (-165, 46), (-164, 25), (-172, 22),
          (-176, 7), (-179, -5)], 41)
    block(-212, -199, -23, -18, 40)
    # The Sistine Chapel: the tall brick box up to its wall walk, and the attic set back on it under a gabled roof.
    block(-236, -212, -58, -11, 39)
    block(-233.5, -214.5, -55.5, -13.5, 48.5, 5, 'gabled', 39)
    # Middle: above ground 14 m higher. The galleries, and the rooms either side of the Cortile della Biblioteca.
    block(-30, 38, -46, -36, 29, 3, 'hipped')
    block(-30, 38, 36, 46, 23, 2, 'hipped')
    block(-7, 15, -36, -27, 24)
    block(-7, 15, 20, 36, 14)
    # The Tower of the Winds on the west gallery, with its lower terrace on the court side.
    block(19, 33, -46, -37, 38)
    block(19, 31, -37, -29, 30)
    # The Braccio Nuovo: its south apse under a low glazed dome, its portico to the north.
    block(15, 27, -36, 36, 21)
    block(27, 37, -36, -29, 21)
    block(27, 37, 27, 36, 17)
    block(27, 43, -9, 10, 21)
    p.append(part(s.circle(21, 0, 8, 24), 0, 25, 3.5, 'dome'))
    # North: above the Cortile della Pigna. The west gallery (Candelabra) steps up near its end; the east one
    # (Chiaramonti) is low.
    block(38, 62, -46, -36, 16, 2, 'hipped')
    block(62, 158, -46, -36, 19.5, 2, 'hipped')
    block(38, 160, 36, 46, 11.5, 2, 'hipped')
    # The court's north wings and the Nicchione: a half-round niche in a tall block, half-domed, crowned by a
    # half-ring loggia open to the court.
    block(148, 162, -36, -13, 19, 3, 'hipped')
    block(148, 158, 13, 36, 18.5, 3, 'hipped')
    p.append(part(s.arc(150, 0, 9.5, 14, -90, 90, 16), 0, 24))
    block(146, 150, -14, -9.5, 24)
    block(146, 150, 9.5, 14, 24)
    p.append(part(s.ring([(146, -9.5), (150, -9.5)] + [(150 + 9.5 * math.cos(math.radians(t)), 9.5 * math.sin(math.radians(t)))
                                                        for t in range(-80, 81, 10)] + [(150, 9.5), (146, 9.5)]), 21.5, 24))
    p.append(part(s.arc(150, 0, 7, 14, -90, 90, 16), 24, 30))
    # Behind it, Innocent VIII's Belvedere villa round the Octagonal Court, set askew to the galleries.
    villa = part(s.ring([(199, -1), (190, -4), (180, -5), (159, -10), (158.5, 46), (166, 47), (167, 56),
                         (182, 56), (184, 47), (188, 47), (195, 20), (203, 22), (206, 11), (197, 8)]), 0, 16)
    villa[0].append(s.ring([(178, 17), (175, 13), (162, 9), (160, 12), (159.5, 26), (161, 30), (169, 33), (173, 31)]))
    p.append(villa)
    # The Pio-Clementino: the Animals and Muses halls, the Greek Cross hall, the Sala Rotonda under its tiled cone.
    ring([(206, -35), (201, -34), (197, -16), (186, -28), (184, -22), (186, -19), (183, -11), (171, -13), (169, -8), (180, -5), (189, -2), (203, -4), (211, -6),
          (209, -16), (211, -17)], 15, 0)
    ring([(187, -29), (176, -31), (175, -25), (172, -23), (169, -15), (171, -13), (183, -11), (186, -19), (184, -22)], 17, 2, 'hipped')
    block(160, 174, -50, -31, 20, 3, 'hipped')
    p.append(part(s.circle(185, -41, 12, 28), 0, 27, 4, 'cone'))
    # The Atrio dei Quattro Cancelli and its dome, where the west gallery ends.
    block(127, 144, -58, -46, 18)
    p.append(part(s.circle(135.5, -51.5, 6, 20), 18, 23, 5, 'dome'))
    # West of it, the glass roof over the Cortile delle Corazze, the roofs round Momo's spiral ramp and its glass dome.
    ring([(200, -61), (197, -50), (158, -50), (157, -56), (138, -58), (138, -76), (164, -72), (197, -77)], 6.5)
    ring([(164, -72), (166, -87), (173, -93), (184, -93), (195, -91), (197, -77)], 9)
    p.append(part(s.circle(181, -80, 6.5, 8), 9, 12, 3, 'pyramidal'))
    ring([(139, -91), (138, -76), (164, -72), (166, -87), (162, -87)], 16.5, 2.5, 'hipped')
    # The entrance building on the Viale Vaticano.
    ring([(208, -52), (229, -56), (242, -9), (235, -8), (228, -3), (223, 5), (218, 0), (217, -9)], 14)
    # The low arcade on two sides of the open terrace before the Atrio.
    ring([(127, -58), (138, -58), (138, -86), (126, -86), (126, -95), (110, -95), (110, -81), (132, -81), (132, -58)], 5)
    # West, in the gardens: the 1970 wing (Gregoriano Profano) and the Pinacoteca, two ends and a centre standing
    # forward of its long body.
    ring([(139, -91), (137, -132), (134, -132), (134, -143), (136, -143), (134, -206), (147, -206), (146, -211),
          (167, -212), (168, -187), (159, -186), (160, -177), (168, -177), (169, -165), (160, -165), (161, -155),
          (170, -156), (171, -144), (165, -143), (166, -134), (172, -134), (173, -122), (163, -121), (163, -112),
          (174, -113), (175, -100), (164, -100), (162, -87)], 12)
    block(89, 113, -188, -111, 21.5, 2, 'hipped')
    block(79, 110, -206, -188, 22.5, 3, 'hipped')
    block(84, 116, -111, -93, 22.5, 3, 'hipped')
    block(87, 113, -158, -139, 21.5, 2, 'hipped')
    # The ground: OpenStreetMap's outline, with the three courts cut out (Belvedere, Biblioteca, Pigna).
    o = [h.mapped['o'][0],
         s.ring([(-162, -36), (-30, -36), (-30, 34), (-164, 34), (-164, 25), (-172, 22), (-179, -5), (-169, -24), (-162, -26)]),
         s.box(-7, 15, -27, 20), s.box(38, 146, -36, 36)]
    # Its mark: the Nicchione, the great niche with the pine cone in it, between the court's wings.
    mark = ['...#####...',
            '..#.....#..',
            '.#...#...#.',
            '.#..###..#.',
            '.#..###..#.',
            '####.#.####',
            '#.#######.#',
            '###########']
    # Seen as from the dome of St Peter's: the camera looks north over the Sistine Chapel and up the courts.
    return {'o': o, 'p': p, 'v': 357, 'g': mark}
