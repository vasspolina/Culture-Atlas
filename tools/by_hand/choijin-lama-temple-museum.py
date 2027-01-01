"""Choijin Lama Temple Museum, Ulaanbaatar: the temple of the state oracle Luvsankhaidav (1904 to 1908), a museum since
1938: a walled court of Chinese-style halls on one axis, entered from the south. From the south: the outer gate
pavilion, the Maharaja temple astride the inner wall, the main temple (an open porch, the hall under two roofs, the
taller Zankhang behind it), the Yadam temple at the north end, the Zuu temple to the west, the round temple of Undur
Gegeen to the east, and a gate pavilion in each side wall.

The plans are OpenStreetMap's outlines of the single temples, straightened to the court's axis. No heights are
published. They are read from photographs taken inside the court and from the towers to the south-west, with the
museum's name on the wall in one (Dreamstime, Alamy, live2makan.com, insightmongolia.com): the Maharaja temple's front
is measured against its own mapped width (walls 3.4 m, lower roof 5.4 m, lantern 7.4 m, top 9.4 m) and the other
halls are set in proportion to it in the views from above, so the main temple's 13 m and the Zankhang's 14.5 m are
estimates from those views. The curved eaves are drawn as plain hipped roofs. Walls, yurts and kiosks are left out.
`along` runs east-north-east across the court (bearing 72.5), `out` runs south-south-east, down the axis to the gate.
"""


def draw(h):
    s = h.site(72.5, 47.9150531, 106.9183046)
    part, box = h.part, s.box
    p, rings = [], []

    def roof(a0, a1, o0, o1, base, top, over=0.9):
        return part(box(a0 - over, a1 + over, o0 - over, o1 + over), base, top, top - base, 'hipped')

    def hall(a0, a1, o0, o1, wall, eave, lantern, upper, top):
        """Walls, a skirt roof, a lantern storey of the given width and depth at the middle, and its own roof."""
        ca, co, (w, d) = (a0 + a1) / 2, (o0 + o1) / 2, lantern
        p.append(part(box(a0, a1, o0, o1), 0, wall))
        p.append(roof(a0, a1, o0, o1, wall, eave))
        p.append(part(box(ca - w / 2, ca + w / 2, co - d / 2, co + d / 2), wall, upper))
        p.append(roof(ca - w / 2, ca + w / 2, co - d / 2, co + d / 2, upper, top, 1.6))
        rings.append(box(a0, a1, o0, o1))

    hall(-7.7, 7.1, 52.7, 65.2, 3.5, 5.5, (4.5, 4.0), 7.5, 9.6)            # the outer gate pavilion
    hall(-6.1, 7.7, 9.0, 19.4, 3.4, 5.4, (3.4, 3.0), 7.4, 9.4)             # the Maharaja temple
    hall(-6.7, 10.6, -27.0, -11.4, 5.0, 8.0, (10.0, 9.0), 10.5, 13.0)      # the main hall
    hall(-22.3, -13.1, -39.5, -29.0, 4.0, 5.8, (4.2, 4.2), 8.0, 10.4)      # the Zuu temple
    hall(-2.7, 6.6, -60.4, -50.4, 4.0, 5.8, (4.2, 4.2), 8.0, 10.4)         # the Yadam temple
    hall(-33.2, -24.4, -24.4, -16.4, 4.0, 5.5, (3.6, 3.6), 7.5, 9.5)       # the west gate pavilion
    hall(26.7, 35.5, -24.0, -16.0, 4.0, 5.5, (3.6, 3.6), 7.5, 9.5)         # the east gate pavilion
    # The Zankhang behind the main hall, under one tall roof.
    p.append(part(box(-6.7, 10.6, -40.2, -27.0), 0, 8.5))
    p.append(roof(-6.7, 10.6, -40.2, -27.0, 8.5, 14.5))
    # The porch of the main temple: four posts and its roof.
    for a in (-3.0, 7.6):
        for o in (-3.7, -8.0):
            p.append(part(box(a - 0.3, a + 0.3, o - 0.3, o + 0.3), 0, 4.2))
    p.append(roof(-3.4, 8.0, -11.4, -3.3, 4.2, 6.4))
    # The round temple of Undur Gegeen: eight walls, a skirt roof, a drum and a pointed roof.
    p.append(part(s.circle(22.6, -33.4, 5.8, 8), 0, 4.5))
    p.append(part(s.circle(22.6, -33.4, 6.8, 8), 4.5, 6.2, 1.7, 'cone'))
    p.append(part(s.circle(22.6, -33.4, 3.4, 8), 4.5, 8.8))
    p.append(part(s.circle(22.6, -33.4, 4.8, 8), 8.8, 12.4, 3.6, 'cone'))
    rings[2] = s.ring([(-6.7, -11.4), (-6.7, -40.2), (10.6, -40.2), (10.6, -11.4), (8.0, -11.4), (8.0, -3.3), (-3.4, -3.3), (-3.4, -11.4)])    # the main temple whole: porch, hall and Zankhang
    rings.append(s.circle(22.6, -33.4, 5.8, 8))
    # A hall under two curved roofs, the upper one on its lantern.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '....###....',
            '....###....',
            '..#######..',
            '###########',
            '.#########.',
            '.##.###.##.',
            '.##.#.#.##.',
            '.####.####.']
    return {'o': rings, 'p': p, 'v': 342, 'g': mark}
