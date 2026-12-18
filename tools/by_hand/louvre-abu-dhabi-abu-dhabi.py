"""Louvre Abu Dhabi, Saadiyat Island (Jean Nouvel, opened 2017).

From the architect's model of the museum (Wikimedia Commons, "Jean nouvel, modellino del louvre abu dhabi.jpg"), which
shows the dome over most of a cluster of white flat-roofed blocks with more of them spilling out on two sides, and from
the published figures: a perforated steel dome 180 m across, its crown about 36 m above the ground, its rim about 9 m
up on four piers hidden among the buildings, over about 55 blocks set on one street grid like a medina in the sea.
OpenStreetMap maps one outline for the whole cluster (about 270 by 300 m, kept here as the ground) and the dome as a
circle 185 m across; the dome's middle and the grid's bearing (52 degrees) are taken from those. The blocks themselves
are not mapped one by one: their places inside the outline, their sizes (mostly 20 to 34 m) and their heights (5 to
14 m) are estimates from the model, fewer and larger than the real ones. The dome is a stack of narrowing discs from
9.5 m to 36 m. `along` runs north-east with the street grid, towards the shore; `out` runs south-east; (0, 0) is the
middle of the dome, about 19 m north-west of the pin.
"""


def draw(h):
    s = h.site(52, 24.533776, 54.398445)
    part = h.part
    p = []
    # The medina: white flat-roofed blocks on one grid with lanes between, (along 0, along 1, out 0, out 1, height).
    # Under the dome they stay below its rim near the edge and stand taller towards the middle.
    blocks = [
        # the north-west edge, towards the open sea
        (-16, 12, -108, -90, 7), (14, 33, -106, -88, 9), (37, 41, -136, -98, 5), (56, 75, -101, -82, 6),
        (-52, -22, -85, -66, 6), (-18, 8, -86, -56, 8), (12, 38, -84, -52, 8), (42, 76, -78, -50, 7),
        # the south-west edge
        (-122, -100, -34, -6, 6), (-120, -98, -2, 22, 8), (-106, -66, -58, -38, 5),
        (-94, -62, -34, -4, 8), (-94, -70, 0, 26, 7), (-100, -66, 28, 48, 9), (-101, -70, 58, 69, 6),
        # under the dome: the galleries round the plaza, which is left open towards the south-west
        (-58, -36, -62, -34, 9), (-32, -4, -52, -24, 11), (0, 30, -48, -20, 13), (34, 62, -46, -22, 9),
        (-58, -30, 12, 44, 9), (-26, 2, 18, 42, 12), (6, 36, -16, 12, 14), (6, 32, 16, 46, 11),
        (40, 66, -18, 10, 12), (38, 62, 14, 44, 9), (-62, -34, 48, 76, 8), (-30, 0, 46, 74, 9),
        (4, 34, 50, 78, 9), (38, 64, 48, 74, 8),
        # the north-east edge, towards the shore and the entrance
        (70, 94, -44, -20, 8), (68, 96, -16, 4, 7), (100, 138, -24, -6, 10), (68, 92, 8, 44, 9),
        (102, 120, -52, -44, 6), (70, 90, 48, 72, 7),
        # the south-east side, where most of the blocks stand clear of the dome
        (-96, -70, 82, 106, 8), (-66, -36, 80, 100, 9), (-87, -72, 119, 130, 11), (-54, -34, 104, 148, 7),
        (-30, -8, 78, 100, 9), (-28, -8, 104, 130, 12), (-20, 8, 139, 144, 6), (12, 40, 82, 100, 8),
        (22, 44, 104, 114, 14), (49, 59, 118, 151, 9), (44, 66, 80, 112, 11), (70, 92, 78, 104, 13),
        (66, 90, 108, 126, 8), (94, 112, 86, 126, 10),
    ]
    for a0, a1, o0, o1, top in blocks:
        p.append(part(s.box(a0, a1, o0, o1), 0, top))
    # The dome: a thin rim 180 m across that starts 9.5 m up, then a shallow cap in narrowing discs to the crown at 36 m.
    p.append(part(s.circle(0, 0, 90, 48), 9.5, 12))
    z = 12
    for radius in (87, 81, 75, 68, 60, 51, 40, 22):
        p.append(part(s.circle(0, 0, radius, 48), z, z + 3))
        z += 3
    # Its mark on the map: the shallow dome over a row of small blocks standing in the water.
    mark = ['...#####...',
            '.#########.',
            '###########',
            '...........',
            '##.###.#.##',
            '##.###.#.##']
    # Seen from the south-east, where the blocks stand in front of the dome: the camera looks north-west.
    return {'o': h.mapped['o'], 'p': p, 'v': 322, 'g': mark}
