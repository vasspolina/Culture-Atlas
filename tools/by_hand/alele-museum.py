"""Alele Museum, Public Library and National Archives, Uliga, Majuro, Marshall Islands.

From the photograph from the west (Wikimedia Commons, "Alele Museum Aussenansicht.JPG") and Esri's aerial image: a plain
two-storey block under a low roof with wide eaves. At the road end the upper floor stands on columns over an open
terrace; an outside stair climbs the north-west side to a landing. The blue building with the scales of justice behind
the museum's other sign, in some photographs, is the courthouse next door.

Measured: the outline, 30 by 12.7 m with a short wing to the south-east, from OpenStreetMap. Estimated from the
photograph: eaves 6.5 m, the upper floor 2.9 m up, the open terrace 7 m deep, the stair's place. The roof's rise (1.6 m)
and hipped ends are read from the photograph's one visible corner; the south-east side was seen from above only.
`along` runs north-east from the road with the long side, `out` runs south-east; both from OpenStreetMap's point.
"""


def draw(h):
    s = h.site(48.1, 7.1076412, 171.3735814)
    part = h.part
    A0, A1, W, E = -15.4, 14.6, -9.1, 3.6
    C, D = -5.2, 9.5                  # the wing
    e = 1.0                           # the eaves' reach
    p = []
    # The ground floor, closed from the end of the terrace on, and the terrace's floor and columns.
    p.append(part(s.box(-7.4, A1 - e, W + e, E - e), 0, 2.9))
    p.append(part(s.box(A0 + e, -7.4, W + e, D - e), 0, .3))
    for a in (A0 + e, -8.0):
        for o in (W + e, -3.0, 2.6, D - e - .5):
            if a < -10 or o > 2.5:
                p.append(part(s.box(a, a + .5, o, o + .5), .3, 2.9))
    # The upper floor.
    p.append(part(s.ring([(A0 + e, W + e), (A1 - e, W + e), (A1 - e, E - e), (C - e, E - e), (C - e, D - e), (A0 + e, D - e)]), 2.9, 6.4))
    # The roofs of the block and of the wing.
    p.append(part(s.box(A0, A1, W, E), 6.3, 8.1, 1.6, 'hipped'))
    p.append(part(s.box(A0, C, -2.6, D), 6.3, 7.9, 1.4, 'hipped'))
    # The outside stair: the landing on its post, and the flight in steps.
    y0, y1 = W + e - 1.5, W + e
    p.append(part(s.box(-6.4, -3.4, y0, y1), 2.7, 2.95))
    p.append(part(s.box(-6.4, -6.2, y0, y0 + .2), 0, 2.7))
    for i in range(6):
        p.append(part(s.box(-3.4 + i * .8, -2.6 + i * .8, y0, y1), round(max(0, 2.15 - i * .45), 2), round(2.5 - i * .45, 2)))
    o = s.ring([(A0, W), (A1, W), (A1, E), (C, E), (C, D), (A0, D)])
    mark = ['..#######..',
            '###########',
            '.#########.',
            '.#.##.##.#.',
            '.#########.',
            '.#####...#.',
            '.#####...#.',
            '.#####...#.']
    # From the west, as in the photograph: the stair side to the left, the open terrace at the near corner.
    return {'o': [o], 'p': p, 'v': 85, 'g': mark}
