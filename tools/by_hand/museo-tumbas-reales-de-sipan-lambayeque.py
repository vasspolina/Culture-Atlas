"""Museo Tumbas Reales de Sipan, Lambayeque: a red truncated pyramid after the Moche mounds, entered at the top by a long ramp.

By the architect Celso Prado Pastor, opened on 8 November 2002 (Andina; Museo Naylamp pages on gob.pe).
Position: OpenStreetMap's outline, which also gives the foot of the sloping west front; the ramp, the sunken square and the low
wing are placed from the Esri satellite view. Shapes are from photographs on Wikimedia Commons of the west front, the entrance
side and the ramp. No height is published: the heights are scaled from people at the entrance and from the slope (long wall
8.5 m, front 12.4 m, relief boxes 15.5 m). The back has only been seen from above: that it falls in one long slope to the east,
and how low it ends, is an estimate. `along` runs east, up the front slope; `out` runs south to the square and the ramp.
"""


def draw(h):
    s = h.site(98, -6.70516, -79.89938)
    p = []

    def add(ring, base, top, roof=0, face=None):
        p.append([[ring], base, top, roof, 'skillion' if roof else '', face, 0])

    west, east, south, north = 278, 98, 188, 8
    # The front: two bare slabs standing forward, and between them the two bays that carry the reliefs.
    for o0, o1, foot in ((-18.5, -10.5, -20.5), (0, 4.8, -20.5)):
        add(s.box(foot, foot + 12.5, o0, o1), 0, 12.4, 12.4, west)
        add(s.box(foot + 12.5, foot + 16.5, o0, o1), 0, 12.4, 4.0, east)
    for o0, o1 in ((-29, -18.5), (-10.5, 0)):
        add(s.box(-18.6, -6.1, o0, o1), 0, 12.4, 12.4, west)
        add(s.box(-6.1, -2.5, o0, o1), 0, 12.4)
    # The relief boxes, two and three, leaning along the slope past its top.
    for o0, n in ((-25.5, 2), (-10.2, 3)):
        w = 3.4
        for i in range(n):
            for j in range(6):
                z = 9.8 + j * 0.95
                a0 = -20.6 + z
                add(s.box(a0, max(a0 + 1.6, -2.7 - (z - 11.5) * 0.85 if z > 11.5 else a0 + 1.6), o0 + i * w, o0 + (i + 1) * w - 0.25), z, z + 0.95)
    # Behind the front: a flat top, a step down, and the long slope to the east.
    add(s.box(-4, 1.5, -29, 0), 0, 11.8)
    add(s.box(1.5, 8, -29, 0), 0, 10.5)
    add(s.box(-4, 8, 0, 4.6), 0, 8.5)
    add(s.box(8, 21, -28.4, 4.6), 0, 10.5, 7.5, east)
    # The glass lantern over the entrance hall.
    for z, d in ((10.0, 0), (10.9, 0.55), (11.8, 1.1)):
        add(s.box(-0.6 + d, 5.8 - d, -5.4 + d, 0.8 - d), z if d else 8.5, z + 0.9)
    # The long wall and the ramp: up from the west, a landing at the corner, then north to the door under the roof.
    add(s.box(-20.5, 2.6, 37.2, 40.6), 0, 5.0, 5.0, west)
    add(s.box(2.6, 6.4, 36.8, 40.6), 0, 5.0)
    add(s.box(3.2, 6.4, 4.6, 36.8), 0, 7.6, 2.6, south)
    for i in range(7):                 # the wall towards the square, a panel at a time
        o0 = 4.6 + i * 5.15
        add(s.box(2.6, 3.2, o0 + 0.15, o0 + 5.0), 0, 8.6 - i * 0.35)
    add(s.box(6.4, 7.0, 4.6, 40.6), 0, 6.4)
    # The low wing behind the wall, sloping east like the main roof.
    add(s.box(7.0, 21.5, 9.5, 27.5), 0, 6.4, 4.0, east)
    outline = [s.ring([(-20.5, -18.5), (-18.6, -18.5), (-18.6, -29), (21, -28.4), (21, 4.6), (7, 4.6), (7, 9.5), (21.5, 9.5), (21.5, 27.5), (7, 27.5),
                       (7, 40.6), (-20.5, 40.6), (-20.5, 37.2), (2.6, 37.2), (2.6, 4.8), (-20.5, 4.8)])]
    # Its mark: the leaning front with its relief boxes, the triangular door, the long wall.
    mark = ['....##.....',
            '...####....',
            '..####.....',
            '..######...',
            '.#######...',
            '.##########',
            '#####.#####',
            '####...####',
            '####...####']
    # Seen from the lawn to the south-west: the slope on the left, the entrance and the long wall on the right.
    return {'o': outline, 'p': p, 'v': 35, 'g': mark}
