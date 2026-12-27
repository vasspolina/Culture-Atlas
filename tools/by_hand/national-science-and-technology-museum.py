"""National Science and Technology Museum, Kaohsiung, the north hall (opened November 1997): granite-faced blocks and a
drum strung on one long steel-framed gallery that cuts through them from north-west to south-east. The entrance block
stands to the south-west over a raised plaza, with its opening bridged by a truss; glass roofs cover the hall behind it;
an angled block of galleries closes the north-west end and the drum of the big-screen cinema, round a glass cylinder, the
south-east end.

Plan: OpenStreetMap's outline, with the roofs from the Esri picture of 11 February 2026, moved back for the lean of the
walls there (about 0.8 m to the east for each metre of height). No height is published: 28 m for the north-west block is
measured from its shadow, the others (24 for the entrance block, 27 for the two eastern blocks, 20 for the drum, 25 for its
cylinder) follow from how far each roof leans; good to about 3 m. The look is from photographs of the entrance and one from
the south-west; no photograph seen shows the north and east sides, whose blocks are plain here for that reason. The south
hall across the road, the solar shelters and the garden pieces are left out.
`along` runs east, `out` runs south.
"""
import math


def draw(h):
    s = h.site(90, 22.6417, 120.3227)
    p = []

    def add(en, base, top):
        p.append(h.part(s.ring([(e, -n) for e, n in en]), base, top))

    def fan(e, n, r0, r1, b0, b1, base, top, k=24):
        """A piece of a ring from bearing b0 to b1."""
        t = [math.radians(b0 + (b1 - b0) * i / k) for i in range(k + 1)]
        add([(e + r1 * math.sin(x), n + r1 * math.cos(x)) for x in t] + [(e + r0 * math.sin(x), n + r0 * math.cos(x)) for x in reversed(t)], base, top)

    # The gallery block to the north-west, two arms and a lower terrace in the corner between them.
    add([(-95, 100), (-26, 91), (-29, 62), (-57, 64), (-60, 30), (-99, 31)], 0, 28)
    add([(-57, 64), (-41, 63), (-36, 50), (-46, 35), (-60, 38)], 0, 22)
    # The entrance block: the west and south wings, and the bridged opening over the plaza door.
    add([(-51.5, 8), (-50, 24), (-42, 30), (-36, 24), (-41, -14), (-53, -14)], 0, 24)
    add([(-53, -14), (-41, -14), (-41, -37), (8, -40), (18, -45), (11, -50), (-55, -47)], 0, 24)
    # The glass roofs of the hall, either side of the long gallery.
    add([(-39, 10), (-28, 14), (14, -34), (8, -40), (-41, -37)], 0, 19)
    add([(-20, 32), (-6, 34), (17, 33), (28, 11), (29, -20), (14, -14)], 0, 17)
    add([(-7, 17), (6, 21), (20, 19), (26, 6), (26, -12), (17, -20)], 17, 20)
    # The two eastern blocks.
    add([(-11, 53), (17, 52), (17, 33), (-11, 34)], 0, 27)
    add([(28, 12), (50, 11), (49, -22), (27, -21)], 0, 27)
    # The long gallery through them all.
    add([(-55, 41), (-45, 51), (53, -62), (44, -72)], 0, 24)
    # The drum: its high half to the north-east, the low ring and court to the south-west, the glass cylinder.
    fan(57, -82, 17, 38, -25, 140, 0, 20, 30)
    fan(57, -82, 17, 38, 140, 180, 0, 8, 10)
    fan(57, -82, 17, 38, 198, 232, 0, 8, 10)
    fan(57, -82, 28, 38, 250, 312, 0, 8, 14)
    p.append(h.part(s.circle(57, 82, 17, 36), 0, 25))
    # The raised plaza before the door.
    add([(-112, 2), (-52, -1), (-54, -25), (-110, -22)], 0, 4)
    mark = ['..........#',
            '###....###.',
            '###...###..',
            '###..###...',
            '....###....',
            '######.....',
            '####.......',
            '#####..###.',
            '#####.##.##',
            '......#...#',
            '.......###.']
    o = [(-95, 100), (-26, 91), (-29, 62), (-41, 63), (-38, 48), (-22, 53), (17, 52), (17, 33), (28, 12), (50, 11), (49, -22), (28, -38), (47, -45), (57, -44),
         (76, -49), (90, -63), (95, -82), (90, -101), (76, -115), (57, -120), (38, -115), (24, -101), (19, -82), (24, -63), (28, -58), (18, -45), (11, -50),
         (-55, -47), (-50, 24), (-60, 30), (-99, 31)]
    return {'o': [s.ring([(e, -n) for e, n in o])], 'p': p, 'v': 48, 'g': mark}
