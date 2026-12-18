"""Vatican Museums, Vatican City (Bramante's Belvedere Court from 1506, Pirro Ligorio's Nicchione 1565, Fontana's
Library wing 1589, Simonetti and Camporese's Museo Pio-Clementino 1771 to 1793, Stern's Braccio Nuovo 1822, Beltrami's
Pinacoteca and Momo's entrance ramp 1932, the Passarelli wing 1970).

OpenStreetMap maps the Belvedere complex as one outline (the right building: 395 m by 93 m, the pin inside it, in the
Cortile della Biblioteca) and no parts, so it stood as a slab with its three courts filled in. Here the outline is kept
and the courts are cut out of it. Positions are from OpenStreetMap: that outline, and the footprints it maps beside it
for the Braccio Nuovo, the Torre Borgia, the Sistine Chapel, the Pinacoteca, the Atrio dei Quattro Cancelli, the halls
of the Pio-Clementino, the 1970 wing and the entrance building (read in December 2026). Published figures: the Sala
Rotonda 21.6 m across and 22 m high inside; the Sistine Chapel 40.9 by 13.4 m and 20.7 m high inside (its outer walls
stand higher, about 27 m here). Every other height is an estimate from memory of the aerial views from the dome of St
Peter's; Wikimedia Commons was refusing downloads when this was drawn, so no photograph was compared. The ground
climbs about 15 m from the Cortile del Belvedere to the Cortile della Pigna while the galleries' roof stays level; on
the flat map the two long galleries therefore step down northward, 24, 19 and 13 m. Where the spiral ramp's glass dome
sits inside the entrance building is a guess.

`along` runs north (bearing 356.7) from the Sistine Chapel up the two galleries to the Nicchione; `out` runs east. The
galleries are at out = -46..-36 and 36..46; the Library wing at along = -27..-11, the Braccio Nuovo at 15..27, the
Nicchione's wall at 148..162; the Sistine Chapel at along = -236..-212.
"""


def draw(h):
    s = h.site(356.7)
    part = h.part
    p = []

    def block(a0, a1, o0, o1, top, roof=0, shape='', base=0):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The two long galleries, west (Maps, Tapestries, Candelabra) and east (Chiaramonti, Lapidaria), in three steps.
    for a0, a1, top in ((-197, -27, 24), (-27, 38, 19), (38, 160, 13)):
        block(a0, a1, -46, -36, top, 2, 'hipped')
        block(max(a0, -168), a1, 36, 46, top, 2, 'hipped')
    # The palace wing that closes the Cortile del Belvedere to the south (Borgia apartments, Raphael's rooms),
    # the Torre Borgia on it, and the range that runs on to the Sistine Chapel.
    block(-197, -168, -46, 40, 28, 3, 'hipped')
    p.append(part(s.ring([(-182, -24), (-200, -21), (-197, -2), (-179, -5)]), 0, 37))
    block(-212, -197, -46, -3, 26)
    # The Sistine Chapel: a tall plain box, its long side east to west, under a low roof.
    block(-236, -212, -58, -11, 31, 4, 'gabled')
    # The Library wing (Salone Sistino) across the court, and the Braccio Nuovo with its apse and low dome.
    block(-27, -11, -36, 36, 26, 3, 'hipped')
    block(15, 27, -36, 36, 13, 2, 'hipped')
    block(27, 37, -36, -29, 13)
    block(27, 37, 27, 36, 13)
    block(27, 43, -9, 10, 13)
    p.append(part(s.circle(21, 0, 8, 24), 13, 18, 5, 'dome'))
    # The north wall of the Cortile della Pigna and the Nicchione: a half-round niche open to the court, with the
    # half-ring loggia that crowns it.
    block(148, 162, -36, -17, 16)
    block(148, 162, 17, 36, 16)
    p.append(part(s.arc(148, 0, 12, 17, -90, 90, 16), 0, 26))
    p.append(part(s.arc(148, 0, 14, 17, -90, 90, 16), 26, 30))
    block(144, 150, -17, -12, 26)
    block(144, 150, 12, 17, 26)
    # Behind it, Innocent VIII's Belvedere villa round the Octagonal Court.
    block(162, 206, -2, 13, 16)
    block(162, 206, 31, 45, 16)
    block(162, 175, 13, 31, 16)
    block(193, 206, 13, 31, 16)
    # The Pio-Clementino: the Animals and Muses halls, the Sala Rotonda under its dome, the Greek Cross hall and stair.
    block(180, 210, -35, -2, 15, 2, 'hipped')
    p.append(part(s.circle(185, -41, 12.5, 28), 0, 24, 8, 'dome'))
    p.append(part(s.ring([(200, -61), (197, -49), (170, -49), (157, -50), (157, -56), (137, -58), (138, -76), (164, -72),
                          (166, -87), (173, -93), (184, -93), (195, -91)]), 0, 17))
    # The Atrio dei Quattro Cancelli and its dome, where the west gallery ends.
    block(127, 144, -58, -45, 16)
    p.append(part(s.circle(135.5, -51.5, 6, 20), 16, 22, 6, 'dome'))
    # The entrance building on the Viale Vaticano, with the glass dome over the spiral ramp.
    p.append(part(s.ring([(208, -52), (229, -56), (242, -9), (235, -8), (228, -3), (223, 5), (218, 0), (217, -9)]), 0, 14))
    p.append(part(s.circle(226, -22, 8, 20), 14, 19, 5, 'dome'))
    # West, in the gardens: the link range, the 1970 wing (Gregoriano Profano) and the Pinacoteca with its three
    # pavilions.
    block(76, 132, -84, -58, 10)
    block(134, 172, -210, -90, 12)
    block(89, 114, -206, -93, 17, 3, 'hipped')
    block(79, 116, -206, -188, 20, 3, 'hipped')
    block(84, 116, -111, -93, 20, 3, 'hipped')
    block(87, 115, -158, -140, 21, 3, 'hipped')
    # The ground: OpenStreetMap's outline, with the three courts cut out (Belvedere, Biblioteca, Pigna).
    o = [h.mapped['o'][0], s.box(-168, -27, -36, 36), s.box(-11, 15, -36, 36), s.box(38, 148, -36, 36)]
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
