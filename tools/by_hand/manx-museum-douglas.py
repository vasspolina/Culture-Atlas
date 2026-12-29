"""Manx Museum, Kingswood Grove, Douglas, Isle of Man: the red-brick Noble's Hospital of 1888 (two gabled ward wings either side of
an entrance block with a bell turret), a museum since 1922, and the big hipped extension of 1986-89 at the corner of the
road (dates: Manx National Heritage; the hospital's perspective drawing of 1886 is on its site).

Measured: the plan only, from OpenStreetMap's outline, with the roofs placed from Esri's aerial view.
No height is published and no open lidar was found, so every height is an estimate from photographs, scaled by the width of the entrance
block and the cars in front (Flickr 52331865827, 53371536775, 37325277925, 13065452435) and the 1886 drawing: entrance eaves 9.4 m,
turret 20 m, wings 12 m to the ridge, extension 9.6 m to the eaves and 14 m to the ridge. The rear galleries and the
west block are seen only from above; their heights are guesses. The strip between the old wing and the extension is left open.
`along` runs up the front to the west-north-west (bearing 290.5), `out` to the street.
"""


def draw(h):
    s = h.site(290.5)
    n = h.site(275.8)                       # the extension stands turned to the corner
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', down=None):
        q = part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = down
        p.append(q)
    SIDE, FRONT = 290.5, 20.5               # which way a gabled roof falls
    # The two ward wings, gable ends to the street.
    box(-9.8, 2.0, -7.5, 14.2, 0, 12.0, 4.9, 'gabled', SIDE)
    box(15.6, 27.2, -7.5, 14.2, 0, 12.0, 4.9, 'gabled', SIDE)
    # Entrance block: hipped, with the timbered gable over the door, the bow and the stone steps.
    box(2.2, 15.4, -0.5, 12.0, 0, 13.2, 3.8, 'hipped')
    box(5.9, 11.7, 3.0, 12.5, 0, 9.6)
    box(5.5, 12.1, 4.0, 13.0, 9.6, 13.4, 3.3, 'gabled', SIDE)
    p.append(part(s.ring([(5.2, 12.0), (5.8, 13.6), (7.0, 14.6), (10.6, 14.6), (11.8, 13.6), (12.4, 12.0)]), 0, 6.8))
    for a0, a1 in ((2.4, 5.6), (12.0, 15.2)):
        q = part(s.box(a0, a1, 12.0, 13.8), 0, 5.9, 1.2, 'skillion')
        q[5] = FRONT
        p.append(q)
    for k in range(3):
        box(7.0, 10.6, 14.6, 15.4 + 0.7 * k, 0, 1.3 - 0.4 * k)
    box(3.4, 4.6, 2.2, 3.4, 9.4, 15.2)                                  # chimneys
    box(13.0, 14.2, 2.2, 3.4, 9.4, 15.2)
    # The bell turret on the ridge: base, open bell stage, flared spire.
    c, o = 8.8, 5.4
    p.append(part(s.box(c - 1.1, c + 1.1, o - 1.1, o + 1.1), 12.0, 13.9))
    for da in (-0.75, 0.75):
        for do in (-0.75, 0.75):
            box(c + da - 0.13, c + da + 0.13, o + do - 0.13, o + do + 0.13, 13.9, 15.3)
    p.append(part(s.circle(c, o, 1.35, 8), 15.3, 16.6, 1.0, 'cone'))
    p.append(part(s.circle(c, o, 0.85, 8), 16.0, 20.2, 4.2, 'cone'))
    box(4.0, 15.4, -9.0, -0.5, 0, 9.4)                                  # flat-roofed block behind the entrance
    # The galleries round the back.
    box(-10.2, -0.2, -30.6, -7.5, 0, 9.4, 3.8, 'gabled', SIDE)
    box(17.8, 27.2, -20.0, -7.5, 0, 9.4, 3.8, 'gabled', SIDE)
    box(0.0, 17.6, -20.4, -8.6, 0, 9.6, 3.6, 'hipped')
    box(0.4, 18.8, -28.6, -20.8, 0, 8.6, 2.8, 'half-hipped')
    box(-1.5, 19.4, -36.2, -29.4, 0, 8.6, 2.8, 'gabled', FRONT)
    box(18.8, 27.2, -30.0, -20.0, 0, 5.6)
    p.append(part(s.circle(22.4, -24.3, 2.3, 20), 5.6, 7.4, 1.6, 'dome'))
    # West end: a flat link and the block that stands on past the wing.
    p.append(part(s.ring([(-17.3, 8.9), (-17.5, -0.3), (-17.3, -8.7), (-15.6, -8.9), (-15.6, -17.5), (-10.2, -17), (-9.8, 8.9)]), 0, 7.0))
    box(-34.2, -17.2, 2.3, 10.3, 0, 9.4, 3.2, 'gabled', FRONT)
    # The extension: brick, a frieze of windows set under wide eaves, one great hipped roof, and the rear gable.
    a, b = n.of(s.at(27.3, -4.9)), n.of(s.at(61.9, 10.2))
    a0, a1, o0, o1 = a[0] + 0.3, b[0] - 0.3, a[1] + 0.3, b[1] - 0.3
    p.append(part(n.box(a0 + 2.6, a1, o0, o1), 0, 7.6))
    p.append(part(n.box(a0 + 3.0, a1 - 0.4, o0 + 0.4, o1 - 0.4), 7.6, 9.4))
    p.append(part(n.box(a0 + 1.9, a1 + 0.7, o0 - 0.7, o1 + 0.7), 9.4, 14.2, 4.4, 'hipped'))
    q = part(n.box(a0 + 13.0, a0 + 19.6, o0 - 1.8, o0 + 8.5), 0, 13.0, 2.4, 'gabled')
    q[5] = 275.8
    p.append(q)
    ring = [(56.0, -12.3), (61.9, 10.2), (48.0, 13.8), (33.2, 17.6), (32.1, 13.7), (27.4, 14.4), (-10.0, 14.4), (-10.0, 9.0), (-17.1, 8.9), (-17.0, 10.1),
            (-34.2, 10.3), (-34.2, 2.5), (-25.0, 2.0), (-25.1, -0.0), (-17.5, -0.3), (-17.3, -8.7), (-15.6, -8.9), (-15.6, -17.5), (-10.5, -17.0),
            (-10.5, -31.0), (-1.5, -31.3), (-1.7, -35.9), (19.4, -36.4), (19.4, -30.4), (27.4, -30.5), (27.3, -4.9)]
    mark = ['.....#.....',
            '.....#.....',
            '....###....',
            '....#.#....',
            '....###....',
            '...#...#...',
            '..#.#.#.#..',
            '.#########.',
            '.#.#...#.#.',
            '.#..###..#.',
            '.####.####.']
    # From Kingswood Grove: the entrance and its turret, with the extension on the right.
    return {'o': [s.ring(ring)], 'p': p, 'v': 186, 'g': mark}
