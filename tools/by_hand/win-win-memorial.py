"""Win-Win Memorial, Chroy Changvar, Phnom Penh (Cambodian government, built 2016 to 2018; inaugurated 29 December 2018).

A stepped square base with eight pools at its rim, a round drum with sloping buttress walls on top of it, and a
three-armed obelisk with a short spire. Sources: Esri World Imagery at zoom 18 (the square plaza with its eight pools,
three terrace rings and the round drum, all square to one another); OpenStreetMap's ways for the plaza (612043052,
a square 118 m a side), the terraces (993549458/9/460: 82, 68 and 54 m), the drum (993552707, about 35 m across) and
the obelisk (993552718, a Y in plan); photographs from the main approach (movetocambodia.com, Pete Ford; COTCA archive
items SBG-001, SBG-002, SBG-003, January 2020).
Published: overall height 54 m (Wikipedia, VietnamPlus), obelisk 33 m and a 117 m engraved base (COTCA, The Diplomat).
The press calls the base a pentagon; the aerial view shows a square, and the square is drawn.
Estimated from the far photograph (SBG-001, scaled to the 54 m total): terraces 7 m in all, drum and core to 21 m,
the shaft from 21 m to 50 m, the spire to 54 m; the terrace steps, the drum's taper and the arm widths are estimates.
The door and the main stair face west-northwest, toward Win Win Boulevard and the car park, in the hollow between two
of the obelisk's arms; the third arm points east-southeast.
`along` runs along the front (west-northwest) side of the square, from its south-southwest corner to its north-northeast
one (bearing 26); `out` runs from the front to the back (bearing 116). The middle of the drum is the origin; the front
edge of the plaza is at out = -59.
"""
import math


def draw(h):
    s = h.site(26, 11.678641, 104.885258)
    part = h.part
    p = []

    # The plaza deck with the eight pools at its rim, 118 m square, and the three terraces of the bas-relief base.
    p.append(part(s.box(-59, 59, -59, 59), 0, 0.5))
    for half, top in ((41, 2.6), (34, 4.8), (27, 7.0)):
        p.append(part(s.box(-half, half, -half, half), 0, top))

    # The drum: sloping buttress walls round the core, drawn as rings that step in.
    z = 7.0
    for radius, height in ((17.5, 2.0), (16.5, 2.0), (15.0, 2.0), (13.0, 1.5)):
        p.append(part(s.circle(0, 0, radius, 36), z, z + height))
        z += height

    def star(r_arm, r_in, half_w, rot=90):
        """A three-armed plan: arms out to r_arm, half_w wide at the tip, hollows at r_in; one arm along `rot`."""
        pts = []
        for k in range(3):
            t = math.radians(rot + 120 * k)
            ta, to = math.cos(t), math.sin(t)
            na, no = -to, ta
            pts.append((r_arm * ta - half_w * na, r_arm * to - half_w * no))
            pts.append((r_arm * ta + half_w * na, r_arm * to + half_w * no))
            m = math.radians(rot + 120 * k + 60)
            pts.append((r_in * math.cos(m), r_in * math.sin(m)))
        return s.ring(pts)

    # The core under the carved cornice: a triangle with cut corners, its flat face (with the door) to the front.
    p.append(part(star(8.5, 6.0, 3.5), z, 19.8))
    p.append(part(star(9.0, 6.3, 3.7), 19.8, 21.0))

    # The obelisk: three arms, tapering from 21 m to 50 m, the hollow between two arms toward the front.
    z, levels = 21.0, 14
    for i in range(levels):
        f = 1 - 0.38 * i / (levels - 1)
        top = 21.0 + 29.0 * (i + 1) / levels
        roof = 1.5 if i == levels - 1 else 0
        p.append(part(star(5.8 * f, 2.6 * f, 1.6 * f), z, top, roof, 'pyramidal' if roof else ''))
        z = top

    # The spire.
    p.append(part(s.circle(0, 0, 0.5, 8), 50.0, 54.0, 4.0, 'cone'))

    mark = [
        '.....#.....',
        '....###....',
        '....###....',
        '....###....',
        '....###....',
        '....###....',
        '...#####...',
        '..#######..',
        '..#######..',
        '.#########.',
        '###########',
    ]
    return {'o': [s.box(-59, 59, -59, 59)], 'p': p, 'v': 116, 'g': mark}
